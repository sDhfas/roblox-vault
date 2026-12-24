---
tags: [prompt]
date: 2026-12-24
---
The user's own text for the big overhaul (01:09, before going to bed: "follow the prompt i will be asleep so DO NOT ask me anything and i want a full progress report when i am done and use every obsidian note we have"). Progress: [[Master Overhaul - Progress]]

# JJK ROBLOX GAME — MASSIVE MASTER OVERHAUL
## Full Game Revamp | Multi-Phase Development Plan

I am planning a HUGE overhaul of my Jujutsu Kaisen Roblox game. This is not a small update or a quick collection of changes. I want you to treat this as a major development milestone where we improve the game's overall quality, polish, balance, UI, animations, progression, and player experience.

I want you to work through this project in clearly defined phases.

**Your job is to inspect the existing game, understand how everything currently works, plan the changes, and then implement them directly into the existing project.**

I want the final result to feel like a significantly more polished and professionally developed game.

Do not rush through the tasks just to say they are complete. Quality, functionality, and proper integration are more important than speed.

# IMPORTANT DEVELOPMENT RULES

Before beginning:

1. Thoroughly inspect the existing Roblox project.
2. Examine the current scripts, modules, UI, maps, animations, player data systems, currencies, crates, boss systems, and progression systems.
3. Identify how all of the systems interact with one another.
4. Look for existing bugs, duplicated functionality, outdated systems, and poor implementations.
5. Create a development plan that accounts for dependencies between features.
6. Preserve working systems unless changing them is necessary for the overhaul.

### Rules you must follow throughout the entire project:

- Work directly inside the existing game.
- Do not create disconnected example systems or temporary mockups.
- Do not unnecessarily replace systems that already work.
- Keep code modular, organized, and maintainable.
- Server-authoritative systems must remain server-authoritative.
- Do not introduce exploitable client-side reward or damage handling.
- Do not leave placeholder functionality.
- Do not sacrifice visual quality for speed.
- Test your changes before moving to the next phase.
- Keep track of every completed task and every remaining issue.
- If you discover an existing bug that affects a feature, fix its underlying cause rather than hiding it.

If a task depends on another system, complete the necessary dependency first.

---

# PHASE 1 — CORE COMBAT AND GAMEPLAY OVERHAUL

This phase is extremely important because combat is the foundation of the game.

## 1. Add a Dashing Mechanic

Create a proper dashing mechanic for players.

I want dashing to feel fluid, responsive, and satisfying.

Requirements:

- Smooth dash movement.
- Proper dash animations.
- Responsive activation.
- Appropriate movement speed and duration.
- Smooth transitions into and out of the dash.
- Proper cooldown handling.
- Prevent unintended repeated activation.
- Ensure the dash works properly in different directions.
- Make sure the mechanic works with the existing combat and movement systems.

The dash should feel like something that belongs in a polished JJK fighting game.

Do not make it feel like a basic speed boost.

Consider adding subtle visual and audio feedback if appropriate, but do not overdo the effects.

Test the mechanic with existing attacks, boss abilities, and other movement systems to make sure there are no conflicts.

## 2. Huge Boss Health and Damage Balancing Update

I want a complete balancing overhaul for boss fights.

**Every boss must have exactly 20,000 health.**

This should apply consistently to every boss in the game.

However, simply setting every boss to 20,000 HP is not enough. You must rebalance survivor damage to account for the fact that up to 20 players can attack a boss simultaneously.

### Player-count damage scaling

I want damage to scale based on how many survivors are participating in the boss fight.

One possible approach is:

- Fewer survivors = each survivor deals more damage.
- More survivors = each survivor deals less damage.
- A full 20-player lobby should not completely melt a boss.
- A solo player should still be capable of defeating a boss within a reasonable amount of time.

For example, a player in a 2-player fight should generally deal more damage than a player in a 20-player fight.

Do not just apply an arbitrary percentage reduction.

Study the existing damage system and create a sensible scaling formula.

Consider:

- Number of eligible survivors actively participating.
- Damage from different abilities.
- M1 damage.
- Special attacks.
- Damage-over-time effects.
- Critical hits and multipliers.
- Damage from multiple sources hitting simultaneously.

### Important balancing requirements

- Every boss has 20,000 maximum health.
- Damage scaling should be consistent and predictable.
- Different abilities should retain their intended relative power.
- Do not accidentally double-apply damage scaling.
- Prevent players from exploiting player-count scaling.
- Ensure players who leave or join do not cause inconsistent damage calculations.
- Make sure damage numbers accurately reflect the damage actually dealt.
- Preserve the unique identity of each boss.

After implementation, simulate different lobby sizes, including 1, 5, 10, and 20 players.

Produce a balancing report explaining the formula, the resulting damage values, and the expected boss fight duration at different player counts.

The goal is to make boss fights challenging, fair, and enjoyable regardless of lobby size.

---

# PHASE 2 — BOSS AND MAP SELECTION UI OVERHAUL

I want the selection interfaces to receive a major visual upgrade.

## 3. Update the Boss Selection Spinning Bar

Revamp the existing boss selection spinning bar.

I want it to look significantly better while maintaining its original functionality.

Focus on:

- Improved visual design.
- Better animations.
- Smooth spinning and stopping.
- More satisfying selection feedback.
- Clear boss names and icons.
- Better spacing and readability.
- Improved transitions.
- A polished result display.

Make it feel exciting to select a boss.

Study the existing UI style and make sure the new design matches the rest of the game.

Do not break existing boss unlocks, selection logic, or boss spawning.

## 4. Create a Map Selection Spinning Bar

Create a new map selection spinning bar that works alongside the boss selection system.

Players should be able to select a map through a spinning selection interface.

Requirements:

- Display the available maps.
- Give each map a recognizable name and visual representation.
- Use a satisfying spinning animation.
- Have a smooth deceleration and selection result.
- Make the selected map clear.
- Integrate it with the existing map loading and boss spawning systems.

The map selection should feel like a natural extension of the boss selection system.

Make sure the selected map actually determines which arena loads.

Do not make a visual-only selection bar that does not affect the real game.

If boss and map selection happen in a particular order, inspect the existing flow and preserve or improve it logically.

---

# PHASE 3 — UI OVERHAUL

## 5. Update the Boss Health Bar UI

Completely improve the boss health bar.

I want it to look polished, intimidating, and appropriate for a JJK boss-survival game.

Consider:

- A more impressive health bar design.
- Better typography.
- Clear boss name display.
- Smooth health reduction animations.
- Damage feedback.
- Appropriate colors and visual effects.
- Better positioning and screen scaling.
- A clear display of remaining health.
- Proper transitions when a boss spawns or dies.

Make sure it works with every boss.

The health bar should accurately display the boss's actual server-authoritative health.

Do not allow the health bar to become cluttered or distracting during combat.

## 6. Daily Spins UI and Wheel Overhaul

Completely revamp the Daily Spins interface and the spinning wheel itself.

I want daily spins to feel rewarding and exciting.

Improve:

- Overall wheel design.
- Reward icons.
- Reward labels.
- Rarity presentation.
- Wheel spinning animation.
- Deceleration and stopping.
- Reward reveal.
- Claim feedback.
- Cooldown display.
- Available spin indicators.

The wheel should feel satisfying to use.

Make sure the rewards and probabilities are connected to the actual reward system.

Do not create fake rewards or misleading reward displays.

### Daily spin functionality

- Proper daily cooldown.
- Server-side reward validation.
- Persistent spin availability.
- Prevent repeated claiming.
- Correct reward granting.
- Proper handling of players leaving or reconnecting.

Make sure the UI clearly communicates when the player can spin again.

---

# PHASE 4 — AURA SYSTEM FIXES AND POLISH

## 7. Fix Aura Bugs and Tone Down Aura Effects

I want a thorough inspection of the existing aura system.

Find and fix existing bugs, including:

- Auras failing to equip.
- Auras not saving correctly.
- Auras displaying incorrectly.
- Auras failing to activate.
- Duplicate visual effects.
- Effects remaining after unequipping.
- Auras conflicting with character animations.
- Incorrect aura ownership or inventory states.
- Any other unexpected behavior.

Do not simply patch individual symptoms. Find the underlying causes.

### Aura visual adjustments

I also want the current aura effects toned down.

Some effects may be too visually overwhelming.

Improve them so they feel:

- Cleaner.
- More polished.
- Less cluttered.
- More visually consistent.
- Better integrated with the character.

Preserve the identity of each aura.

Do not make every aura look the same.

The goal is to improve visual quality, not remove what makes the auras unique.

Make sure aura effects do not obscure combat, boss attacks, or other players.

Test aura behavior with multiple players in the same server.

---

# PHASE 5 — CRATE AND ROLLING SYSTEM OVERHAUL

## 8. Update Lobby Crates to Match the Real Crates

I want the crates in the lobby to accurately represent the actual crates players interact with in the rolling system.

Inspect the existing crate models and UI.

Make sure:

- The lobby crates visually match the real crate designs.
- Colors and materials are consistent.
- Models are properly aligned.
- Their proportions look correct.
- There are no missing or placeholder models.
- The crates look polished from multiple angles.

Do not create separate-looking versions of the same crate.

I want the lobby displays and actual crate system to feel connected.

## 9. Update the Crate Spinning Animation

Revamp the crate opening and spinning animation.

I want the animation to feel much more satisfying and polished.

Focus on:

- Better spinning motion.
- Smoother transitions.
- Better timing.
- Improved visual feedback.
- A more satisfying stopping sequence.
- Better presentation of the selected reward.

**IMPORTANT: Leave the part where the aura you receive is revealed unchanged.**

I only want the crate spinning/opening animation improved.

Do not redesign, remove, or replace the existing aura reward reveal section.

Preserve its functionality and presentation.

## 10. Simplify the Rolling Interface to Three Slots

I want the rolling interface organized into exactly THREE main rolling options:

1. Free.
2. Gold.
3. Robux.

There should not be additional rolling slots cluttering the interface.

Each slot should clearly communicate:

- What currency or resource it uses.
- Whether it is currently available.
- What crate or reward pool it uses.
- Its cost.
- Any relevant cooldown or restrictions.

Make the three options visually distinct but consistent with the game's overall UI.

Inspect the existing rolling system and integrate these three options into the real functionality.

Do not accidentally remove existing rewards or progression without understanding how they are used.

## 11. Add a Skip Animation Gamepass

Create a new gamepass that allows players to skip crate rolling animations.

Requirements:

- Proper Roblox gamepass ownership verification.
- A clean integration into the existing rolling system.
- Players who own the pass can skip the spinning animation.
- Players who do not own it must follow the normal animation.
- The aura reward reveal section must remain unchanged.
- The skip option must not allow players to manipulate or alter the reward.

The reward must still be determined by the server.

## 12. Rename Endless Roll to Auto Roll

Change the existing feature named "Endless Roll" to **"Auto Roll"**.

Update all relevant references:

- UI labels.
- Buttons.
- Descriptions.
- Tooltips.
- Related menus.
- Any other player-facing references.

Make sure the underlying functionality remains intact.

Do not break existing auto-rolling behavior.

---

# PHASE 6 — NEW PROGRESSION AND DAILY CONTENT

## 13. Add Daily Emotes

Create a daily emote system.

I want players to have access to daily emotes that give them something extra to look forward to.

First inspect the existing emote and animation systems.

Then implement a daily emote feature that integrates with them.

Consider:

- A daily featured emote.
- A daily claim or unlock system.
- A polished emote UI.
- Emote previews.
- Clear availability indicators.
- Proper ownership and unlock tracking.
- Persistent player data.

Use existing emotes where appropriate, and add new ones only if the existing animation resources support them.

Make the system easy to expand with additional emotes later.

Do not create a disconnected emote inventory.

---

# PHASE 7 — NEW AFK WORLD

## 14. Create an AFK World

I want a separate AFK world where players can spend time and passively earn gold.

This should be a dedicated environment that feels like an intentional part of the game.

### AFK world environment

Create a visually appealing, polished environment.

It should feel like a relaxing place where players can hang out while earning rewards.

Consider:

- A unique environment.
- Comfortable areas to stand or sit.
- Interesting decorations.
- Good lighting.
- A clean layout.
- Clear visual indicators for AFK rewards.
- A polished entrance and exit system.

Do not make it a completely empty room.

### AFK rewards

Players should passively earn gold while in the AFK world.

I also want a VERY LOW chance of obtaining crates.

Requirements:

- Gold is awarded at a balanced interval.
- Crates are extremely rare bonus drops.
- Reward chances are clearly configured.
- Rewards are granted by the server.
- Player data saves properly.
- Leaving and rejoining cannot be exploited to duplicate rewards.
- Players cannot use teleporting, resetting, or rejoining to bypass reward timers.

### AFK system safeguards

Inspect how the game currently handles player activity.

Do not let players exploit the AFK world by rapidly entering and leaving it.

Implement sensible reward intervals and server-side checks.

Consider whether rewards should require the player to remain in the AFK world for a minimum period.

Make sure AFK rewards do not destroy the value of normal gameplay progression.

The gold should be useful, but not so generous that playing boss fights becomes pointless.

---

# PHASE 8 — MAP-WIDE ENVIRONMENTAL QUALITY CHECK

## 15. Inspect and Clean Up Every Existing Map

I want you to conduct a complete quality inspection of ALL maps in the game.

Do not only inspect the map currently being used.

Go through every existing map and look for:

### Collision issues

- Weird or invisible collisions.
- Objects with incorrect collision settings.
- Players getting stuck in geometry.
- Objects blocking movement unexpectedly.
- Broken or inaccurate hitboxes.
- Collision problems around stairs, rocks, walls, and terrain.
- Bosses getting stuck on environmental objects.

Fix these problems properly.

### Floating and missing objects

Look for:

- Floating rocks.
- Floating decorations.
- Floating items.
- Misaligned props.
- Objects clipping through the ground.
- Missing models.
- Broken environmental details.
- Incomplete sections.
- Unintended gaps.

Clean these up.

### Map escape prevention

Make sure players cannot escape the intended playable area.

Inspect:

- Map boundaries.
- Invisible barriers.
- Terrain gaps.
- Exploitable climbing routes.
- Missing collision walls.
- Out-of-bounds areas.
- Areas where players can fall permanently or get stuck.

Players should not be able to escape the map accidentally or exploit unintended routes to avoid boss attacks.

However, do not ruin the map's visual design with obvious invisible-wall behavior.

Use natural-looking boundaries where possible.

### Important

Do not just add giant invisible walls everywhere.

Find the actual escape routes and fix the geometry or boundaries intelligently.

After cleanup, test each map by moving around it and checking its boundaries.

---

# PHASE 9 — SHRUBBERY AND ENVIRONMENTAL DETAIL OVERHAUL

## 16. Update the Shrubbery

I want the shrubbery throughout the game to receive a visual upgrade.

Inspect all maps and identify areas where vegetation looks outdated, repetitive, low-quality, or poorly placed.

Improve:

- Bushes.
- Shrubs.
- Small plants.
- Ground vegetation.
- Decorative greenery.
- Other similar environmental assets.

Make the vegetation feel more natural and visually consistent.

Avoid using the same bush repeatedly in an obvious pattern.

Vary:

- Size.
- Shape.
- Rotation.
- Placement.
- Density.
- Color variation.

Make sure vegetation fits the environment of each map.

Do not put excessive greenery in locations where it does not belong.

### Performance

Vegetation should look good without destroying performance.

Use efficient models, appropriate detail levels, and sensible rendering distances where necessary.

Make sure decorative vegetation does not create unwanted collisions or block combat.

---

# PHASE 10 — COMPLETE ANIMATION AUDIT

## 17. Huge Animation Checkup

This is one of the biggest parts of the overhaul.

I want you to inspect EVERY animation in the game.

Do not only inspect the newest animations or the most obvious character animations.

I want a comprehensive animation audit covering everything you can find.

This includes:

- Player idle animations.
- Player walking.
- Running.
- Dashing.
- Jumping and falling.
- M1 attacks.
- Heavy attacks.
- Special abilities.
- Awakening animations.
- Boss idle animations.
- Boss movement.
- Boss attacks.
- Boss transitions.
- Death animations.
- Emotes.
- Crate animations.
- Other UI-related or character-related animations.

### What I want you to look for

Inspect animations for:

- Stiff or robotic movement.
- Poor transitions.
- Incorrect timing.
- Awkward keyframes.
- Sliding feet.
- Unnatural body movement.
- Poor weight distribution.
- Missing anticipation.
- Weak follow-through.
- Inconsistent character positioning.
- Animation conflicts.
- Incorrect animation priorities.
- Broken animation playback.
- Animations that do not match the character's personality.

### Quality standard

I want animations to feel fluid, intentional, and high quality.

For combat animations, pay particular attention to:

- Weight.
- Momentum.
- Impact.
- Anticipation.
- Follow-through.
- Recovery.
- Natural body mechanics.

Bosses should feel distinct and have movement that reflects their personalities.

Do not make every character move the same way.

### Animation fixes

For every animation that needs improvement:

1. Identify the problem.
2. Explain why it looks wrong.
3. Determine whether the issue is in the animation itself or its playback implementation.
4. Fix it where possible.
5. Test the result in-game.
6. Record the change in the animation audit.

Do not replace good animations just for the sake of changing something.

Preserve animations that already meet the quality standard.

If an animation requires additional reference material or cannot be properly fixed with the available assets, document that instead of pretending it is complete.

---

# PHASE 11 — FINAL INTEGRATION AND TESTING

Once all phases are implemented, perform a full integration check.

I want you to test the game as a complete experience.

### Combat testing

- Dashing works properly.
- Boss damage scaling works.
- Every boss has 20,000 health.
- Boss health bars display correctly.
- Boss selection works.
- Map selection works.
- Bosses function correctly on all maps.

### Progression testing

- Daily spins work.
- Daily emotes work.
- AFK gold rewards work.
- Rare crate drops work.
- Aura ownership and equipping work.
- Crate rolling works.
- Skip Animation gamepass works.
- Auto Roll works.

### UI testing

- All new UI matches the existing game.
- No UI overlaps or clipping.
- All buttons work.
- Animations play correctly.
- UI scales properly on PC and mobile.
- Selection interfaces work correctly.
- Reward displays are accurate.

### Map testing

- All maps are accessible.
- No major floating objects remain.
- No missing models remain.
- No unintended collision issues remain.
- Players cannot easily escape the maps.
- Bosses can navigate the arenas.
- Maps perform well.

### Data and security testing

- Rewards persist.
- Purchases are validated.
- Gamepass ownership is verified.
- Daily cooldowns are secure.
- AFK rewards cannot be duplicated.
- Aura data saves correctly.
- No major client-side reward exploits are introduced.

Do not consider a feature complete just because the UI appears to work.

Test the underlying systems.

---

# PHASE 12 — FINAL REPORT

When the work is complete, I want a comprehensive development report written as a morning-style update.

**I want this report to be ready for me to read in the morning.**

Organize it into the following sections:

### 1. Completed Features
List everything that was successfully implemented.

### 2. Visual Improvements
Explain the UI, map, animation, crate, and environmental improvements.

### 3. Gameplay and Balance Changes
Explain the dash mechanic, 20,000 boss health standard, damage scaling formula, and other gameplay changes.

### 4. Bugs Fixed
List the important bugs discovered and fixed.

### 5. Animation Audit
Provide a breakdown of animations inspected, animations improved, animations already considered good, and animations that still need work.

### 6. Testing Results
Explain what was tested and whether it passed.

### 7. Remaining Issues
Be completely honest about anything unfinished, broken, or requiring more work.

### 8. Files Changed
List the important scripts, modules, models, UI objects, and other assets modified.

### 9. Recommendations
Tell me what you believe should be improved next.

Do not claim that something was tested if it was not.

Do not claim that something is finished if it is only partially implemented.

If the environment does not support scheduled or delayed reporting, complete the work and leave the report as the final deliverable rather than pretending that a report will automatically arrive later.

---

# DEVELOPMENT SCHEDULE AND PHASE MANAGEMENT

I want you to work through this overhaul systematically.

Use the following development order:

| Phase | Main Focus | Priority |
|---|---|---|
| 1 | Combat, dashing, boss health and damage balance | Critical |
| 2 | Boss and map selection | High |
| 3 | Boss health bar and daily spin UI | High |
| 4 | Aura fixes and visual adjustments | High |
| 5 | Crates, rolling, and gamepasses | High |
| 6 | Daily emotes | Medium |
| 7 | AFK world and rewards | Medium |
| 8 | Map collision and cleanup | High |
| 9 | Shrubbery and environment | Medium |
| 10 | Full animation audit | Critical |
| 11 | Integration and testing | Critical |
| 12 | Final report | Required |

This is the suggested order, but you may adjust dependencies when necessary.

**Do not try to implement everything simultaneously.**

Complete each phase, test it, document it, and then proceed.

Keep a persistent progress checklist in the project so that work can be resumed without losing track of completed tasks.

If you reach a time or context limit, stop at a safe checkpoint, document exactly what has been completed, and leave clear instructions for continuing.

Do not remove or overwrite working functionality just to make progress faster.

---

# FINAL EXPECTATION

I want this overhaul to make my JJK game feel like a substantially better game overall.

I want:

- More satisfying combat.
- Better boss fights.
- Fairer damage balancing.
- Better UI.
- Better progression.
- More rewarding daily systems.
- Better crate animations.
- A more polished environment.
- Cleaner maps.
- Better animations across the entire game.
- New reasons for players to keep playing.

**Do not treat this as a checklist where the goal is simply to tick every box. Treat it as a complete quality overhaul.**

I want you to use your judgment, identify problems I may not have mentioned, and improve things when doing so would genuinely benefit the game.

However, do not introduce unnecessary changes outside the scope of the overhaul without documenting and explaining them.

Take the time necessary to do this properly. I would rather have a smaller number of fully polished, thoroughly tested features than a massive update full of bugs.

The final result should feel cohesive, polished, responsive, balanced, and worthy of a high-quality JJK Roblox game.