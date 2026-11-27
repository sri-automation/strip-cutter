# Feeder v8: new top roller for 2 × 628ZZ

The printed top (pinch) roller had worn. This is a new one: bigger, with a thicker wall, a tighter bearing bore, and printed in PETG-CF. Nothing else on the feeder changes.

![Preview](print_STL_feeder_v8/Top_Roller_v8_preview.png)

Everything is in `Documents\Strip_Cutter\v3`:

| What | Where |
|---|---|
| Bambu project (1 plate, PETG-CF, 0.6 mm nozzle) | `print_STL_feeder_v8\Top_Roller_v8_628_PETG-CF_0.6_nozzle.3mf` |
| Sliced plate (not started) | `print_STL_feeder_v8\Top_Roller_v8_628_PETG-CF_0.6_nozzle.gcode.3mf` |
| STL, STEP (print orientation) | `print_STL_feeder_v8\Top_Roller_v8_628.stl`, `.step` |
| Script | `cad\build14_top_roller.py` |

## What changed

| | Old roller | v8 |
|---|---|---|
| Tip diameter | 30.0 | **31.4** |
| Teeth | 56, 0.8 mm deep | 58, 0.9 mm deep (same tooth pitch) |
| Wall under the teeth | 2.1 mm | **2.75 mm** |
| Bore | 24.15 | **24.10** (tight push fit), 0.5 mm lead-in at each end |
| Width | 16 (two 628ZZ butted in the middle) | same |
| Tooth ends | sharp | 0.6 mm chamfer at both faces |

**Why only 1.4 mm bigger:** the roof of the v7 exit guide, just after the nip, sets the limit. With the v8 roller it clears:

- 0.18 mm with the rollers touching (gap stop backed right off);
- 0.4 mm with the gap stop at 1 mm;
- 0.5 mm with the net in;
- 1.3 mm under the arm's crossbar.

The side clearances to the exit-guide cheeks are 0.5 mm, the same as before. A bigger roller would hit the exit-guide roof before the rollers met.

## Material: PETG-CF

- **PETG-CF:** the stiffest of the three filaments, so it holds the bearings tight without creeping loose. It also wears more slowly, and its matte surface grips the net well. Your 0.6 mm nozzle already prints it.
- **Blue PETG:** tough, but softer. The worn roller was this kind of plastic.
- **White PLA:** creeps under the bearing press fit and gets soft when warm, so the bearings loosen. Don't use it here.

Dry the PETG-CF first if the spool has been open a while (65 °C, 4–6 h).

## Plate settings

| Setting | Value |
|---|---|
| Printer, nozzle | A1, 0.6 mm |
| Filament | Generic PETG-CF, 255 °C |
| Plate | Textured PEI, 70 °C |
| Layers | 0.2 mm (first layer 0.24) |
| Walls | 6, so the whole ring prints as solid walls, with no infill |
| Outer / inner wall speed | 50 / 100 mm/s, for accurate teeth |
| Supports, brim | none |
| Time, filament | about 30 min, 5.2 g |

The roller prints lying flat, axis up. The teeth and the bore are then drawn by the perimeters, so they are round and strong.

## Fitting

1. **Check the bearings.** A 628ZZ is 24 mm across and 8 mm wide. (A 688ZZ is 16 × 5 and does not fit this roller.)
2. **Press in the bearings.** Press one 628ZZ in from each face with a vise and two flat plates, until they meet in the middle and sit flush with the faces.
   - If one will not go in, scrape the bore lightly.
   - If one is loose, use a drop of bearing-retaining compound.
3. **Assemble on the arm, as before.**
   - Order: M8×40 → washer → roller → washer → arm → M8 nylock.
   - Tighten the nylock firmly. It clamps only the inner rings, so the roller still spins freely.
4. **Set the gap again.** The roller now sits about 0.7 mm higher at the same gap.
   - With no net loaded, screw the gap stop down (about half a turn) until the gap is about 1 mm.
   - Lock the nut.
   - Keep the stop set at 0.5 mm or more, so the teeth never run on the exit-guide roof.
5. **Check before running.** Spin the roller by hand: nothing should rub. Then load the net and set the knob as before.
