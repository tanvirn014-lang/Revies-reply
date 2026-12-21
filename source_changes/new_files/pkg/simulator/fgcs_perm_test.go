package simulator

import "testing"

func TestFgcsOverridePermIsValidPermutation(t *testing.T) {
	for _, mode := range []string{"identity", "reverse", "seed:1", "seed:2"} {
		p := fgcsOverridePerm(1213, mode)
		seen := make([]bool, 1213)
		for _, v := range p {
			if v < 0 || v >= 1213 || seen[v] {
				t.Fatalf("%s: not a permutation", mode)
			}
			seen[v] = true
		}
	}
	if fgcsOverridePerm(5, "reverse")[0] != 4 || fgcsOverridePerm(5, "identity")[0] != 0 {
		t.Fatal("identity/reverse wrong")
	}
	a, b := fgcsOverridePerm(50, "seed:7"), fgcsOverridePerm(50, "seed:7")
	for i := range a {
		if a[i] != b[i] {
			t.Fatal("seeded permutation not deterministic")
		}
	}
}
