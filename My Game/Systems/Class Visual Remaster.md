# Class visual remaster

December 23, 2026 • [[Garuda]] • [[Noritoshi Kamo]] • [[REF - Mai Guns v2]]

The class equipment lives on the player's existing R6 avatar. These six client ModuleScripts belong under ReplicatedStorage.Shared. No changes to server hit tests, cooldowns, stats, inputs, rigs, animation clips, sound assets or camera tracks.

- **Yuki** uses one GarudaFollower per character. ClassArt builds the ridged skull with a pair of sockets, ember pupils, two long prongs and a recessed mouth. It replaces the old head and eyes. The skull follows sample 1 in both movement branches. The tapered vertebrae and blue fins use the existing textured Garuda meshes. The 36 path samples position 65 parts in a single model. Ball, whip, coil and return continue to use the same actor.
- **Mai** uses the existing hand and torso mounts. ClassArt dresses the cloned revolver, AR, sniper and rocket launcher. ClassInk supplies the six-slot spin, muzzle frames, traveling tracers, fragments, exhaust and explosive impact.
- **Kamo** uses the back and hand positions already in KamoBow. The bow has horn tips and new bindings. The arrow shares its finish in hand and in flight. KamoFX uses gathered fragments, compression, a layered piercing beam, alternating edge impacts, a closing seal and a pulsing ground effect for Flowing Red Scale.
- **Runtime** uses existing MoveFX.Fire assets, CastKit and PixelFX pools. Keep ClassInk's lazy PixelFX load to avoid a MoveVFX dependency loop. All art is client-side. No upload is needed.

## Files and review

The project folder is `C:/Users/doosm/Documents/Codex/2026-12-12/s/outputs/ClassRemaster`. Equipment.blend is the straight equipment sheet. Garuda.blend and Garuda.mp4 show one follower on samples from GarudaFollower.Solve. The Blender preview uses material swatches and fixed lighting. Live movement also responds to the player and nearby targets. The preview does not show the live game renderer or the ball transition.

The editable Blender builds use the original My Game/Assets folder as their final argument after -- and run in isolated background Blender. Run design.py with Python to refresh parts.json. The embedded ClassArt forms and paint must stay in sync with those measurements. Orbit.json is a snapshot of the existing patrol at 12 samples per second, interpolated at 24 fps for review.

## Verification and rollback

All six sources were read back from Studio Edit. Detached tests checked duplicate attachment, movement, ball winding, return, detach, collision flags and weapon welds. High and low graphics runs exercised the new effect functions with stepped time and a test floor. An isolated client WorldModel test used the R6 template, real BulkMoveTo, Mai's revolver shot, Kamo's bow and hit handlers and Garuda. The client harness suppressed networking, audio and camera changes. A fresh multiplayer match and visual review under map lighting are still outstanding.

To revert this pass, compare the current scripts with src first. Restore only GarudaFollower, MaiGun, KamoFX and KamoBow from backup if no later changes depend on them. Remove ClassArt and ClassInk only after no consumers remain. MoveVFX was recorded for reference and left untouched.
