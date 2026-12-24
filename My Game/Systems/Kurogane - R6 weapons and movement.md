# Kurogane • R6 weapons and movement

> [!note] 2026-12-24, afternoon
> His strokes, the abilities with a weapon in his hand and the keys are new: [[Sorcerer Killer - Weapons]]. The table of strokes and "a successful special cast clears the equipped weapon" below are the state before. Walk, run, guard, idle and the way he draws are unchanged.

The editable Blender project and Studio sources are in [outputs/Kurogane](file:///C:/Users/doosm/Documents/Codex/2026-12-12/s/outputs/Kurogane). Kurogane.blend contains the R6 pose rig with timeline markers at 60 fps. The silent preview shows the three M1 chains with proxy weapons. Roblox supplies the shoulder creature, final models, effects, hit stop, terrain correction and chain inertia.

## Controls
Use DEV to select Kurogane. The weapon buttons belong to the class. Press the equipped weapon again to stow it. A successful special cast clears the equipped weapon, as in the existing summon flow. Basic attacks return to the original unarmed set until another weapon is drawn.

## Combat
KuroService validates KuroEquip and owns the character's KuroWeapon attribute. Shared.KuroMotion supplies the same input gates and hit events to CombatController and CombatService. The final input alone applies the existing finisher rules.

| Weapon | Hits in order | Damage |
| --- | --- | --- |
| Arc / katana | Pommel, descending cut, rising return, low stop kick, heel drive | 6 + 7 + 7 + 6 + 10 |
| Dagger | Direct thrust, rising thrust, descending stab, lunging thrust | 7 + 7 + 8 + 14 |
| Staff | Whip, low sweep, lift, overhead strike | 7 + 7 + 8 + 14 |

CharacterBody owns the new walk and run cycles, two-ended staff guard, and 25-second idle timer. The flourish only runs on clear level ground. Its root offsets are visual. KuroFX samples each weapon track in the right arm's frame and uses CurseWorm.Mouth to expose pieces during the pull. Both rods beyond the first have independent motion, with three links per joint. The Arc ray uses the curved tip offset.

## Source and verification
forge.py and decoder.txt regenerate the Blender scene and src/KuroMotion.luau. The backup folder has the original Studio scripts. The new KuroMotion and KuroLoadout scripts were added in this pass. Studio Edit copies matched all eight files in src. The local Studio test dummy took 36 damage per full chain with stun on the last hit. An isolated R6 test measured a 0.035–0.036 stud tip gap on level and 13° surfaces, saw all idle cues with zero root displacement, and switched from the flourish to KuroWalk on input. No live publish or multiplayer test.
