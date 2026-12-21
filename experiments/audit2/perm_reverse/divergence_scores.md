### Step 6: audit-p06 (1 GPU)  chosen: E1=node-c, E2=node-c, E3=node-b, E4=node-c, E5=node-b

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-c | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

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

### Step 9: audit-p09 (1 GPU)  chosen: E1=node-b, E2=node-b, E3=node-c, E4=node-b, E5=node-c

E1 zero-score (feasible candidates only):

| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |
|---|---|---|---|---|---|---|---|---|
| node-a | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |
| node-b | 0.0000 | 0.0000 | 0.0000 | 1.000 | 0 | 1.00 | 0.0000 | 0 |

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
