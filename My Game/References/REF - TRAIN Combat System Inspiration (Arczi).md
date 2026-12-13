---
tags: [reference, training, video, combat, stamina, block, clash]
date: 2026-12-09
source: user training video "combat_system_inspiration" (48.8 s, 640x360, 30 fps). On-screen title "Arczi Presents: Advanced Combat System", credits "Special thanks to: Saiser for the idea and the help with the anims"
---
# REF - TRAIN Combat System Inspiration (Arczi)
Back to [[TRAIN - Animation Lessons (read before animating)]] · [[References Index]] · [[00 Start Here]]

The user's label: *"combat system inspiration"*. File: `Media/Training/TRAIN combat system inspiration.mp4`.

## What it is
A short showcase of a Roblox R6 combat kit by **Arczi**. Four systems are shown, each with a title card:

![[TRAIN_combat_sections.png]]

| Time | System | What you see |
|---|---|---|
| 0-4 s | Title | "Arczi Presents: Advanced Combat System". |
| 4.5-14 s | **Custom Walk & Sprint Animation System** | A walk with arm swing, then a sprint: leaning forward, arms pumping, long strides. The green **stamina bar** (bottom-left, "100 / 100") drains while sprinting. |
| 15-28 s | **Stamina-Based Stun Combat System (M1s & Heavy Attacks). Actions disabled when stamina is depleted** | Every M1 and heavy attack costs stamina: the bar drops 100, then 60, then 5, going green to orange to red. Each punch turns the **whole body**: hips twist, the lead foot steps, the torso leans. At 0 stamina, clicks do nothing and the character stands in a tired guard until stamina regenerates. |
| 29-37.5 s | **Blocking System with Guard Break Mechanics** | The player holds block (forearms crossed in front of the face) while a dummy attacks. Each blocked hit drains stamina (green to orange). At 0, a **white flash = guard break**: the player's arms drop, they stagger backwards and can't block for about 1 s. |
| 38.5-45.5 s | **Attack Clash Mechanic (Simultaneous M1 Collision System)** | Split screen, two players. Both press M1 on the same frame, so the fists meet and both are locked. A **"SPAM SPACE!"** tug-of-war bar appears (blue vs red) for about 2.5 s. The winner's side fills, and the loser is knocked back. |
| 46-48 s | "Link in the description" | |

![[TRAIN_combat_m1_stamina.png]]
![[TRAIN_combat_block_guardbreak.png]]
![[TRAIN_combat_clash.png]]

## Research
- Other Roblox fighting games use the same rules:
  - **Gakuran** calls it "posture": every blocked hit chips away at a defence bar, so you can't hold block forever. Source: https://allthings.how/gakuran-combat-system-guide-all-mechanics-explained/
  - **Absolver:** when blocking empties your stamina, you get a guard-broken stun (about 45 frames) that gives the attacker guaranteed hits. Source: https://absolver.wiki.fextralife.com/Combat
  - **Dokkodo** (Roblox) has its own clash system. Source: https://allthings.how/?p=49286
- Reusable Roblox kits list the same features: combo chains, block, block breaks, heavy attacks, knockback. Source: https://rayz-c.github.io/protforlio-site/projects/roblox-combat

## How it would work in our game
- **Stamina** (server-owned attribute):
  - M1 about -8, heavy about -20, sprint about -10/s, each blocked hit about -12.
  - Regen about +15/s after 0.8 s without spending. Hide the bar on mobile until it changes.
- **Guard break:** when stamina hits 0 while blocking, play a white flash and a stagger animation, apply about 1.0 s of "BlockBroken" status, and let the attacker's next hits land.
- **Clash:** if two M1 hitboxes overlap within about 0.1 s on the server, lock both players and show a mash bar (Space or tap). After 2.5 s the higher count wins: the loser gets knockback and a short stun.
- **Animations:** sprint, tired idle, block hold, guard-break stagger, clash lock. All in Blender, whole body (Rule 15).

## Takeaways for our game
- **Stamina is the glue:** it limits spam, makes blocking a choice, and creates guard breaks.
- **Guard break must be loud:** white flash, sound, arms flung open.
- **Clash mechanic** = a fun "moment" when two players M1 at once. It fits JJS-style PvP.
- Even in this simple kit, every M1 moves the hips and feet, not just the arms.
