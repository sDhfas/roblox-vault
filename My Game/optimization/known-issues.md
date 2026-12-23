# Known issues and proposals (2026-12-23)

## Needs the user
1. `ServerStorage.Backups` and eight older `Before...` folders hold about 23,000 old objects. They cost place size, server memory and Studio loading time. Deleting them is safe (version history has everything), but it is his decision.
2. Studio cannot save data in tests (Bug 28: Game Settings > Security > "Enable Studio Access to API Services"). Saving, rewards and spins can only be tested for real after that switch or in a live server.
3. Publish: nothing of tonight is live before he publishes.

## Files other people or Claudes work on (not touched, only proposals)
1. `MoveController.findTarget` walks through every object in the world (17,000 to 30,000) for each press of a move that needs a target. Proposal: `Workspace:GetPartBoundsInRadius(root.Position, TARGET_RANGE)` and look only at those characters. Saves a hitch of several milliseconds per press.
2. `MoveController.updateCleaveHover` casts rays every frame while Cleave is ready. Fine on a PC, on phones 20 times a second would do.

## Open, low priority
1. About 130 ms server hitch when the arena is cloned at round start. It is behind the black screen. Loading it in pieces during the intermission would hide it completely.
2. The legs of older clips (Dismantle, Cleave, Sukuna M1, Yuki M1, get up, lunge) still dip into the body by up to 0.9 studs (Bug 88). The fix is ready since 2026-12-23, it waits for the user's yes: Assets/Animation/v8/legs fixed/README.md.
