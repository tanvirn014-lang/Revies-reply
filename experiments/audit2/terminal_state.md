| Config | Admitted | Rejected pods | free GPUs a/b/c/d at end | large pods (>=4 GPU) admitted |
|---|---|---|---|---|
| E1 zero-score | 12/14 | audit-p12, audit-p14 | 0/0/2/2 | audit-p05 OK, audit-p12 REJECTED, audit-p14 REJECTED |
| E2 naive BP | 13/14 | audit-p12 | 0/0/0/0 | audit-p05 OK, audit-p12 REJECTED, audit-p14 OK |
| E3 BP+ceiling | 13/14 | audit-p12 | 0/0/0/0 | audit-p05 OK, audit-p12 REJECTED, audit-p14 OK |
| E4 BP+look-ahead | 13/14 | audit-p12 | 0/0/0/0 | audit-p05 OK, audit-p12 REJECTED, audit-p14 OK |
| E5 full proposed | 13/14 | audit-p12 | 0/0/0/0 | audit-p05 OK, audit-p12 REJECTED, audit-p14 OK |
