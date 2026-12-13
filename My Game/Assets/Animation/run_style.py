# Sukuna's sprint: same planted-foot solver as the walk, different gait + upper body.
import math, walk_core as W
TAU = 2 * math.pi

RUN = dict(CYCLE_FRAMES=20, BETA=0.36, STRIDE=4.6, HS_ANGLE=24.0, TOE_OUT=2.0, FOOT_X=0.52,
           SWING_LIFT=0.62, MARGIN=0.004)

def torso_pose(u):
    pitch = -9.0 + 1.4 * math.cos(2 * TAU * (u - 0.10))      # leans into the run, sinks a touch on each landing
    yaw = -7.5 * math.cos(TAU * (u - 0.04))                  # shoulders drive against the legs
    roll = -2.4 * math.sin(TAU * (u - 0.03))
    px = 0.04 * math.sin(TAU * u)
    return (pitch, yaw, roll), (px, 0.0, -0.06)

def bob_shape(u):                                            # low at mid stance, high in the flight phase
    return -0.07 * (1.0 + math.cos(2 * TAU * (u - 0.17)))

def neck_pose(u):
    pitch = 6.5 - 1.1 * math.cos(2 * TAU * (u - 0.13))       # eyes stay level over the lean
    yaw = 6.4 * math.cos(TAU * (u - 0.08))
    roll = 1.2 + 1.9 * math.sin(TAU * (u - 0.07))
    return (pitch, yaw, roll)

def arm_pose(side, u):
    # pumping arms: fast drive forward, looser swing back (2nd harmonic), loose and slightly out from the body
    if side == "R":
        lag = 0.045
        w = TAU * (u - lag)
        x = 6.0 - 40.0 * math.cos(w) - 6.0 * math.sin(2 * w)
        z = 9.0 + 3.0 * math.cos(w)
        return (x, -4.0 - 4.0 * math.cos(w), z)
    lag = 0.06
    w = TAU * (u - lag)
    x = 6.0 + 37.0 * math.cos(w) + 5.0 * math.sin(2 * w)
    z = -(9.5 + 3.0 * math.cos(w + math.pi))
    return (x, 4.0 - 4.0 * math.cos(w + math.pi), z)

DROP = 0.0

def _bob(u):
    return bob_shape(u) - DROP

def build_run():
    """build, then lower the body until no planted leg has to stretch (lift never below MARGIN)."""
    global DROP
    DROP = 0.0
    for _ in range(4):
        frames, info = _build_once()
        low = min(min(f["rleg"][1][1], f["lleg"][1][1]) for f in frames)
        if low >= RUN["MARGIN"] - 1e-6:
            info["drop"] = DROP
            return frames, info
        break
    info["drop"] = DROP
    return frames, info

def _build_once():
    saved = {k: getattr(W, k) for k in list(RUN) + ["torso_pose", "bob_shape", "neck_pose", "arm_pose", "_upper"]}
    try:
        for k, v in RUN.items():
            setattr(W, k, v)
        W.torso_pose, W.bob_shape, W.neck_pose, W.arm_pose = torso_pose, _bob, neck_pose, arm_pose
        W._upper = lambda u: torso_pose(u)
        return W.build(n=RUN["CYCLE_FRAMES"], oversample=24)
    finally:
        for k, v in saved.items():
            setattr(W, k, v)
