---
tags: [asset]
---
# Lanterns and plaza
Back to [[Assets Index]] · [[Changelog]]

## Stone lantern (kasuga-doro)
- Template: `ServerStorage.LanternTemplates.StoneLantern`, made of `Stone` (one union, shadows on, no collide/query), `Glow` (Neon, holds the original PointLight: range 16, brightness 0.9) and `Collider` (invisible 2.2×7.8×2.2, PrimaryPart, pivot at the base).
- Placed: `Lobby.StoneLanterns` (12), at x ±8, z -295 to -435, base y 1.24
- Old parts backed up in `ServerStorage.Backups.StoneLanterns_old`
![[Stone_lantern.jpg]]

## Plaza paving
- `Lobby.PlazaPaving`
  - `Flagstones` (389): Slate, 5 warm greys, rows of about 5.1 studs, 0.24 gaps, top y 1.27
  - `Border`: dark granite inside the curbs, plus walkway edging
  - `SealRing`: 36 stones at r 19.2–22.4, plus a red inlay
- Visual only (no collide/query/shadow). The tiles skip the walkway, the seal, the shop zone, the roll station and the torii base.
![[Plaza_aerial.jpg]]

## Hanging lanterns
- `Lobby.HangingLanterns`
  - `Poles` (10): red wood, gold cap; only the pole itself collides
  - `Ropes`: Beams with sag (CurveSize ±sag/0.75)
  - `Lanterns` (58): Neon sphere-mesh paper, band, caps, tassel; PointLight on every 4th
- Sway: [[Wind]] "lantern" kind
![[Avenue_lanterns.jpg]]
![[Plaza_seal.jpg]]

## v2 layout: whole slab (session 17, v63)
- 18 poles (x ±38 on 6 rows, x ±12 on 3 rows), 107 lanterns, 21 lights. Strings run down the outer columns and across 3 rows, with a star over the seal. Each pole top has a cross; the strings hook at y 18.3.
- The v1 layout (avenue only, 58 lanterns) is in `ServerStorage.Backups.HangingLanterns_v1`.
![[Lanterns_spread.jpg]]

## v3 layout: edges only (session 18, v65), CURRENT
- 16 poles, 41 lanterns, 10 lights. They frame the slab: down both sides at x ±38, across the south edge, and partway along the north edge (the centre stays open for the torii).
- Backups: v1 (avenue) and v2 (whole slab) are in `ServerStorage.Backups`.
![[Lanterns_edges.jpg]]
