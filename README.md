# Theatre Seating Bank Configurator

Parametric seating bank for Pier 45 / Shed C: rows, aisles, stagger and a sightline rake worked out from a C-value.

## Files

| File | What it is | How to run it |
|---|---|---|
| `seating_bank.py` | Python generator: prints the row schedule and builds seat coordinates | VS Code ▶, or `python seating_bank.py` in a terminal |
| `configurator.html` | Interactive version with plan, section and exports | Download and open it in any browser |

## Changing the layout

Edit the values in `P = dict(...)` at the top of `seating_bank.py`, then run it again.

- Units are inches; values ending in `_ft` are in feet.
- The focal point (centre stage, front edge) is at the origin. +Y runs away from the stage and Z is the floor elevation.
- Rake formula: R(n+1) = D(n+1) / D(n) × (R(n) + C). Each riser is rounded up to `inc`.

## In Rhino

In Rhino 8, open `ScriptEditor` and run `seating_bank.py`, adding at the end:

```python
import Rhino.Geometry as rg, scriptcontext as sc
for s in seats:
    sc.doc.Objects.AddPoint(rg.Point3d(s["x"], s["y"], s["z"]))
```

Check row clear widths and aisle-stair risers against the code that applies to this project.
