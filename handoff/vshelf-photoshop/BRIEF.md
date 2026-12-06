# V-Shelf: Photoshop finishing brief

_For a local Claude session using computer use. Paste this whole file as your first message,
with this folder open. Prepared by Cornelius (creative director) on 2026-12-06._

---

## 1. What this is

**V-Shelf** is a hanging cabinet designed by Meshal Alradadi: a 36 × 18 × 12 in mitred box in
green-stained birch plywood, hung between two floor-to-ceiling brass-nickel rods with no wall fixing.
Each door carries a triangular flap that folds down along a hairline V, opening onto a glass V where a
book leans. The images are AI renders built on a Rhino base. They are going on his business Instagram
as a carousel: (1) hero shot, (2) V detail, (3) a shop-drawing sheet. Captions will say "render".

Your job: **finish both images in Photoshop so they read as photographs from a real furniture shoot.**
Most of the geometry is right and must not move. You're fixing light, colour, one prop and the
photographic finish.

## 2. Files in this folder

| File | What it is |
|---|---|
| `hero_input_v20.webp` | Hero shot, 1322 × 1190. **Part A.** |
| `detail_input_v12.webp` | V detail close-up, 2000 × 2000. **Part B.** |
| `colour_target_v9.webp` | An earlier detail shot. Its green is the target colour for both images. Use it only as a reference. |
| `vshelf_finish.jsx` | Script for the mechanical last step (crop 4:5, resize, grain, export). Run it at the end of Part A. |

Make a new folder `out/` beside these files for everything you save.

## 3. Rules. Do not break these.

1. **Leave the cabinet's geometry alone.** No moving, scaling, warping or redrawing the box, doors, flaps,
   knobs, V hairline, rods or plates, except for the exact pixel nudges Part B asks for. If a step
   would change geometry, **stop and ask Meshal.**
2. **Work non-destructively.** Open the input, save it immediately as a PSD in `out/` (`VShelf_hero_work.psd` / `VShelf_detail_work.psd`), and do every fix on
   its own **named** layer or adjustment layer inside a group called `CORNELIUS FIXES`. Never paint on the
   original pixels. Save the PSD after each step.
3. **Generative Fill only inside tight selections**, and only where this brief allows it: the book, and
   contact shadows. Never let a selection cross a cabinet edge, a hairline or a rod.
4. **Look before and after every step.** Zoom to 100% on the area you changed, take a screenshot, and
   compare. Then zoom out to fit and check the whole image. Undo anything that looks painted or
   CG.
5. **Restraint.** Make each adjustment as small as works. If you aren't sure an effect reads as real, use
   less.
6. **No red** anywhere in added elements. Red is not part of his palette.
7. If Photoshop asks for a sign-in, a download or a purchase, stop and tell Meshal. Do not accept on his
   behalf.

## 4. Part A: the hero shot (`hero_input_v20.webp`)

Coordinates are in pixels on the 1322 × 1190 original, measured from the top left.

**Already right (keep):** the limestone floor; the two parallel rod shadows on the floor, each starting
at its own disc plate; the cabinet's soft floor shadow; its soft shadow on the back wall to the right
(about x 860–1150, y 600–800); the plaster, the garden view, the cognac chair at the right edge.

### A1. The book (most important)
It reads as a brown wooden wedge (around x 615–680, y 595–665). It's the same brown as the knobs, so
nobody sees a book. Replace it with **a cloth-bound hardback in pale bone-white linen**: a slightly
darker spine, a thin line of cream page edges, leaning at the same angle against the glass.
- Method: select only the book's current shape, slightly expanded. Stay inside the niche and well
  away from the frame edges and the glass hairline. Generative Fill: "pale bone-white linen
  cloth-bound hardback book, spine and cream page edges visible, leaning, soft shadow".
- Keep the glass edge line in front of it: if the fill covers it, restore it from the original with a mask.
- Light: the niche is in shade, so the book is a soft warm off-white, never pure white. It must be
  the brightest thing in the niche and darker than the sunlit wall.
- **If Generative Fill isn't available, skip A1 and report it.** Don't try to paint a book by hand.

### A2. Cabinet colour
The cabinet is olive-yellow green: its front measures about RGB (40, 62, 35). The target is the deeper,
slightly bluer bottle green of `colour_target_v9.webp`: mid-tones about RGB (43, 80, 47) in full light.
The hero front is in partial shade, so it should end up a little darker than that, with the same hue.
- Method: Select Subject or Object Selection on the cabinet only (no rods), refine the edge, then add
  a Hue/Saturation layer, `Cabinet hue`, masked to it. Hue +4 to +8 toward cyan, saturation 0 to −5,
  lightness +0 to +3. Use a Curves layer if needed.
- Keep the sunlit stripes on the left end panel warm and bright. Don't flatten them.
- Check: the green still reads as wood with uneven stain, not paint.

### A3. Grain lines
The pale growth lines on the doors are a little too yellow and bright. Inside the cabinet mask, use
Select → Color Range to pick the pale lines (fuzziness about 40), then add a Hue/Saturation layer,
`Grain lines`: saturation −20, lightness −10. They should still be visible, only quieter.

### A4. Shadows that are missing
- **Rods on the wall:** each rod should cast a thin, soft vertical shadow on the back wall, offset to the
  right by the same distance as the cabinet's wall shadow (about 290 px). That puts them near x ≈ 820 and
  x ≈ 1070. They only show where sunlight hits the wall, and fade where the wall is already in shade.
  Paint them on a Multiply layer, `Rod wall shadows`, with a soft brush in warm dark brown at 15–25%
  opacity, blurred about 4–6 px. Very subtle.
- **Chair contact shadows:** where the chair's legs meet the floor (around x 1180, y 1015, and the
  front leg), add a small soft dark contact shadow on a Multiply layer, `Chair contact`.

### A5. Leaf light on the wall
It's already toned down. If the dappled pattern on the wall above and left of the cabinet still looks
like a stock effect at 100%, lower its contrast another 10–15% with a masked Curves layer, `Wall dapple`.
Optional.

### A6. Photographic finish (before the script)
On top of the group, in this order:
1. `Tone`: Curves, very slight S, with the black point lifted 3–5 levels so it doesn't go to pure black.
2. `Vignette`: darken the corners about 8–12%, soft. Not noticeable on its own.
3. `Sharpen`: a stamped copy (Ctrl/Cmd+Alt+Shift+E) with Smart Sharpen, about 40%, radius 0.6 px,
   applied to the cabinet and rods only via a mask.

### A7. Crop, grain and export: run the script
File → Scripts → Browse → `vshelf_finish.jsx`. It works on a **duplicate**:
- Crops to 4:5 at full height (952 px wide, from x ≈ 300). The cabinet lands on the left third, the edge
  of the chair stays on the right, and the window goes out of frame.
- Resizes to 1080 × 1350 and adds a film-grain layer (Overlay, Gaussian, monochrome).
- Saves `out/VShelf_hero_IG.psd` and `out/VShelf_hero_1080x1350.jpg` (sRGB).

Then check the crop: cabinet on the left third, no part of the cabinet or the right rod's floor plate cut
off. If it's wrong, undo, adjust the crop by hand to 4:5, and run it again.

### Part A acceptance checklist
- [ ] Cabinet, rods and plates are pixel-identical in position and shape to the input
- [ ] The book reads as a pale cloth book at phone size
- [ ] The green matches the target's hue and reads as stained wood
- [ ] Every shadow points the same way, to the right: floor, wall, rods, chair
- [ ] Nothing pure black, nothing pure white except bright sky through the window
- [ ] At 100%: no smudges, halos, seams or repeated texture from your edits
- [ ] Shown at phone size, it reads as a photograph

## 5. Part B: the detail shot (`detail_input_v12.webp`)

Same rules. Work in `out/VShelf_detail_work.psd`. This one needs pixel-level care.

1. **Colour:** match the same bottle green as Part A (target hue as in A2). This image is currently too
   bright: about RGB (61, 109, 56). Darken and desaturate toward the target until the two images look
   like the same cabinet side by side.
2. **The lip in the opening:** a thick lit strip with horizontal grain runs across the top of the left
   opening, just under the top joint. The camera looks down on the top, so it couldn't see that face.
   Remove it by continuing the dark interior back panel up to the joint line (clone stamp or a tight
   Generative Fill: "dark green wood interior panel, in shadow"). The joint line itself stays.
3. **The centre seam:** where the V's hairline, the bottom of the left opening and the door gap meet, all
   three must meet at **one** point, and the vertical gap must be one straight line. Draw a vertical guide
   on the lower door gap, then check the upper part against it. If it's off by 1–3 px, select a narrow
   strip and nudge it onto the guide, then clone along the grain. This is the only geometry change
   allowed.
4. **Hairlines:** the joint lines are pure black. Lift them to a very dark green (about RGB 20, 32, 22),
   using Color Range on the darkest values inside a mask that covers only the hairlines. The gap between
   the doors may stay a little darker than the V and the top joint.
5. **Fabric:** the linen triangle has rows of scrambled weave. Patch them with the Patch tool or clone
   stamp from clean areas of the same fabric, following the weave direction. It should read as real linen.
6. **Wood surface:** at 100% there's a fine wormy pattern over the wood. A film-grain layer (Overlay,
   about 3%, monochrome) hides it. Don't blur the wood.
7. Export `out/VShelf_detail_1080x1350.jpg` as a 4:5 crop (1080 × 1350, sRGB) that keeps the V, both
   knobs and the top joint. Crop from the full image and centre the V horizontally.

## 6. When you're done

Report back with:
- A side-by-side screenshot of the two exported JPEGs.
- 100% crops of: the book, the centre seam in the detail, one rod's wall shadow.
- Anything you skipped or weren't sure about, and why.

Meshal will bring the results back to Cornelius for the final check.
