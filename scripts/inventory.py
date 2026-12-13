#!/usr/bin/env python3
"""Deterministic governance-control inventory of a pinned postfiatd checkout.
Usage: python3 scripts/inventory.py <checkout> > outputs/inventory.log
Stdlib only. Output sorted, no timestamps/paths/counts of files scanned."""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1])
SRC = [root/"src", root/"include"]
files = sorted(p for d in SRC for p in d.rglob("*")
               if p.suffix in (".cpp", ".h") and "build" not in p.parts)
def rel(p): return str(p.relative_to(root))
texts = {rel(p): p.read_text(errors="replace") for p in files}

terms = ["treasury", "veto", "amendment", "quorum", "destroyXRP", "majority"]
for t in terms:
    hits = [(f, i+1) for f, txt in texts.items()
            for i, ln in enumerate(txt.splitlines()) if t.lower() in ln.lower()]
    print(f"term_hits {t}: {len(hits)}")

anchors = [
 ("amendment_threshold_postfix", "include/xrpl/protocol/SystemParameters.h",
  r"postFixAmendmentMajorityCalcThreshold"),
 ("amendment_threshold_prefix", "include/xrpl/protocol/SystemParameters.h",
  r"preFixAmendmentMajorityCalcThreshold"),
 ("amendment_majority_time", "include/xrpl/protocol/SystemParameters.h",
  r"defaultAmendmentMajorityTime"),
 ("compute_threshold", "src/xrpld/app/misc/detail/AmendmentTable.cpp",
  r"computeThreshold\(int"),
 ("passes_strict", "src/xrpld/app/misc/detail/AmendmentTable.cpp",
  r"return it->second > threshold_;"),
 ("passes_prefix", "src/xrpld/app/misc/detail/AmendmentTable.cpp",
  r"return it->second >= threshold_;"),
 ("enable_oneway", "src/xrpld/app/misc/detail/AmendmentTable.cpp",
  r"s\.enabled = true;"),
 ("got_majority", "src/xrpld/app/misc/detail/AmendmentTable.cpp", r"tfGotMajority;"),
 ("lost_majority", "src/xrpld/app/misc/detail/AmendmentTable.cpp", r"tfLostMajority;"),
 ("veto_persist", "src/xrpld/app/misc/detail/AmendmentTable.cpp",
  r"AmendmentTableImpl::veto\("),
 ("calculate_quorum", "src/xrpld/app/misc/detail/ValidatorList.cpp",
  r"ValidatorList::calculateQuorum\("),
 ("quorum_formula", "src/xrpld/app/misc/detail/ValidatorList.cpp",
  r"std::ceil\(effectiveUnlSize \* 0\.67f\)"),
 ("quorum_mainnet_note", "src/xrpld/app/misc/detail/ValidatorList.cpp",
  r"reverted to 80%"),
 ("quorum_cli_override", "src/xrpld/app/misc/detail/ValidatorList.cpp",
  r"potentially unsafe quorum"),
 ("pay_fee", "src/xrpld/app/tx/detail/Transactor.cpp", r"Transactor::payFee\(\)"),
 ("fee_destroy_call", "src/xrpld/app/tx/detail/Transactor.cpp",
  r"ctx_\.destroyXRP\(fee\);"),
 ("fee_destroy_accum", "src/libxrpl/ledger/ApplyStateTable.cpp",
  r"dropsDestroyed_ \+= fee;"),
]
found = 0
for name, f, pat in anchors:
    txt = texts.get(f, "")
    m = [i+1 for i, ln in enumerate(txt.splitlines()) if re.search(pat, ln)]
    if m:
        found += 1
        print(f"anchor {name}: {f}:{m[0]}")
    else:
        print(f"anchor {name}: MISSING in {f}")
print(f"anchors_found: {found}/{len(anchors)}")
print("inventory_verdict:", "OK" if found == len(anchors) else "MISSING_ANCHORS")
