# postfiatd governance audit — boundary evidence pack

Commit-pinned audit of amendment activation/veto paths, validator quorum
thresholds, and fee/treasury controls in postfiatd, with a boundary-exact
deterministic scenario harness (threshold-1 / threshold / threshold+1).

## Pinned upstream

- Upstream: https://github.com/postfiatorg/postfiatd.git
- Pinned commit: `0085a1ff885d6a446369cf73a4430f75af22be55`
- Scope: `src/` + `include/` C++ sources at that commit only. Other
  commits/branches are UNSUPPORTED (claim C-16). No node binary was run;
  live-network behaviour is UNTESTABLE (C-17..C-19). The harness is a
  deterministic Python transcription model of the cited source rules.

## Toolchain

Python 3.12 standard library only. CI: ubuntu-24.04, actions/checkout@v4.

## Reproduce

```sh
python3 scripts/verify_digests.py
python3 scripts/inventory.py <postfiatd-checkout-at-pinned-commit> > /tmp/inventory.log
diff outputs/inventory.log /tmp/inventory.log
python3 scripts/harness.py > /tmp/harness.log
diff outputs/harness.log /tmp/harness.log
```

Both outputs are deterministic: no dates, hostnames, absolute paths, or
file counts, so CI diffs them byte-identically.

## Headline results (fresh runs, unedited in `outputs/`)

- Harness: `SUMMARY pass=169 fail=0 untestable=3` (`outputs/harness.log`).
- Amendment majority (post-fix): threshold `max(1, floor(n*67/100))`,
  passes only with votes **strictly greater** than threshold; minimum
  passing votes at n=100 is 68, at n=3 and n=2 unanimity is required.
- Validation quorum: `max(ceil(effective*0.67f), ceil(unl*0.6f))`;
  n=100 -> 67, n=3 -> 3, n=2 -> 2; the 60% floor at unl=100 evaluates
  to 61 under float32 ceil, not 60.
- Majority hold is 2 weeks (`defaultAmendmentMajorityTime`); losing
  majority restarts the timer; local veto blocks the got-majority
  transition; enable is one-way.
- Fees are burned (`destroyXRP`), never routed to a treasury:
  `term_hits treasury: 0` in the pinned tree (`outputs/inventory.log`).
- Inventory anchors: 17/17 found at the cited file:line positions.

## Layout

- `interface-inventory.md` — file:line inventory of governance controls
- `capability-matrix.md` — supported / unsupported / untested matrix
- `findings.md` — severity-ranked findings F-01..F-07, mapped to claims
- `claim-evidence-index.md` — claims C-01..C-19 with evidence labels
- `scripts/` — `inventory.py`, `harness.py`, `verify_digests.py`
- `outputs/` — unedited `inventory.log`, `harness.log`
- `fresh-clone-transcript.md` — clean-copy reproduction transcript
- `SHA256SUMS`, `manifest.json` — integrity manifest. **Primary digest
  = SHA-256 of the `SHA256SUMS` file itself** (full 64-char hex),
  recorded in `manifest.json` and printed by `scripts/verify_digests.py`.

## Published links

- Repository: https://github.com/araupooo/postfiatd-governance-audit-boundaries
- Raw harness output: https://raw.githubusercontent.com/araupooo/postfiatd-governance-audit-boundaries/main/outputs/harness.log
- Raw inventory: https://raw.githubusercontent.com/araupooo/postfiatd-governance-audit-boundaries/main/outputs/inventory.log
- Raw claim-evidence index: https://raw.githubusercontent.com/araupooo/postfiatd-governance-audit-boundaries/main/claim-evidence-index.md
- Raw fresh-clone transcript: https://raw.githubusercontent.com/araupooo/postfiatd-governance-audit-boundaries/main/fresh-clone-transcript.md
- Raw SHA-256 manifest: https://raw.githubusercontent.com/araupooo/postfiatd-governance-audit-boundaries/main/SHA256SUMS
- Clean-runner CI: https://github.com/araupooo/postfiatd-governance-audit-boundaries/actions
