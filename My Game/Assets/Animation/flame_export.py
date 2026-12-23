# flame_export.py - turns RigAnimator joint frames (from Blender, or flame_core.build() directly) into the "Flame"
# block of ReplicatedStorage.Shared.BlenderBossCasts (60 fps, 27 columns incl. legs). Used by SukunaWalk_R6.py (v4).
import walk_core as W
import flame_core


def _num(x):
    if abs(x) < 5e-6:
        return "0"
    return ("%.4f" % x).rstrip("0").rstrip(".")


def block(joint_frames):
    rows = W.luau_rows(joint_frames)
    body = ",\n".join("{" + ",".join(_num(x) for x in r) + "}" for r in rows)
    return "Flame={\n" + body + ",\n},"


def module(joint_frames, blend_name, source):
    return ("-- Flame Arrow cast (Blender %s, action SukunaFlameArrow_R6 = flame_core.py, %s).\n"
            "-- 60 fps, release at frame %d = %.2f s (= SukunaData.Flame.Windup). Paste over the Flame={...} block of\n"
            "-- ReplicatedStorage.Shared.BlenderBossCasts.\n" % (blend_name, source, flame_core.RELEASE, flame_core.RELEASE / flame_core.FPS)
            + block(joint_frames) + "\n")


if __name__ == "__main__":
    import sys
    text = module(flame_core.build(), "SukunaWalk_R6.blend", "flame_core.build() (dry run)")
    open(sys.argv[1] if len(sys.argv) > 1 else "out/SukunaFlameArrow.lua", "w", encoding="utf-8").write(text)
    print(len(text), "chars")
