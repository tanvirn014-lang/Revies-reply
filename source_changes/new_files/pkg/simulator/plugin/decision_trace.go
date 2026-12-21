package plugin

// Decision-level trace for the reviewer-response audit (logging only; no scoring logic).
// Enabled only when env SIMON_DECISION_TRACE is a non-empty path. Otherwise every function is a no-op.
//   <path>          one row per (pod, node) scoring call
//   <path>.result   one row per scheduling decision
// seq is the 1-based order in which a pod name is first seen (score call or result), i.e. the decision index.

import (
	"encoding/csv"
	"fmt"
	"os"
	"strconv"
	"sync"
	"sync/atomic"
)

var (
	traceEnabled int32
	traceMu      sync.Mutex
	traceF, resF *os.File
	traceW, resW *csv.Writer
	traceSeq     = map[string]int{}
	traceRows    int
)

// InitDecisionTrace opens the trace files if SIMON_DECISION_TRACE is set. Safe to call more than once.
func InitDecisionTrace() {
	path := os.Getenv("SIMON_DECISION_TRACE")
	if path == "" {
		return
	}
	traceMu.Lock()
	defer traceMu.Unlock()
	if traceF != nil {
		return
	}
	var err error
	if traceF, err = os.Create(path); err != nil {
		fmt.Fprintf(os.Stderr, "decision trace disabled: %v\n", err)
		return
	}
	if resF, err = os.Create(path + ".result"); err != nil {
		fmt.Fprintf(os.Stderr, "decision trace disabled: %v\n", err)
		traceF.Close()
		traceF = nil
		return
	}
	traceW, resW = csv.NewWriter(traceF), csv.NewWriter(resF)
	traceW.Write([]string{"seq", "pod_name", "node_name", "pod_gpu", "pod_millicpu", "s_gpu", "s_cpu", "base", "m_tier", "ceiling_active", "lookahead_mult", "raw_score", "int_score", "pod_milligpu"})
	resW.Write([]string{"seq", "pod_name", "selected_node", "success", "reason", "remaining_gpu_free_count", "remaining_gpu_milli", "remaining_millicpu", "remaining_memory"})
	atomic.StoreInt32(&traceEnabled, 1)
}

func seqOf(pod string) int { // caller holds traceMu
	s, ok := traceSeq[pod]
	if !ok {
		s = len(traceSeq) + 1
		traceSeq[pod] = s
	}
	return s
}

func f4(v float64) string { return strconv.FormatFloat(v, 'f', 4, 64) }

// fx prints the shortest string that round-trips the float64 exactly (needed to recompute roundings).
func fx(v float64) string { return strconv.FormatFloat(v, 'g', -1, 64) }

// TraceScore records one (pod,node) scoring call. ceiling is 0/1.
func TraceScore(pod, node string, podGpu, podMilliCpu int, sGpu, sCpu, base, mTier float64, ceiling int, lookahead, raw float64, intScore int64, podMilliGpu int64) {
	if atomic.LoadInt32(&traceEnabled) == 0 || pod == "" {
		return
	}
	traceMu.Lock()
	defer traceMu.Unlock()
	traceW.Write([]string{strconv.Itoa(seqOf(pod)), pod, node, strconv.Itoa(podGpu), strconv.Itoa(podMilliCpu),
		f4(sGpu), f4(sCpu), fx(base), fx(mTier), strconv.Itoa(ceiling), fx(lookahead), fx(raw), strconv.FormatInt(intScore, 10), strconv.FormatInt(podMilliGpu, 10)})
	traceRows++
	if traceRows%200000 == 0 {
		traceW.Flush()
	}
}

// TraceResult records the outcome of one scheduling decision.
func TraceResult(pod, node string, success bool, reason string) {
	TraceResultRem(pod, node, success, reason, nil)
}

// TraceEnabled reports whether tracing is on (lets callers skip building remaining-capacity values).
func TraceEnabled() bool { return atomic.LoadInt32(&traceEnabled) == 1 }

// TraceResultRem is TraceResult plus the selected node's remaining capacity AFTER the placement:
// rem = {fully-free GPU count, free GPU milli (sum), free milli-CPU, free memory bytes}; nil leaves the columns empty.
func TraceResultRem(pod, node string, success bool, reason string, rem []int64) {
	if atomic.LoadInt32(&traceEnabled) == 0 {
		return
	}
	traceMu.Lock()
	defer traceMu.Unlock()
	row := []string{strconv.Itoa(seqOf(pod)), pod, node, strconv.FormatBool(success), reason, "", "", "", ""}
	for i := 0; i < 4 && i < len(rem); i++ {
		row[5+i] = strconv.FormatInt(rem[i], 10)
	}
	resW.Write(row)
}

// CloseDecisionTrace flushes and closes both files.
func CloseDecisionTrace() {
	traceMu.Lock()
	defer traceMu.Unlock()
	if traceF == nil {
		return
	}
	atomic.StoreInt32(&traceEnabled, 0)
	traceW.Flush()
	resW.Flush()
	traceF.Close()
	resF.Close()
	traceF, resF = nil, nil
}
