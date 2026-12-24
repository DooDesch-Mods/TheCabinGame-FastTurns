# CabinFastTurns

> 🛟 **Need help or found a bug?** Get support at [support.doodesch.de/fastturns](https://support.doodesch.de/fastturns).

[![Discord](https://mods.doodesch.de/img/badge.png)](https://mods.doodesch.de)

Speeds up selected table, card and board-piece transitions at 2x by default, including the Halloween visitor rewind animation. Intro, dialogue and minigame timers keep their original pace.

## Installation

Requires UE4SS `v3.0.1-1164-g5e627997`, installed separately. Target game version: Steam build `27421279` (Unreal 5.5).

1. Close the game and install UE4SS.
2. Copy the archive's `Mods/CabinFastTurns` folder into `the_cabin_game/Binaries/Win64/ue4ss/Mods`.
3. Copy the three files from the archive's `the_cabin_game/Content/Paks/~mods` folder (`CabinFastTurns_P.pak`, `CabinFastTurns_P.utoc`, `CabinFastTurns_P.ucas`) into `the_cabin_game/Content/Paks/~mods` in your game folder. Create the `~mods` folder if it does not exist. These files do not go into `ue4ss/Mods`; without them the mod does not work.

Every participating multiplayer client needs both the Lua mod and the overlay container files.

## Settings

The mod is enabled by default with a turn speed of 2x. Install the optional CabinModSettings mod to change turn speed from 1x to 5x or disable the mod through the Settings card. Without CabinModSettings, CabinFastTurns uses its defaults and its own validated settings file.

The host controls these settings. Changes take effect next round. When using Rejoin, update the host to Rejoin 0.1.3 or later so its background session loads FastTurns and the host settings.

## Removal

Close the game. Back up `Mods/CabinFastTurns/Scripts/settings.dat` if you want to keep your preferences, then remove the `Mods/CabinFastTurns` folder and the three `CabinFastTurns_P` container files.

## Community

[![DooDesch Mods on Discord](https://mods.doodesch.de/img/card.png)](https://mods.doodesch.de)

Join the DooDesch Mods Discord: update pings, polls on what comes next, and playtests of new mods.

A big thank you to everyone who has endorsed Fast Turns. I work on these in my spare time, and it really makes my day.
