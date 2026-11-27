"""Strip Cutter feeder - top (pinch) roller v8, for 2 x 628ZZ (8 x 24 x 8).

Replaces the worn 628 roller (tip dia 30, root 28.4, bore 24.15, 56 teeth, 16 wide).
  - Tip dia 31.4 (+1.4): the most the v7 exit guide allows. Its roof just after the nip
    (x -29.6, z 72 in the machine model) is 0.17 mm from the tips with the rollers touching,
    0.4 mm with the gap stop at 1 mm, 0.7 mm with the net in. The v7 arm crossbar is 1.3 mm above.
  - 58 teeth, 0.9 mm deep (was 56 x 0.8), same tooth pitch (1.70 mm at the tip).
  - Root dia 29.6: wall under the teeth 2.75 mm (was 2.1).
  - Bore 24.10 for a tight push-in fit of the bearings (was 24.15), 0.5 mm lead-in at each end.
    Straight through: the two bearings butt in the middle, as before, so the nylock clamps
    inner ring to inner ring.
  - Tooth ends chamfered 0.6 mm at both faces.
Printed lying flat (axis vertical).
"""
import math, os
from build123d import *
R_TIP, R_ROOT, N = 15.7, 14.8, 58
W = 16.0
R_BORE = 24.10 / 2
CH_BORE, CH_TIP = 0.5, 0.6

def build():
    pts = []
    for i in range(2 * N):
        r = R_TIP if i % 2 == 0 else R_ROOT
        a = math.pi * i / N
        pts.append((r * math.cos(a), r * math.sin(a)))
    with BuildPart() as p:
        with BuildSketch():
            Polygon(*pts, align=None)
        extrude(amount=W)
        # tooth-end chamfers: cut everything outside a 45 deg cone at each face
        ring = (Solid.make_cylinder(R_TIP + 2, CH_TIP + 0.01, Plane.XY.offset(-0.01))
                - Solid.make_cone(R_TIP - CH_TIP, R_TIP + 0.02, CH_TIP + 0.01, Plane.XY.offset(-0.01)))
        add(ring, mode=Mode.SUBTRACT)
        ring2 = (Solid.make_cylinder(R_TIP + 2, CH_TIP + 0.01, Plane.XY.offset(W - CH_TIP))
                 - Solid.make_cone(R_TIP + 0.02, R_TIP - CH_TIP, CH_TIP + 0.01, Plane.XY.offset(W - CH_TIP)))
        add(ring2, mode=Mode.SUBTRACT)
        # bore with lead-in chamfers
        add(Solid.make_cylinder(R_BORE, W + 2, Plane.XY.offset(-1)), mode=Mode.SUBTRACT)
        add(Solid.make_cone(R_BORE + CH_BORE + 0.01, R_BORE - 0.01, CH_BORE + 0.02, Plane.XY.offset(-0.01)), mode=Mode.SUBTRACT)
        add(Solid.make_cone(R_BORE - 0.01, R_BORE + CH_BORE + 0.01, CH_BORE + 0.02, Plane.XY.offset(W - CH_BORE - 0.01)), mode=Mode.SUBTRACT)
    return p.part.solids()[0]

if __name__ == '__main__':
    b = build()
    bb = b.bounding_box()
    print('valid', b.is_valid, 'volume %.2f cm3' % (b.volume / 1000), 'bbox', [round(v, 2) for v in (bb.min.X, bb.min.Y, bb.min.Z, bb.max.X, bb.max.Y, bb.max.Z)])
    export_step(b, 'out/Top_Roller_v8_628.step')
    export_stl(b, 'out/Top_Roller_v8_628.stl', tolerance=0.005, angular_tolerance=0.05)
