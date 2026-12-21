package plugin

import (
	"context"

	simontype "github.com/hkust-adsl/kubernetes-scheduler-simulator/pkg/type"
	"github.com/hkust-adsl/kubernetes-scheduler-simulator/pkg/utils"
	v1 "k8s.io/api/core/v1"
	"k8s.io/apimachinery/pkg/runtime"
	"k8s.io/kubernetes/pkg/scheduler/framework"
)

// ZeroScorePlugin returns 0 for every node, so selection is decided by the framework tie-break only.
// It still emits TraceScore rows so both arms log the same candidate list.
type ZeroScorePlugin struct {
	handle framework.Handle
}

var _ framework.ScorePlugin = &ZeroScorePlugin{}

func NewZeroScorePlugin(_ runtime.Object, handle framework.Handle) (framework.Plugin, error) {
	return &ZeroScorePlugin{handle: handle}, nil
}

func (p *ZeroScorePlugin) Name() string { return simontype.ZeroScorePluginName }

func (p *ZeroScorePlugin) Score(ctx context.Context, state *framework.CycleState, pod *v1.Pod, nodeName string) (int64, *framework.Status) {
	podRes := utils.GetPodResource(pod)
	TraceScore(utils.GeneratePodKey(pod), nodeName, podRes.GpuNumber, int(podRes.MilliCpu), 0, 0, 0, 1, 0, 1, 0, 0, int64(podRes.MilliGpu))
	return 0, framework.NewStatus(framework.Success)
}

func (p *ZeroScorePlugin) ScoreExtensions() framework.ScoreExtensions { return nil }
