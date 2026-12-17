# Deny Everything: The Golden Retriever Sofa Cushion Contest

[![make.fun](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/competitions/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/bento14/deny-retriever-sofa/rank.svg)](https://make.fun/competitions/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/bento14/deny-retriever-sofa/reward.svg)](https://make.fun/competitions/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

Entry for the make.fun bounty
`u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f`
($2, top 10, deadline 2026-12-18 07:01 WIB). v2 upgrade after the rank
fell from round 1 to round 2.

`main.py` draws one editorial cartoon with PIL (supersampled, then
downscaled): a golden retriever enthroned in the crater of a burst coral
sofa cushion — torn shell splayed in jagged petals, stuffing fountain
behind his shoulders, one paw pressed to his chest in oath, a scrap of
cushion fabric still hanging from his mouth, fluff moustache and beard,
chin up, eyes glancing away — insisting "I'VE NEVER SEEN THIS CUSHION."
If Pillow is absent, it writes the same finished cartoon (embedded as
JPEG) with the standard library only.

Output: `/output/entry.png`, 1024x1024, well under the 1 MiB gate
(falls back to `./output/entry.png` when `/output` is not writable).

Run: `python3 -P -s main.py` (Pillow optional; see above).

Concept selection, v1 diagnosis and the sliced v2-vs-v1 gate:
see `CANDIDATES.md`.
