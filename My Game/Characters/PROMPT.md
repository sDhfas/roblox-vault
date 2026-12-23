MASTER PROMPT — IMPLEMENT FOUR NEW PLAYABLE CHARACTERS

You are acting as a senior Roblox gameplay engineer, combat designer, Blender animator, VFX artist, and technical director.

Your task is to fully implement four new playable characters into my existing Roblox R6 1vAll boss fighting game.

Characters:

1. Hajime Kashimo — Lightning-based hybrid fighter
2. Ryu Ishigori — Long-range energy artillery
3. Choso — Blood manipulation projectile fighter
4. Mechamaru — Mechanical ranged artillery fighter

These characters must be fully playable, polished, balanced, optimized, and integrated into the existing game.

Do not simply create placeholder abilities or unfinished prototypes.

PHASE 1 — PROJECT INSPECTION

Before modifying anything:

1. Examine the entire existing Roblox project structure.
2. Identify how existing characters, abilities, cooldowns, animations, damage, VFX, and character selection work.
3. Study the existing R6 animation pipeline and Blender workflow.
4. Identify shared modules and reusable systems.
5. Inspect the existing Kamo blood manipulation implementation for reusable components.
6. Examine existing character models and visual styling.
7. Identify how the current class rolling and rarity system works.
8. Check whether other Claude instances are modifying the project.

Important: Other Claude instances may be working on the game simultaneously.

Do not overwrite their work, modify unrelated characters, or make destructive changes to shared files.

Use separate character modules and animation files whenever possible. Coordinate shared changes carefully.

Preserve all existing gameplay functionality.

PHASE 2 — CHARACTER IMPLEMENTATION

Every character must have:

* Four unique abilities.
* Individual cooldowns.
* Proper R6 animations.
* Smooth animation transitions.
* Custom VFX and SFX.
* Accurate hit detection.
* Server-authoritative damage.
* Appropriate knockback and stun effects.
* Working cooldown UI.
* Proper ability cancellation.
* Reliable cleanup after abilities finish.
* No permanently anchored characters.
* No leftover VFX or projectiles.
* No animation conflicts.

All abilities must have clear startup, active, and recovery phases.

Avoid making every ability feel like the same projectile with a different color.

CHARACTER 1 — HAJIME KASHIMO

Combat identity: Lightning / Hybrid

Kashimo should feel aggressive, fast, and electrically charged.

His attacks should be visually impressive without requiring excessively complicated animation sequences.

Ability 1 — Lightning Bolt

Cooldown: 9 seconds

Kashimo raises one arm and releases a concentrated lightning projectile toward the cursor.

* Fast projectile.
* Bright electrical trail.
* Small impact explosion.
* Brief electrical hit reaction.
* Minimal startup delay.

Ability 2 — Electric Shockwave

Cooldown: 13 seconds

Kashimo channels electricity before releasing a wide electrical shockwave in front of himself.

* Wide frontal hitbox.
* Moderate damage.
* Brief knockback.
* Pixelated electrical particles.
* Ground-level lightning effects.

Ability 3 — Charged Staff Throw

Cooldown: 12 seconds

Kashimo throws his electrically charged staff toward the targeted position.

* Staff rotates naturally in flight.
* Electrical trail follows the weapon.
* Impact produces a lightning burst.
* Staff visually returns to Kashimo.
* Prevent duplicate staff models or desynchronization.

Ability 4 — Lightning Burst

Cooldown: 22 seconds

Kashimo charges electricity around his body before releasing several lightning strikes toward nearby enemies.

* Clear charging animation.
* Electrical aura increases in intensity.
* Multiple lightning impacts.
* Distinct warning indicators.
* Strong visual payoff.

Keep the effects optimized and avoid excessive particle spam.

CHARACTER 2 — RYU ISHIGORI

Combat identity: Long-Range Artillery

Ryu should be one of the most straightforward characters mechanically but have exceptionally satisfying energy attacks.

His signature attacks should emphasize his pompadour as the source of his energy blasts.

Ability 1 — Granite Blast

Cooldown: 9 seconds

Ryu leans forward and fires a powerful concentrated energy beam from his pompadour.

* Strong startup pose.
* Bright energy buildup.
* Fast beam release.
* Distinct impact explosion.
* Moderate knockback.

Ability 2 — Charged Beam

Cooldown: 15 seconds

Holding the ability charges a larger beam.

* Maximum charge duration of 2 seconds.
* Charge increases damage and beam width.
* Visual buildup communicates charge level.
* Releasing fires the beam.
* Automatic release at maximum charge.
* Clear movement restrictions while charging.

Ability 3 — Energy Barrage

Cooldown: 16 seconds

Ryu fires several smaller energy projectiles in quick succession.

* Three to five projectiles.
* Slightly varied firing angles.
* Smooth recoil animation.
* Small impact effects.
* Consistent timing.

Ability 4 — Maximum Granite Blast

Cooldown: 26 seconds

Ryu charges an enormous energy blast before firing it forward.

* Dramatic but reasonably short windup.
* Large beam.
* Strong impact.
* Area damage near the beam’s endpoint.
* Clear warning for opposing players.

Prioritize beam quality, energy buildup, recoil, and impact effects.

CHARACTER 3 — CHOSO

Combat identity: Blood Manipulation / Mid-Range

Choso should use precise, fast blood-based attacks with strong projectile feedback.

Reuse appropriate Kamo systems where possible, but do not overwrite or modify Kamo’s existing abilities unnecessarily.

Ability 1 — Piercing Blood

Cooldown: 9 seconds

Choso performs a compact blood compression animation before firing a high-speed blood projectile.

* Thin concentrated projectile.
* Fast travel speed.
* Strong directional accuracy.
* Sharp impact effect.
* Brief recoil animation.

Ability 2 — Supernova

Cooldown: 15 seconds

Choso creates several compressed blood spheres that burst into smaller projectiles.

* Blood spheres appear around the character.
* Brief preparation animation.
* Spheres burst outward.
* Multiple small projectiles.
* Balanced total damage.

Ability 3 — Blood Meteorite

Cooldown: 12 seconds

Choso forms a hardened blood projectile and launches it toward the target.

* Distinct projectile shape.
* Stronger impact than Piercing Blood.
* Moderate knockback.
* Short recovery animation.

Ability 4 — Blood Wave

Cooldown: 22 seconds

Choso releases a broad wave of blood across the ground.

* Wide frontal coverage.
* Moderate range.
* Clear traveling wave.
* Hits multiple enemies.
* Brief slowing effect.

Keep the blood VFX stylized and non-graphic, consistent with the game’s retro aesthetic.

CHARACTER 4 — MECHAMARU

Combat identity: Mechanical Artillery / Ranged

Mechamaru should have powerful mechanical attacks, straightforward animations, and satisfying robotic movement.

Ability 1 — Ultra Cannon

Cooldown: 10 seconds

Mechamaru raises his arm and fires a concentrated energy blast.

* Mechanical arm recoil.
* Energy buildup.
* Fast projectile.
* Bright impact effect.
* Clean recovery animation.

Ability 2 — Missile Barrage

Cooldown: 16 seconds

Mechamaru launches multiple small missiles toward a targeted area.

* Three to five missiles.
* Slightly staggered launches.
* Visible projectile trails.
* Small area explosions.
* Controlled total damage.

Ability 3 — Repulsion Blast

Cooldown: 14 seconds

Mechamaru releases a short-range energy pulse that pushes nearby enemies away.

* Defensive utility ability.
* Circular shockwave.
* Brief mechanical charging animation.
* Strong knockback.
* Moderate damage.

Ability 4 — Maximum Cannon

Cooldown: 27 seconds

Mechamaru charges a large mechanical energy cannon before firing a powerful beam.

* Visible mechanical preparation.
* Large energy buildup.
* Powerful beam.
* Strong impact effect.
* Significant recovery animation.

This should be his most visually impressive attack.

PHASE 3 — R6 ANIMATION QUALITY

All animations must be specifically designed for Roblox R6.

Do not generate robotic, stiff, formulaic, or dance-like animations.

Every animation must demonstrate:

1. Anticipation before attacks.
2. Proper weight shifting.
3. Torso rotation.
4. Coordinated arm movement.
5. Clear attack direction.
6. Follow-through after attacks.
7. Natural recovery into idle.
8. Appropriate easing and spacing.
9. Consistent character balance.
10. Smooth transitions between animation states.

Avoid keyframing every body part identically.

Do not generate animations by simply applying the same mathematical curve to every joint.

Use intentional animation poses and individually controlled joint timing.

Animation workflow:

* Create meaningful key poses.
* Add breakdown poses.
* Refine timing and spacing.
* Preview animations in Blender.
* Export to the Roblox-compatible pipeline.
* Test them on the actual R6 rig.
* Correct clipping, stiffness, and unnatural movement.

Do not consider an animation finished merely because it successfully exports.

PHASE 4 — RETRO PIXELATED VFX

All new effects must match the existing game’s visual direction.

I want stylized retro pixelated VFX rather than generic Roblox particle effects.

Visual priorities:

* Blocky energy fragments.
* Pixel-like particle breakup.
* Stylized impact flashes.
* Distinct elemental colors.
* Strong attack silhouettes.
* Controlled bloom.
* Readable projectile trails.
* Satisfying impact timing.

Each character should have a distinct visual identity.

Kashimo: Electric blue and white lightning.

Ryu: Bright concentrated energy with strong beam silhouettes.

Choso: Dark red stylized blood energy.

Mechamaru: Mechanical energy, glowing cannon effects, and angular explosions.

Effects must be readable during chaotic multiplayer fights.

Avoid excessive screen shake, particle counts, transparency stacking, or lighting effects that destroy performance.

PHASE 5 — COMBAT BALANCING

This is a 1vAll boss fighting game.

These four characters are regular playable classes, not bosses.

They must contribute meaningful damage without individually overpowering the boss.

Balance around the existing boss health, player counts, damage values, movement speeds, and cooldown systems.

The cooldowns above are starting targets, not immutable values.

Determine appropriate damage values after inspecting the existing game.

Ensure:

* Long-range attacks have appropriate limitations.
* Strong attacks have meaningful windups.
* Projectiles cannot hit the same target repeatedly unless intended.
* Area attacks have proper damage rules.
* Players can dodge or respond to major attacks.
* No character can permanently stun-lock the boss.
* Damage remains reasonable with multiple players using the same character.
* Cooldown and damage calculations cannot be exploited by clients.

Avoid complicated passive systems or unnecessary special meters.

I want straightforward, enjoyable characters.

PHASE 6 — GAME INTEGRATION

Integrate the four characters into the existing class system.

Suggested rarity distribution:

* Choso — Uncommon
* Mechamaru — Rare
* Ryu Ishigori — Rare
* Kashimo — Legendary

Inspect the current rarity system before making changes. Preserve existing class probabilities and adjust them intentionally rather than accidentally changing the economy.

Every new character must work with:

* Class rolling.
* Character selection.
* Match spawning.
* Ability hotbar.
* Cooldown display.
* Death and respawning.
* Round transitions.
* Returning to the lobby.
* Multiplayer replication.

Do not create a second combat framework if the existing one can support these characters.

PHASE 7 — OPTIMIZATION AND RELIABILITY

The finished implementation must be suitable for a multiplayer Roblox game.

Prioritize:

* Server-authoritative hit detection and damage.
* Efficient raycasts and spatial queries.
* Projectile pooling where beneficial.
* Proper connection cleanup.
* Animation track cleanup.
* Reusable VFX components.
* Low unnecessary network traffic.
* Safe handling of interrupted abilities.
* Consistent behavior under latency.
* Reliable ability cooldown enforcement.

Avoid expensive loops, excessive task spawning, and permanent instances.

Test edge cases including dying during an ability, leaving the match, being stunned, and rapidly pressing ability keys.

PHASE 8 — AUTONOMOUS WORKFLOW

I want you to work independently as much as possible.

At the beginning:

1. Inspect the project and available tools.
2. Establish a detailed implementation plan.
3. Identify all necessary dependencies.
4. Determine which files you can safely modify.
5. Establish a progress checklist.
6. Configure available automated tests.
7. Save a persistent progress document so work can resume after context compaction.

Proceed without requesting approval for routine implementation decisions.

Do not pause after every character or animation.

If you encounter a minor problem, investigate and resolve it independently.

If an external service, permission, or unavailable asset blocks a task, document the blocker and continue with independent work.

Do not bypass permissions or make destructive changes.

Do not claim to have completed tests or Blender previews unless you actually ran them.

Implementation order:

1. Ryu Ishigori
2. Kashimo
3. Choso
4. Mechamaru

Complete and test each character before proceeding to the next.

PHASE 9 — FINAL QUALITY ASSURANCE

Before declaring completion, verify:

* All 16 abilities are implemented.
* All abilities have working cooldowns.
* Every ability has an appropriate R6 animation.
* Projectiles travel and collide correctly.
* Damage is applied reliably.
* VFX and animations are synchronized.
* No duplicate damage events occur.
* No abilities leave permanent effects behind.
* All characters spawn correctly.
* Class rolling works.
* Multiplayer behavior is consistent.
* Existing characters remain functional.
* Performance remains acceptable.
* No critical errors appear in Roblox Studio output.

Where possible, run automated tests and actual multiplayer playtests.

Report any items that could not be verified.

FINAL DIRECTIVE

Your goal is not merely to add four characters.

Your goal is to add four polished, distinctive, enjoyable ranged-oriented fighters that feel like they belong in the existing game.

Prioritize animation quality, combat responsiveness, VFX consistency, and reliable multiplayer functionality.

Do not unnecessarily rewrite existing systems.

Do not overwrite another Claude instance’s work.

Do not sacrifice animation quality for speed.

Work systematically, test your changes, document progress, and continue independently until all four characters are complete or a genuine external blocker prevents further progress.

Begin by inspecting the project.