package core

// FGCS audit instrumentation (revision audit, 2026-12-17). DISABLED unless env FGCS_DECISION_TRACE is set
// to an output file path. Read-only: it observes the feasible list, the priority list and the selected host;
// it does not call rand, does not reorder slices and does not alter any scheduling input or output.

import (
	"bufio"
	"encoding/json"
	"os"
	"sync"

	v1 "k8s.io/api/core/v1"
	"k8s.io/kubernetes/pkg/scheduler/framework"
)

var (
	fgcsTraceOnce sync.Once
	fgcsTraceMu   sync.Mutex
	fgcsTraceW    *bufio.Writer
	fgcsTraceF    *os.File
	fgcsTraceSeq  int
)

func fgcsTraceEnabled() bool {
	fgcsTraceOnce.Do(func() {
		if p := os.Getenv("FGCS_DECISION_TRACE"); p != "" {
			if f, err := os.Create(p); err == nil {
				fgcsTraceF, fgcsTraceW = f, bufio.NewWriterSize(f, 1<<20)
			}
		}
	})
	return fgcsTraceW != nil
}

type fgcsCand struct {
	Node  string `json:"n"`
	Score int64  `json:"s"`
	// state BEFORE placement (from the scheduler snapshot)
	CPUAlloc int64  `json:"cpuAlloc"`
	CPUReq   int64  `json:"cpuReq"`
	MemAlloc int64  `json:"memAlloc"`
	MemReq   int64  `json:"memReq"`
	GPUCap   string `json:"gpuCap"`
	GPUModel string `json:"gpuModel"`
}

type fgcsRec struct {
	Seq         int        `json:"seq"`
	Pod         string     `json:"pod"`
	PodCPUMilli int64      `json:"podCpuMilli"`
	PodMemBytes int64      `json:"podMemBytes"`
	PodGPUCount string     `json:"podGpuCount"`
	PodGPUMilli string     `json:"podGpuMilli"`
	NumFeasible int        `json:"numFeasible"`
	ScoresKnown bool       `json:"scoresKnown"` // false when the single-feasible-node shortcut skipped scoring
	Candidates  []fgcsCand `json:"cands"`       // in the iteration order of the feasible list
	Max         int64      `json:"max"`
	Ties        []string   `json:"ties"`
	Selected    string     `json:"selected"`
	Failed      bool       `json:"failed"`
	FailReason  string     `json:"failReason,omitempty"`
}

func (g *genericScheduler) fgcsTrace(pod *v1.Pod, feasible []*v1.Node, prio framework.NodeScoreList, scored bool, host string, err error) {
	rec := fgcsRec{Pod: pod.Namespace + "/" + pod.Name, NumFeasible: len(feasible), ScoresKnown: scored, Selected: host}
	for _, c := range pod.Spec.Containers {
		rec.PodCPUMilli += c.Resources.Requests.Cpu().MilliValue()
		rec.PodMemBytes += c.Resources.Requests.Memory().Value()
	}
	rec.PodGPUCount = pod.Annotations["alibabacloud.com/gpu-count"]
	rec.PodGPUMilli = pod.Annotations["alibabacloud.com/gpu-milli"]
	if err != nil {
		rec.Failed, rec.FailReason = true, err.Error()
	}
	score := map[string]int64{}
	for _, ns := range prio {
		score[ns.Name] = ns.Score
	}
	first := true
	for _, n := range feasible {
		c := fgcsCand{Node: n.Name, Score: score[n.Name]}
		if ni, e := g.nodeInfoSnapshot.NodeInfos().Get(n.Name); e == nil && ni != nil {
			c.CPUAlloc, c.CPUReq = ni.Allocatable.MilliCPU, ni.Requested.MilliCPU
			c.MemAlloc, c.MemReq = ni.Allocatable.Memory, ni.Requested.Memory
		}
		gq := n.Status.Allocatable["alibabacloud.com/gpu-count"]
		c.GPUCap = gq.String()
		c.GPUModel = n.Labels["alibabacloud.com/gpu-card-model"]
		if scored && (first || c.Score > rec.Max) {
			rec.Max, first = c.Score, false
		}
		rec.Candidates = append(rec.Candidates, c)
	}
	if scored {
		for _, c := range rec.Candidates {
			if c.Score == rec.Max {
				rec.Ties = append(rec.Ties, c.Node)
			}
		}
	}
	fgcsTraceMu.Lock()
	defer fgcsTraceMu.Unlock()
	fgcsTraceSeq++
	rec.Seq = fgcsTraceSeq
	b, _ := json.Marshal(rec)
	fgcsTraceW.Write(b)
	fgcsTraceW.WriteByte('\n')
	fgcsTraceW.Flush()
}

// FlushFgcsTrace is called at process end by the apply command (best effort).
func FlushFgcsTrace() {
	if fgcsTraceW != nil {
		fgcsTraceW.Flush()
		fgcsTraceF.Close()
	}
}
