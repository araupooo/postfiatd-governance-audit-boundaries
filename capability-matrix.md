# Capability matrix

Labels: SUPPORTED = source-cited and/or harness-verified at the pinned
commit; UNSUPPORTED = no evidence in the pinned tree; UNTESTED = not
exercised (no node binary run). Harness verdicts: 169 PASS, 0 FAIL,
3 UNTESTABLE (`outputs/harness.log`).

| Capability | Status | Evidence |
|---|---|---|
| Amendment majority threshold (post-fix 67/100, strict >) | SUPPORTED | SystemParameters.h:85; AmendmentTable.cpp:326,376; harness amendment.* |
| Amendment majority threshold (pre-fix 204/256, >=) | SUPPORTED | SystemParameters.h:83; AmendmentTable.cpp:374 |
| Boundary-exact minimum votes, n=1..1000 sampled | SUPPORTED | harness amendment table + boundary checks |
| 2-week majority hold, restart on lost majority | SUPPORTED | SystemParameters.h:88; AmendmentTable.cpp:908,914; harness hold.* |
| Local veto / unveto, persisted vote | SUPPORTED | AmendmentTable.cpp:736; harness veto.* |
| Amendment disable / rollback after enable | UNSUPPORTED | enable is one-way, AmendmentTable.cpp:770; no disable path cited |
| Validation quorum formula with 60% floor | SUPPORTED | ValidatorList.cpp:1845,1934; harness quorum.* |
| Quorum table n=1..100 | SUPPORTED | harness quorum.table.* (100 checks) |
| CLI minimum-quorum override | SUPPORTED | ValidatorList.cpp:1853 (warned unsafe in source) |
| Fee burn on closed ledger, no recipient | SUPPORTED | Transactor.cpp:445,1420; ApplyStateTable.cpp:548; harness fee.* |
| Treasury account receiving fees | UNSUPPORTED | term_hits treasury: 0 (inventory.log) |
| Live amendment activation on a network | UNTESTED | UNTESTABLE live-network.amendment-activation |
| Live validation quorum formation | UNTESTED | UNTESTABLE live-network.validation-quorum |
| Live fee burn in a validated ledger | UNTESTED | UNTESTABLE live-network.fee-burn-ledger |
| Behaviour at other commits/branches | UNSUPPORTED | only pinned commit inventoried (C-16) |
