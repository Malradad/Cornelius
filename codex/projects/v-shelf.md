# Project: V-Shelf hanging cabinet (2026-11 / 12)

_Working memory for this project. Read after portrait.md when V-Shelf comes up.
✓ = maker confirmed or acted on · ~ = Cornelius's call, not yet confirmed_

## The piece
- A 36 × 18 × 12 in five-sided mitred box in green-stained birch ply, hung between two
  Ø18 mm brass-nickel rods, floor to ceiling, no wall fixing. Underside 3'-3¼" A.F.F.;
  rods 25" c/c, 5½" in from each end; disc plates at floor and ceiling.
- Each 1/2" door carries a triangular flap cut from the same door. It folds 180° down on
  a hidden cloth hinge along the V hairline, showing a linen-dressed back, and opens onto
  a low-iron glass V where a book leans. Walnut egg knobs.
- Joints (SD-303): 1/32" relief on every edge; doors mitre into the top's bevel (E4), so
  the door-to-top joint is a real hairline; door-to-door gap 1/16" (E2); the V is one hairline.
- Drawings: source shop set "V-Shelf Shop Drawings Rev B" (SD-001 to SD-701, 13 sheets),
  independent research, 2026-11-10. Grain is drawn vertical on every front face.
- ~ The idea in one sentence: **a boundary that divides without enclosing**. It belongs with
  Eleutheromania's curtains. So show it standing free in a room, never against a wall.

## Goal of the 2026-12-06 session
✓ Photoreal images for his business Instagram: a carousel of (1) hero room shot,
(2) V detail, (3) a shop-drawing sheet. Caption as render/concept.

## Pipeline that worked ✓
1. Detail shot: edit one existing render in ChatGPT image ("Astra"), **one change per pass**.
   Astra keeps geometry when the change is narrow. Gemini kept geometry but lost the material.
2. Hero: **Rhino base**. Flat colours per part, sun on, camera 30° off the face at 5' with a
   35 mm lens, verticals straight. Astra then only adds material, room and light.
   Script: tools/rhino/vshelf_hero_capture.py.
3. Finish in Photoshop. Exact geometry and joints are never fixed by prompt.
   Handoff for a local computer-use session: handoff/vshelf-photoshop/BRIEF.md.

## Visual decisions
- ✓ Drop AI-made references (the burl cabinet with the "Premium factory furniture" watermark).
  They import the AI look.
- ✓ Wood: uneven hand-applied stain, broken pale growth lines, satin oil. Not contour lines,
  not a gloss top.
- ✓ Deep bottle green (target about RGB 43,80,47 in light), never lime.
- ✓ Grain continuous through the V. The closed flap must nearly disappear.
- ✓ Floor: honed warm limestone. He rejected the oak; limestone is from his own villa palette.
- ✓ Lived-in room: lime plaster, skirting, one worn cognac mid-century chair, a garden view.
  No sheer curtains, plants or rug.
- ~ The book in the V: pale bone linen, so it doesn't read as wood.
- ~ Hairlines: very dark green, not pure black.

## AI-render tells checklist (use on every image)
1. Geometry against the drawings first: proportion 2:1, V closes at one point, centre seam
   straight, joints present, no phantom lips.
2. Every lit object casts a shadow on the floor and the wall, all pointing one way; each rod
   casts its own shadow.
3. Material: uneven stain, consistent sheen across faces, no repeating texture.
4. Consistency across the carousel: same green, same fabric, same grain.
5. Photographic finish: film grain, mild vignette, no pure black or white, 4:5.

## Status at end of 2026-12-06
- Detail (Astra v12): construction right; Photoshop pending (colour, lip in the opening,
  seam nudge, hairlines, fabric, grain).
- Hero (Astra v20): limestone floor, rod and wall shadows right. Pending: book, green hue,
  rod wall shadows, chair contact shadows, 4:5 crop, grain.
- Open: what grain will the built piece actually have (vertical per SD-303, or the broad
  figure in v12)? The render must match the build.

## Lessons for Cornelius
- He caught two things I missed: the V meeting point, and the door-to-top joint.
  Check core geometry and joints against the detail sheets before material or light.
- Read the detail sheets before writing any prompt about a joint.
- Don't give up on what the drawing says too early. Astra managed vertical grain on the
  second try.
