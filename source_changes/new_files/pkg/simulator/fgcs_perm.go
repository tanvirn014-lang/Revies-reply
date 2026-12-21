package simulator

import (
	"math/rand"
	"strconv"
	"strings"
)

// fgcsOverridePerm (audit instrumentation, env FGCS_NODE_PERM): replaces the random node-name prefix permutation.
//   "identity" : prefix i for the i-th node in sorted original-name order
//   "reverse"  : prefix n-1-i
//   "seed:K"   : rand.New(rand.NewSource(K)).Perm(n)  (private generator; global rand state untouched)
func fgcsOverridePerm(n int, mode string) []int {
	p := make([]int, n)
	switch {
	case mode == "identity":
		for i := range p {
			p[i] = i
		}
	case mode == "reverse":
		for i := range p {
			p[i] = n - 1 - i
		}
	case strings.HasPrefix(mode, "seed:"):
		k, _ := strconv.ParseInt(strings.TrimPrefix(mode, "seed:"), 10, 64)
		return rand.New(rand.NewSource(k)).Perm(n)
	default:
		panic("unknown FGCS_NODE_PERM " + mode)
	}
	return p
}
