| Step | Task (GPUs) | E1 zero | E2 naive BP | E3 +ceiling | E4 +look-ahead | E5 full | Remaining on chosen node after placement (free GPUs/free CPU cores) |
|---|---|---|---|---|---|---|---|
| 1 | audit-p01 (1) | **node-a** | **node-d** | **node-d** | **node-d** | **node-d** | E1:7g/60c; E2:1g/28c; E3:1g/28c; E4:1g/28c; E5:1g/28c |
| 2 | audit-p02 (1) | **node-a** | **node-d** | **node-d** | **node-d** | **node-d** | E1:6g/56c; E2:0g/24c; E3:0g/24c; E4:0g/24c; E5:0g/24c |
| 3 | audit-p03 (1) | **node-a** | **node-c** | **node-c** | **node-c** | **node-c** | E1:5g/52c; E2:3g/60c; E3:3g/60c; E4:3g/60c; E5:3g/60c |
| 4 | audit-p04 (2) | **node-a** | **node-c** | **node-c** | **node-c** | **node-c** | E1:3g/44c; E2:1g/52c; E3:1g/52c; E4:1g/52c; E5:1g/52c |
| 5 | audit-p05 (4) | node-b | node-b | node-b | node-b | node-b | E1:4g/16c; E2:4g/16c; E3:4g/16c; E4:4g/16c; E5:4g/16c |
| 6 | audit-p06 (1) | **node-a** | **node-c** | **node-b** | **node-c** | **node-b** | E1:2g/40c; E2:0g/48c; E3:3g/12c; E4:0g/48c; E5:3g/12c |
| 7 | audit-p07 (1) | **node-a** | **node-b** | **node-b** | **node-b** | **node-b** | E1:1g/36c; E2:3g/12c; E3:2g/8c; E4:3g/12c; E5:2g/8c |
| 8 | audit-p08 (2) | node-b | node-b | node-b | node-b | node-b | E1:2g/8c; E2:1g/4c; E3:0g/0c; E4:1g/4c; E5:0g/0c |
| 9 | audit-p09 (1) | **node-a** | **node-b** | **node-c** | **node-b** | **node-c** | E1:0g/32c; E2:0g/0c; E3:0g/48c; E4:0g/0c; E5:0g/48c |
| 10 | audit-p10 (1) | **node-b** | **node-a** | **node-a** | **node-a** | **node-a** | E1:1g/4c; E2:7g/60c; E3:7g/60c; E4:7g/60c; E5:7g/60c |
| 11 | audit-p11 (2) | **node-c** | **node-a** | **node-a** | **node-a** | **node-a** | E1:2g/56c; E2:5g/52c; E3:5g/52c; E4:5g/52c; E5:5g/52c |
| 12 | audit-p12 (8) | REJECTED | REJECTED | REJECTED | REJECTED | REJECTED | E1:-; E2:-; E3:-; E4:-; E5:- |
| 13 | audit-p13 (1) | **node-b** | **node-a** | **node-a** | **node-a** | **node-a** | E1:0g/0c; E2:4g/48c; E3:4g/48c; E4:4g/48c; E5:4g/48c |
| 14 | audit-p14 (4) | **REJECTED** | **node-a** | **node-a** | **node-a** | **node-a** | E1:-; E2:0g/32c; E3:0g/32c; E4:0g/32c; E5:0g/32c |

Bold rows: at least two configs chose different nodes. Rows after a divergence are path-dependent (clusters already differ).
