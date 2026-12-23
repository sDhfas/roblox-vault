# Effect preview without Roblox

Runs the REAL effect module of a move outside Roblox (in a tiny copy of Roblox, `mock.luau`), puts the real animation from the `.blend` clips on a figure, and draws the blocks as a picture sheet.
Made on 2026-12-23 because Studio draws nothing while the PC's screen is off. Good for shape, place, size and timing. **Not** for Roblox's light, glow, sounds or how it feels to play.

| File | What it does |
|---|---|
| `mock.luau` | the tiny copy of Roblox: parts, CFrame, tweens, time |
| `sim_ryu.luau`, `sim_kashimo.luau`, `sim_choso.luau`, `sim_mecha.luau` | what gets played: the four moves and the punches of a class against one dummy. Copy one for another class |
| `sim_head.luau` | what all of them share (the figure, the dummy, stand-ins for the big shared scripts) |
| `build.py` | puts everything together, runs it, writes the blocks of the kept moments to a text file |
| `draw.py` | draws them: name of the move, pictures per row, size, camera from, camera to |
| `film.c` | the same as a film, 60 pictures a second, 20 times faster |

```
pip install bpy opencv-python-headless numpy
ANIM=../../Animation/v9  SRC=<folder with the game's Shared modules as .lua>  LUAU=<luau program>  python3 build.py sim_mecha.luau BlenderMecha out.txt CastKit,PixelFX,MechaData,BlenderMecha,MechaFX Mecha   # Ryu: sim_ryu.luau BlenderRyu ... RyuData,BlenderRyu,RyuFX Ryu
python3 draw.py out.txt sheet.jpg max 4 660 400 62  15 6.5 7  -1 3.6 -10
```

As a film: `FILM=1` in front of `python3 build.py ...`, then
```
gcc -O3 -march=native -ffast-math -o film film.c -lm
./film out.txt 1184 496 62  15 6.5 7  -1 3.6 -10  max | ffmpeg -f rawvideo -pix_fmt rgb24 -s 1184x496 -r 60 -i - -pix_fmt yuv420p max.mp4
```

- The luau program is on github.com/luau-lang/luau (Releases).
- The figure looks along -Z like in Roblox. Light is one sun plus a blur for neon, nothing more.
