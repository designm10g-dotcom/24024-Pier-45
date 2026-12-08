"""Parametric theatre seating bank. Units: inches (ft where noted).
Focal point = centre stage, front edge, at origin. +Y away from stage, Z = floor elevation."""
import math

P = dict(
    mode="curved",        # "curved" or "straight"
    rows=16,
    d0_ft=12,          # first row to focal point
    spacing=36,       # back-to-back row spacing
    angle_deg=64,     # curved: included angle of the bank
    coff_ft=30,        # curved: centre of curvature behind focal point
    width_ft=50,       # straight: bank width
    seat_w=21,        # seat width, centre to centre
    sections=3,
    aisle=48,
    side_aisles=True,
    stagger=True,
    eye=44,           # seated eye height above floor
    stage_h=36,       # focal point height above row A floor
    C=4,             # sightline clearance (C-value)
    inc=0.5,           # riser rounding increment (rounded up)
)

def ceil_to(v, inc):
    return math.ceil(v / inc - 1e-9) * inc

def generate(p):
    d0, coff = p["d0_ft"] * 12, p["coff_ft"] * 12
    curved, th = p["mode"] == "curved", math.radians(p["angle_deg"])
    R0 = p["eye"] - p["stage_h"]          # eye height above focal point, row A
    rows, seats, par0 = [], [], {}
    for i in range(p["rows"]):
        D = d0 + i * p["spacing"]
        if i == 0:
            F, R = 0.0, R0
        else:
            prev = rows[-1]
            target = D / prev["D"] * (prev["R"] + p["C"])   # R(n+1) = D(n+1)/D(n) * (R(n) + C)
            F = ceil_to(target - R0, p["inc"])
            R = R0 + F
        r = D + coff
        L = r * th if curved else p["width_ft"] * 12
        side = p["aisle"] if p["side_aisles"] else 0
        S = p["sections"]
        sec = (L - 2 * side - (S - 1) * p["aisle"]) / S
        start = -L / 2 + side
        counts = []
        for k in range(S):
            n = max(0, int(math.floor(sec / p["seat_w"] + 1e-9)))
            if i == 0:
                par0[k] = n % 2
            if p["stagger"] and n > 0 and n % 2 != (par0[k] + i) % 2:
                n -= 1                     # shift half a seat on alternate rows
            counts.append(n)
            c = start + k * (sec + p["aisle"]) + sec / 2
            for j in range(n):
                u = c + (j - (n - 1) / 2) * p["seat_w"]
                if curved:
                    ph = u / r
                    x, y, rot = r * math.sin(ph), -coff + r * math.cos(ph), -math.degrees(ph)
                else:
                    x, y, rot = u, D, 0.0
                seats.append(dict(row=i, section=k + 1, seat=j + 1, x=x, y=y, z=F, rot=rot))
        rows.append(dict(i=i, D=D, R=R, F=F, counts=counts))
    return rows, seats

def row_name(i):
    s, i = "", i + 1
    while i > 0:
        i, m = divmod(i - 1, 26)
        s = chr(65 + m) + s
    return s

if __name__ == "__main__":
    rows, seats = generate(P)
    for r in rows:
        print(f"{row_name(r['i']):>3}  D={r['D']/12:6.2f} ft  floor={r['F']:6.2f} in  seats={sum(r['counts'])}")
    print("total seats:", len(seats))
    # In Rhino / GhPython:  import Rhino.Geometry as rg;  pts = [rg.Point3d(s["x"], s["y"], s["z"]) for s in seats]
