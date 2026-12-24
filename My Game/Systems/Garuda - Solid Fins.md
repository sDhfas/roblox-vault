# Garuda in-game update

This version supersedes the follower in the earlier ClassRemaster package. Its Blender previews show the earlier design.

The Studio module ReplicatedStorage.Shared.GarudaFollower now uses a cool gray finish shared by skull, prongs, spine, tail and fins. The eyes and mouth retain their detail. Each of the 13 spurs has four solid quadrants with a shared apex. Their thickness and width both go to zero. The original VertB texture and fins are unused. All the geometry is attached to a single 36-sample chain. The total is 117 parts, up from 65.

The orbit follows the existing GarudaPath with a steady clock, reduced banking, softer head tracking, reduced wave amplitude and updates on each visible frame. Follower motion after a long frame advances by at most 50 ms. Attack windows and server logic are unchanged.

A nine-second stationary-root simulation at 60 FPS measured 5.05 to 5.38 studs per second for head travel. The fold and return test checked 5,668 base and tip alignments. A temporary rig in the Studio client confirmed all 52 spur pieces were visible after the fade and the head advanced. These checks do not measure frame rate on a player's device.

The previous in-game source is backup/GarudaFollower-PreSolid.luau. The current file is src/GarudaFollower.luau.

## Palette update v9

The studio module now uses shaded bone plates, steel prongs, dark skull recesses, orange eyes and blue-violet facets on all 13 spurs. This supersedes the single cool gray color described above. The 117-piece layout and steady orbit are unchanged. The v8 rollback file is backup/GarudaFollower-PrePalette.luau.

## Reference gray palette v10

The skull and plates now use the reference image's stone gray shading with compensation for the lobby lights. Prongs are silver and fins have muted blue-violet facets. Motion and geometry are unchanged. The v9 rollback is backup/GarudaFollower-v9.luau. See Garuda-Gray-Studio.jpg for the Edit view.

## Neutral palette v11

One neutral gray (#7C7C7C) now covers the skull, grooves, prongs, plates and tail. The fins retain lavender facets sampled from the Blender preview, and the original eye details remain visible. No lighting compensation or alternating plate colors. The running client confirmed 59 gray parts, 52 fin parts and 6 eye details. The backup is backup/GarudaFollower-v10.luau.

## Blender head and shading v12

The skull now has a raised crown and brow, layered orbital rims, bright pupils, cheek ridges and a dark underjaw. Alternating gray plates and overlapping underside scales follow the 36 original samples. This build has 157 parts. Studio Edit and a local playtest were checked. Blender source, export data and previews are in outputs/ClassRemaster/Skull. Restore both ClassArt and GarudaFollower from the before-sculpt files together if rolling back.