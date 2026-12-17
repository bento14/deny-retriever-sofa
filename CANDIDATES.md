# Candidates v2 — Deny Everything (upgrade, r1 1073/6371 -> r2 2775/6998)

Deliverable verified from fresh kit RULES.txt: IMAGE. Program (main.py)
writes one 1024x1024 PNG/JPEG <=1MiB to /output/entry.png. Judge slices,
in order: (1) golden retriever sitting proudly in exploded cushion fluff,
calm denial; (2) comedic clarity at a glance; (3) expressive charm —
smug innocence/guilt/defiance; (4) one-frame storytelling — wrecked
cushion, scattered fluff, dog's placement; (5) editorial craft — bold
shapes, strong staging, limited punchy palette. Detail alone: no credit.

Skills (read fully, methodology only, security-checked — no scripts, no
credential requests): ai-image-prompting (brief first, specificity over
adjectives, negative constraints, compose for final square, text as real
type in code, iterate one variable at a time), illustrator (concept
before rendering, documented style decisions, focal point <2s, limited
5-8 colour palette, check at usage size), eval-frameworks (baseline v1,
sliced rubric, regression gate: v2 must beat v1 slice by slice, never
aggregate-only).

## V1 baseline diagnosis (viewed entry.png)
Strengths: cute face, side-glance, readable speech, limited palette.
Weaknesses by slice:
- S1: dog reads puppy in an armchair; burst coral cushion barely visible
  behind the fluff, so "exploded cushion" is asserted, not shown.
- S2: joke lands, but raised paw reads as waving/stop, not oath.
- S3: charm good; blush + beard work.
- S4: fluff is uniform scalloped clouds/popcorn in neat rows — drifts
  look arranged, no eruption, no evidence trail, cushion intact-looking.
- S5: clean but static/symmetric; bubble + head compete top-right.

## V2 concepts, sliced 1-5
A. "I'VE NEVER SEEN THIS CUSHION." Dog enthroned in the crater, torn
   coral cushion shell splayed in jagged petals around him, stuffing
   fountain behind his shoulders, one paw pressed to his chest in oath,
   scrap of coral fabric still hanging from his mouth corner, fluff
   moustache/beard, chin up, eyes glancing away, paw-print trail in
   fluff across the rug to the sofa. S1 5 S2 5 S3 5 S4 5 S5 4.
B. Halo of fluff, eyes closed, no text. S1 5 S2 3 S3 4 S4 3 S5 5.
   Quieter; loses verbal denial, v1's proven strength.
C. Dog pointing accusingly at a cat-shaped fluff pile. S1 4 S2 4 S3 4
   S4 3 S5 3. Second character dilutes criterion 1, blame gag muddier.
D. Press-conference podium of cushion remains, "NO COMMENT".
   S1 3 S2 4 S3 4 S4 3 S5 3. Sofa/cushion demoted to props.
E. Mid-shake fluff ring, "WHAT FLUFF?" S1 4 S2 5 S3 3 S4 4 S5 3.
   Motion kills the smug face (slice 3).

## Winner A — head-to-head gate vs v1 (must win before submit)
- S1: burst shell petals + stuffing fountain + crater seat show the
  exploded cushion v1 hid; wider 3-seat sofa, longer muzzle/feathered
  ears/plume tail read retriever, not puppy. WIN expected.
- S2: denial line is stronger (never seen it, while sitting in it) and
  paw-on-chest oath + fabric in mouth contradict it instantly. WIN.
- S3: chin-up smugness + away-glance + moustache keep v1 charm, add
  defiance. WIN/tie.
- S4: eruption, splayed shell, paw-print trail, airborne wisps tell
  before/during/after in one frame. WIN.
- S5: same limited palette/bold line; asymmetric staging (dog left of
  bubble) fixes top-right crowding; irregular wispy fluff replaces
  uniform clouds. WIN if fluff stays bold, not messy — check at render.
Gate rule: render, view full + thumbnail; if any slice regresses vs v1,
fix that variable only and re-render; do not submit a gate failure.

## Rendered gate verdict (full size + 256px thumbnail viewed)
Draft 1 failed S5 (fluff read as white rags, burst petals hidden, mouth
scrap read as tongue, paw prints as ghosts). One-variable fixes: lobed
irregular fluff, larger splayed petals, hanging stitched fabric scrap,
prints removed, fountain moved outward. Final vs v1: S1 WIN (torn coral
shell + crater visible, retriever proportions), S2 WIN (stronger denial
line, oath paw on chest), S3 WIN/tie (chin-up smugness kept), S4 WIN
(eruption + splayed shell + drifts), S5 WIN/tie (same palette, less
crowding). Gate PASS — submit v2.
