# Fresh-clone reproduction transcript

Method: the pack was copied to a clean directory (`/tmp/fresh-pack`,
no `.git`, no caches) and the commands below were run there with
Python 3.12 (standard library only). The inventory step reads a
postfiatd checkout at the pinned commit
`0085a1ff885d6a446369cf73a4430f75af22be55`; CI performs the same steps
from a fresh depth-1 fetch of `https://github.com/postfiatorg/postfiatd.git`
at that exact SHA.

```sh
cp -r <pack> /tmp/fresh-pack
cd /tmp/fresh-pack
python3 scripts/harness.py > /tmp/fresh-harness.log; echo exit=$?
# exit=0
diff outputs/harness.log /tmp/fresh-harness.log; echo exit=$?
# exit=0  (byte-identical)
tail -1 /tmp/fresh-harness.log
# SUMMARY pass=169 fail=0 untestable=3
python3 scripts/inventory.py <postfiatd-at-0085a1f> > /tmp/fresh-inventory.log; echo exit=$?
# exit=0
diff outputs/inventory.log /tmp/fresh-inventory.log; echo exit=$?
# exit=0  (byte-identical)
python3 scripts/verify_digests.py; echo exit=$?
# exit=0  (all SHA256SUMS entries OK; PRIMARY_DIGEST printed in full)
sha256sum outputs/harness.log outputs/inventory.log
```

SHA-256 of the committed evidence outputs (full 64-char hex):

```
0a02b02d5e56e680dfe06efb64d358380b21f71ebded1b3dec734b46dfeac190  outputs/harness.log
b685ec66ce0877bb9bced35e3536e12cd59792963e9512ba1c140479bc144101  outputs/inventory.log
```

Primary digest definition: SHA-256 of the `SHA256SUMS` file itself,
recorded in `manifest.json` and printed by
`python3 scripts/verify_digests.py`. It is deliberately not embedded
in this transcript, since this file is itself covered by `SHA256SUMS`.
