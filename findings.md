# Findings (severity-ranked)

Scope: governance controls of postfiatd pinned at
`0085a1ff885d6a446369cf73a4430f75af22be55`. Severity: HIGH = safety
assumption breaks if deployed as-is; MEDIUM = governance outcome
surprises operators; LOW = friction/edge arithmetic. Every finding maps
to claim rows in `claim-evidence-index.md`. No node binary was run.

## F-01 (HIGH) — 67% validation quorum is a devnet/testnet setting
`calculateQuorum` uses `ceil(effective*0.67f)` with a 60%-of-UNL floor
(`src/xrpld/app/misc/detail/ValidatorList.cpp:1934`), and the source
comment states the fork uses 67% for devnet/testnet and mainnet should
revert to 80% (`ValidatorList.cpp:1898-1900`). Shipping this commit to
a value-bearing network without that change weakens fork-safety overlap
versus the 80% assumption. Claims C-06, C-09.

## F-02 (MEDIUM) — Small validator sets require unanimity
Post-fix amendment majority needs votes strictly above
`floor(n*67/100)` (AmendmentTable.cpp:326,376): minimum passing votes
are 2/2 and 3/3 (harness `unanimity_required_n_2_to_30: [2, 3]`), 4/5,
11/15 (73.33%), 68/100. Quorum likewise is 2/2 and 3/3. Small or
shrinking validator sets lose liveness at a single dissent/offline
validator. Claims C-04, C-05, C-07.

## F-03 (MEDIUM) — Amendment enable is one-way; no rollback path
`enable()` sets `s.enabled = true;` (AmendmentTable.cpp:770) and a
second enable returns false (harness `hold.enable-oneway`). No disable
path was found in the inventory; a bad amendment cannot be switched
off by governance vote at this commit. Claims C-11.

## F-04 (MEDIUM) — Veto is local-only, and blocks the local timer
Veto flips the local persisted vote to down (AmendmentTable.cpp:736);
it does not veto network-wide. In the transcribed state machine a
local veto prevents the got-majority transition and blocks enable at
day 14 even while ledger majority holds (harness `veto.*`). Operators
can mistake a local veto for a network veto. Claims C-10.

## F-05 (LOW) — Float32 ceil overshoots the 60% quorum floor
At unl=100 the floor term `ceil(100*0.6f)` evaluates to 61, not 60,
because 100*0.6f rounds to 60.0000038f (harness
`quorum.floor-dominates-eff50`, `quorum.eff0-floor-holds`). The floor
is one validator stricter than the documented 60% at this size.
Claims C-08.

## F-06 (LOW) — CLI minimum-quorum override bypasses the formula
A command-line minimum quorum replaces `calculateQuorum` outright; the
source itself logs "potentially unsafe quorum" (ValidatorList.cpp:1853).
Claims C-15.

## F-07 (LOW) — Fees are burned; there is no treasury
Closed-ledger fees are destroyed via `ctx_.destroyXRP(fee);`
(Transactor.cpp:1420) into `dropsDestroyed_` (ApplyStateTable.cpp:548);
`term_hits treasury: 0`. Governance cannot redirect fee revenue
without new code; supply is monotonically deflationary by fees.
Claims C-12, C-14.
