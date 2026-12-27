"""MuJoCo check: does ball-shaped game material actually move through a mechanism, or does it stall?

Side view is x (forward), z (up); every item spans the width in y. Inches in, seconds out.
Edit CASES or import run()/table(). Predictions depend on assumed friction: compare designs, do not trust absolute rates.
  python ball_flow.py          runs the example (a roller bed against a sloped belt floor)
Needs mujoco and numpy.
"""
import math, random
import numpy as np

I = .0254


class Scene:
    def __init__(self, half_width=11.25): self.w, self.g, self.b, self.drive = half_width, [], [], []

    def box(self, x0, x1, z0, z1, mu=.3, y0=None, y1=None):
        y0, y1 = -self.w if y0 is None else y0, self.w if y1 is None else y1
        self.g.append(f'<geom type="box" size="{(x1-x0)/2*I} {(y1-y0)/2*I} {(z1-z0)/2*I}" pos="{(x0+x1)/2*I} {(y0+y1)/2*I} {(z0+z1)/2*I}" friction="{mu} .005 .0005" priority="1"/>'); return self

    def side_walls(self, x0, x1, z0, z1): return self.box(x0, x1, z0, z1, y0=self.w, y1=self.w + .5).box(x0, x1, z0, z1, y0=-self.w - .5, y1=-self.w)

    def ramp(self, x0, z0, x1, z1, mu=.3, t=.125):   # top surface from (x0, z0) to (x1, z1), x0 < x1
        L = math.dist((x0, z0), (x1, z1)); nx, nz = -(z1 - z0) / L, (x1 - x0) / L; a = -math.degrees(math.atan2(z1 - z0, x1 - x0))
        self.g.append(f'<geom type="box" size="{L/2*I} {self.w*I} {t/2*I}" pos="{((x0+x1)/2-nx*t/2)*I} 0 {((z0+z1)/2-nz*t/2)*I}" euler="0 {a} 0" friction="{mu} .005 .0005" priority="1"/>'); return self

    def roller(self, x, z, r, speed, mu=1.0, lanes=None):
        """speed is the surface speed in m/s: positive when the TOP of the roller moves toward +x."""
        n = f"r{len(self.b)}"; lanes = lanes or [(0, 2 * self.w - .4)]
        g = "".join(f'<geom type="cylinder" size="{r*I} {w/2*I}" pos="0 {y*I} 0" euler="90 0 0" friction="{mu} .005 .0005" priority="1" mass=".3"/>' for y, w in lanes)
        self.b.append(f'<body name="{n}" pos="{x*I} 0 {z*I}"><joint name="{n}" type="hinge" axis="0 1 0" damping=".0005" armature=".01"/>{g}</body>'); self.drive.append((n, speed / (r * I))); return self

    def belt(self, x0, z0, x1, z1, speed, mu=1.0, r=.28, step=.6):
        """A flat belt, drawn as many tiny rollers just under the top surface."""
        n = max(1, int((x1 - x0) / step))
        for k in range(n + 1): self.roller(x0 + (x1 - x0) * k / n, z0 + (z1 - z0) * k / n - r, r, speed, mu)
        return self


def run(build, start, exit_when, ball_d, ball_lb, seconds=8, settle=1.2, seed=0, push=None):
    """build(Scene) adds the mechanism. start(i, rng) -> (x, y, z). exit_when(x, y, z) -> True once a ball is through.
    push: optional speed (m/s, toward -x) and x limit, e.g. (1.8, 21.5), for driving into balls on the floor."""
    import mujoco
    rng = random.Random(seed); s = Scene(); build(s); n = 0; P = []
    while (p := start(n, rng)) is not None: P.append(p); n += 1
    balls = "".join(f'<body name="b{i}" pos="{p[0]*I} {p[1]*I} {p[2]*I}"><freejoint/><geom type="sphere" size="{ball_d/2*I}" mass="{ball_lb*.4536}" friction=".5 .01 .001" solref=".012 1" solimp=".7 .95 .01"/></body>' for i, p in enumerate(P))
    act = "".join(f'<velocity joint="{j}" kv="2" forcerange="-6 6"/>' for j, _ in s.drive)
    M = mujoco.MjModel.from_xml_string(f'<mujoco><option timestep=".002" integrator="implicitfast" cone="elliptic"/><compiler angle="degree"/><size memory="60M"/><worldbody>{"".join(s.g)}{"".join(s.b)}{balls}</worldbody><actuator>{act}</actuator></mujoco>'); D = mujoco.MjData(M)
    j = [M.body(f"b{i}").jntadr[0] for i in range(n)]; q, v = np.array([M.jnt_qposadr[a] for a in j]), np.array([M.jnt_dofadr[a] for a in j])
    for _ in range(int(settle / .002)): mujoco.mj_step(M, D)
    D.ctrl[:] = [w for _, w in s.drive]; t0, done, times = D.time, np.zeros(n, bool), []
    while D.time - t0 < seconds and not done.all():
        if push:
            far = (D.qpos[q] / I > push[1]) & ~done; D.qvel[v[far]] = np.minimum(D.qvel[v[far]], -push[0])
        mujoco.mj_step(M, D)
        for i in np.where(~done)[0]:
            if exit_when(*(D.qpos[q[i] + k] / I for k in range(3))):
                done[i] = True; times.append(D.time - t0); D.qpos[q[i]:q[i] + 3] = [-60 * I, (i - n / 2) * .2, 1]; D.qvel[v[i]:v[i] + 6] = 0
    return times, [tuple(round(float(D.qpos[q[i] + k] / I), 1) for k in range(3)) for i in range(n) if not done[i]]


def table(cases, seeds=4, **kw):
    for name, build in cases.items():
        R = [run(build, seed=s, **kw) for s in range(seeds)]; fed = sum(len(t) for t, _ in R); tot = fed + sum(len(l) for _, l in R); rate = [len(t) / t[-1] for t, _ in R if t]
        print(f"{name}: {100*fed/tot:.0f}% through, {np.mean(rate) if rate else 0:.1f} per second, stuck at {[p for _, l in R for p in l][:5]}", flush=True)


if __name__ == "__main__":
    def common(s):
        s.side_walls(-9, 22, 6, 60).box(1.06, 1.19, 14.6, 60).box(13, 13.3, 6, 60).box(-9, 13, 5.5, 6.4)
        s.roller(-1, 7.6, .625, -4).roller(-3.66, 7.6, .625, -4).roller(-1, 15.2, 1.5, 4)
    def bed(s):
        common(s)
        for x in (1.8, 4.46, 7.11, 9.77, 12.4): s.roller(x, 7.6, .625, -3)
    def belts(s): common(s); s.belt(1.3, 8.225, 12.6, 9.47, -3)
    start = lambda i, r: ((4.6, 9.8)[i % 6 // 3] + r.uniform(-.2, .2), (-7, 0, 7)[i % 3] + r.uniform(-.5, .5), 13 + i // 6 * 6.3) if i < 18 else None
    table({"bare powered rollers": bed, "belts sloped down to the shooter": belts}, start=start, exit_when=lambda x, y, z: x < -4.6, ball_d=5.91, ball_lb=.474)
