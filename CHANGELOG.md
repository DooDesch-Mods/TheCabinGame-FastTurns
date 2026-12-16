# Changelog

## 0.1.5 - 2026-12-16

### Fixed

- Fix the game board not spawning at round start on the Christmas update (Steam build `27421279`). The board overlay is rebuilt from the updated game board, so the game's new disconnect handling stays intact.

## 0.1.4 - 2026-12-14

### Documentation

- Clarify that the `.pak`, `.utoc` and `.ucas` files go into `Content/Paks/~mods`, not `ue4ss/Mods`.

## 0.1.3 - 2026-12-09

### Fixed

- Fix room cards (such as Cellar cards) landing in the wrong spot in multiplayer on game build 26649725. The game's new client position check now runs at the same turn speed as the end of the turn, so it no longer moves the next player's card.

## 0.1.2 - 2026-10-25

### Fixed

- Rebuild the board overlay for Halloween game build 26187517, preserving the updated original board functions and properties. Fixes the car-to-cabin loading crash reported by Trixarian.

### Added

- Apply the host's turn speed to the new visitor rewind animation. Intro, dialogue and minigame timers remain unchanged.

## 0.1.1 - 2026-10-23

### Fixed

- Wait for the speed receiver hook before sending the initial host value.
- Recover host speed initialization when a running round predates hook registration.
- Report missing host speed once per board instead of silently retaining native speed.

## 0.1.0

### Added

- Speed up table, card and board-piece transitions at 2x by default.
- Keep intro and minigame timers at their original pace.
