# Claim-evidence index

Labels: SOURCE = pinned source citation; HARNESS = deterministic
transcription-model check in `outputs/harness.log`; UNSUPPORTED = no
evidence at the pinned commit; UNTESTABLE = needs a running node.
19 claims: 9 SOURCE, 6 HARNESS, 1 UNSUPPORTED, 3 UNTESTABLE.

| ID | Claim | Label | Evidence |
|---|---|---|---|
| C-01 | Post-fix amendment threshold ratio is 67/100 | SOURCE | SystemParameters.h:85; inventory anchor amendment_threshold_postfix |
| C-02 | Pre-fix ratio is 204/256 with >= pass rule | SOURCE | SystemParameters.h:83; AmendmentTable.cpp:374 |
| C-03 | Majority hold time is 2 weeks | SOURCE | SystemParameters.h:88 `defaultAmendmentMajorityTime` |
| C-04 | Minimum passing votes: n=100->68, n=15->11, n=5->4, threshold itself fails | HARNESS | harness amendment table; PASS amendment.boundary.* |
| C-05 | Unanimity required at n=2 and n=3 (amendment and quorum) | HARNESS | unanimity_required_n_2_to_30: [2, 3]; PASS quorum.n2/n3-unanimity |
| C-06 | Quorum = max(ceil(eff*0.67f), ceil(unl*0.6f)) | SOURCE | ValidatorList.cpp:1845,1934 |
| C-07 | Quorum table n=1..100 within [60% floor, n]; n=100->67 | HARNESS | PASS quorum.table.n1..n100 |
| C-08 | 60% floor at unl=100 evaluates to 61 (float32 ceil) | HARNESS | PASS quorum.floor-dominates-eff50 |
| C-09 | Source says 67% is devnet/testnet, mainnet revert to 80% | SOURCE | ValidatorList.cpp:1898-1900 |
| C-10 | Hold enables day 14; lost majority restarts; veto blocks got-majority/enable | HARNESS | PASS hold.*, veto.* |
| C-11 | Enable is one-way, no rollback path found | SOURCE | AmendmentTable.cpp:770; PASS hold.enable-oneway |
| C-12 | Closed-ledger nonzero fee is burned, no recipient | SOURCE | Transactor.cpp:445,1420; ApplyStateTable.cpp:548 |
| C-13 | Fee arithmetic: burn equals fee; open/zero fee destroys 0; negative rejected; 1000x12=12000 cumulative | HARNESS | PASS fee.* |
| C-14 | No treasury control in pinned tree | SOURCE | term_hits treasury: 0 (inventory.log) |
| C-15 | CLI minimum-quorum override exists, warned unsafe | SOURCE | ValidatorList.cpp:1853 |
| C-16 | Behaviour at other commits/branches | UNSUPPORTED | only pinned commit inventoried |
| C-17 | Live amendment activation on a network | UNTESTABLE | UNTESTABLE live-network.amendment-activation |
| C-18 | Live validation quorum formation | UNTESTABLE | UNTESTABLE live-network.validation-quorum |
| C-19 | Live fee burn in a validated ledger | UNTESTABLE | UNTESTABLE live-network.fee-burn-ledger |
