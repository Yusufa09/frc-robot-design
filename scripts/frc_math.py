"""FRC geometry helpers. Inches and degrees unless noted. No dependencies."""
import math

IN = 0.0254


def htd_pitch_radius(teeth, pitch_mm=5):
    return teeth * pitch_mm / (2 * math.pi) / 25.4


def belt_length_teeth(n1, n2, center, pitch_mm=5):
    """Exact-enough belt length in teeth for a center distance in inches."""
    c = center * 25.4
    return (2 * c + (n1 + n2) / 2 * pitch_mm + ((n2 - n1) * pitch_mm) ** 2 / (4 * math.pi ** 2 * c)) / pitch_mm


def belt_center(n1, n2, belt_teeth, pitch_mm=5):
    """Center distance (in) for a stock belt."""
    b = belt_teeth * pitch_mm - (n1 + n2) / 2 * pitch_mm
    k = ((n2 - n1) * pitch_mm) ** 2 / (4 * math.pi ** 2)
    return (b + math.sqrt(b * b - 8 * k)) / 4 / 25.4


def chain_pitch_radius(teeth, pitch=0.25):   # #25 chain
    return pitch / (2 * math.sin(math.pi / teeth))


def chain_links(n1, n2, center, pitch=0.25):
    c = center / pitch
    return 2 * c + (n1 + n2) / 2 + ((n2 - n1) / (2 * math.pi)) ** 2 / c


def gear_center(n1, n2, dp=20):
    """8T pinions sold as '10T center distance' must be entered as 10."""
    return (n1 + n2) / (2 * dp)


def bolt_circle(center, radius, n, start=0):
    return [(center[0] + radius * math.cos(math.radians(start + 360 / n * k)),
             center[1] + radius * math.sin(math.radians(start + 360 / n * k))) for k in range(n)]


def hexagon(center, across_flats=0.5, start=0):
    """Corner diameter is across_flats/cos(30): 0.577 for 1/2 hex, so clearance bores need > 0.60."""
    return bolt_circle(center, across_flats / 2 / math.cos(math.pi / 6), 6, start)


def third_point(a, ra, b, rb, side=1):
    """Point at distance ra from a and rb from b (places idlers and reversing gears)."""
    d = math.dist(a, b)
    x = (ra * ra - rb * rb + d * d) / (2 * d)
    h = math.sqrt(ra * ra - x * x)
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    return a[0] + x * ux - side * h * uy, a[1] + x * uy + side * h * ux


def lewis_ksi(torque_inlb, teeth, dp, face, y):
    """Quick gear-tooth bending stress. y = Lewis form factor (about 0.20 at 10T, 0.28 at 14T, 0.32 at 20T)."""
    return torque_inlb / (teeth / dp / 2) * dp / (face * y) / 1000


def hex_shaft_ksi(torque_inlb, moment_inlb=0, af=0.5):
    tau, sig = torque_inlb / (0.188 * af ** 3), moment_inlb / (0.120 * af ** 3)
    return math.sqrt(sig ** 2 + 3 * tau ** 2) / 1000


def shot_window(front_edge, goal_height, opening, exit_height, angle, ball_d, ball_lb, spin=0.0, cd=0.5):
    """Speeds (m/s) that land a ball in a level opening. Distances in inches from the ball exit.

    spin: lift coefficient, about +0.1 for backspin and -0.1 for topspin (assumed, tune on a real shooter).
    Returns (slowest, fastest, entry_angle) or None.
    """
    m, d = ball_lb * 0.4536, ball_d * IN
    k = 0.5 * 1.2 * math.pi * d * d / 4 / m
    good = []
    for i in range(300, 2000, 5):
        v = i / 100
        vx, vz = v * math.cos(math.radians(angle)), v * math.sin(math.radians(angle))
        x, z, at_edge = 0.0, exit_height * IN, None
        while z > 0 and x < 20:
            s = math.hypot(vx, vz)
            vx, vz = vx - k * s * (cd * vx + spin * vz) * .002, vz - (9.81 + k * s * (cd * vz - spin * vx)) * .002
            pz, x, z = z, x + vx * .002, z + vz * .002
            if at_edge is None and x >= front_edge * IN:
                at_edge = z
            if vz < 0 and pz >= goal_height * IN > z:
                if at_edge and at_edge > goal_height * IN + d / 2 and front_edge * IN + d / 2 < x < (front_edge + opening) * IN - d / 2:
                    good.append((v, math.degrees(math.atan2(-vz, vx))))
                break
    return (good[0][0], good[-1][0], good[len(good) // 2][1]) if good else None


if __name__ == "__main__":
    print("12T:15T on a 125T belt, center:", round(belt_center(12, 15, 125), 3), "in")
    print("16T:24T #25 chain at 8.09 in:", round(chain_links(16, 24, 8.088), 2), "links")
    print("50T:10T 20DP center:", gear_center(50, 10), "in")
