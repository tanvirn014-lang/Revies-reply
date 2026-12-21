### Step 1: audit-p01 (1 GPU)  chosen: E1=node-a, E2=node-d, E3=node-d, E4=node-d, E5=node-d

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-d | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |
| node-d | 0.5000 | 0.1250 | 0.3594 | 1.000 | 0 | 1.00 | 0.3594 | 36 |

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |
| node-d | 0.5000 | 0.1250 | 0.3594 | 1.000 | 0 | 1.00 | 0.3594 | 36 |

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |
| node-d | 0.5000 | 0.1250 | 0.3594 | 1.000 | 0 | 1.00 | 0.3594 | 36 |

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |
| node-d | 0.5000 | 0.1250 | 0.3594 | 1.000 | 0 | 1.00 | 0.3594 | 36 |

### Step 2: audit-p02 (1 GPU)  chosen: E1=node-a, E2=node-d, E3=node-d, E4=node-d, E5=node-d

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-d | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |
| node-d | 1.0000 | 0.2500 | 0.7188 | 1.000 | 0 | 1.00 | 0.7188 | 72 |

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |
| node-d | 1.0000 | 0.2500 | 0.7188 | 1.000 | 1 | 1.00 | 0.2875 | 29 |

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |
| node-d | 1.0000 | 0.2500 | 0.7188 | 1.000 | 0 | 1.00 | 0.7188 | 72 |

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |
| node-d | 1.0000 | 0.2500 | 0.7188 | 1.000 | 1 | 1.00 | 0.2875 | 29 |

### Step 3: audit-p03 (1 GPU)  chosen: E1=node-a, E2=node-c, E3=node-c, E4=node-c, E5=node-c

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-d | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.1250 | 0.1250 | 0.1250 | 1.000 | 0 | 1.00 | 0.1250 | 13 |
| node-c | 0.2500 | 0.0625 | 0.1797 | 1.000 | 0 | 1.00 | 0.1797 | 18 |

### Step 4: audit-p04 (2 GPU)  chosen: E1=node-a, E2=node-c, E3=node-c, E4=node-c, E5=node-c

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-d | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.2500 | 0.1250 | 0.2031 | 1.000 | 0 | 1.00 | 0.2031 | 20 |
| node-b | 0.2500 | 0.2500 | 0.2500 | 1.000 | 0 | 1.00 | 0.2500 | 25 |
| node-c | 0.7500 | 0.1875 | 0.5391 | 1.000 | 0 | 1.00 | 0.5391 | 54 |

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.2500 | 0.1250 | 0.2031 | 1.000 | 0 | 1.00 | 0.2031 | 20 |
| node-b | 0.2500 | 0.2500 | 0.2500 | 1.000 | 0 | 1.00 | 0.2500 | 25 |
| node-c | 0.7500 | 0.1875 | 0.5391 | 1.000 | 0 | 1.00 | 0.5391 | 54 |

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.2500 | 0.1250 | 0.2031 | 1.000 | 0 | 1.00 | 0.2031 | 20 |
| node-b | 0.2500 | 0.2500 | 0.2500 | 1.000 | 0 | 1.00 | 0.2500 | 25 |
| node-c | 0.7500 | 0.1875 | 0.5391 | 1.000 | 0 | 1.00 | 0.5391 | 54 |

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.2500 | 0.1250 | 0.2031 | 1.000 | 0 | 1.00 | 0.2031 | 20 |
| node-b | 0.2500 | 0.2500 | 0.2500 | 1.000 | 0 | 1.00 | 0.2500 | 25 |
| node-c | 0.7500 | 0.1875 | 0.5391 | 1.000 | 0 | 1.00 | 0.5391 | 54 |

### Step 6: audit-p06 (1 GPU)  chosen: E1=node-a, E2=node-c, E3=node-b, E4=node-c, E5=node-b

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-d | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.6250 | 0.6250 | 0.6250 | 1.000 | 0 | 1.00 | 0.6250 | 63 |
| node-c | 1.0000 | 0.2500 | 0.7188 | 1.000 | 0 | 1.00 | 0.7188 | 72 |

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.6250 | 0.6250 | 0.6250 | 1.000 | 0 | 1.00 | 0.6250 | 63 |
| node-c | 1.0000 | 0.2500 | 0.7188 | 1.000 | 1 | 1.00 | 0.2875 | 29 |

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.6250 | 0.6250 | 0.6250 | 1.000 | 0 | 1.00 | 0.6250 | 63 |
| node-c | 1.0000 | 0.2500 | 0.7188 | 1.000 | 0 | 1.00 | 0.7188 | 72 |

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.6250 | 0.6250 | 0.6250 | 1.000 | 0 | 1.00 | 0.6250 | 63 |
| node-c | 1.0000 | 0.2500 | 0.7188 | 1.000 | 1 | 1.00 | 0.2875 | 29 |

### Step 7: audit-p07 (1 GPU)  chosen: E1=node-a, E2=node-b, E3=node-b, E4=node-b, E5=node-b

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-d | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.6250 | 0.6250 | 0.6250 | 1.000 | 0 | 1.00 | 0.6250 | 63 |

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.7500 | 0.7500 | 0.7500 | 1.000 | 0 | 1.00 | 0.7500 | 75 |
| node-c | 1.0000 | 0.2500 | 0.7188 | 1.000 | 1 | 1.00 | 0.2875 | 29 |

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.6250 | 0.6250 | 0.6250 | 1.000 | 0 | 1.00 | 0.6250 | 63 |

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 0.7500 | 0.7500 | 0.7500 | 1.000 | 0 | 1.00 | 0.7500 | 75 |
| node-c | 1.0000 | 0.2500 | 0.7188 | 1.000 | 1 | 1.00 | 0.2875 | 29 |

### Step 9: audit-p09 (1 GPU)  chosen: E1=node-a, E2=node-b, E3=node-c, E4=node-b, E5=node-c

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-d | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 1.0000 | 1.0000 | 1.0000 | 1.000 | 0 | 1.00 | 1.0000 | 100 |

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-c | 1.0000 | 0.2500 | 0.7188 | 1.000 | 1 | 1.00 | 0.2875 | 29 |

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-b | 1.0000 | 1.0000 | 1.0000 | 1.000 | 0 | 1.00 | 1.0000 | 100 |

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.1250 | 0.0625 | 0.1016 | 1.000 | 0 | 1.00 | 0.1016 | 10 |
| node-c | 1.0000 | 0.2500 | 0.7188 | 1.000 | 1 | 1.00 | 0.2875 | 29 |

### Step 10: audit-p10 (1 GPU)  chosen: E1=node-b, E2=node-a, E3=node-a, E4=node-a, E5=node-a

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-d | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

### Step 11: audit-p11 (2 GPU)  chosen: E1=node-c, E2=node-a, E3=node-a, E4=node-a, E5=node-a

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-d | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

### Step 13: audit-p13 (1 GPU)  chosen: E1=node-b, E2=node-a, E3=node-a, E4=node-a, E5=node-a

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-d | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

### Step 14: audit-p14 (4 GPU)  chosen: E1=REJECTED, E2=node-a, E3=node-a, E4=node-a, E5=node-a

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E2 naive BP (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E3 BP+ceiling (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E4 BP+look-ahead (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|

E5 full proposed (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
