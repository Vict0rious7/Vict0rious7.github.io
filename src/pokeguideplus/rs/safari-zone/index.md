---
description: Safari Zone RNG manipulation in Pokémon Ruby and Sapphire with map refreshing to stop people from moving the RNG, using PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: A dry battery, your TID and SID, the Pokéblock Case, a Sweet Scent user, Repels, Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

You can't save inside the Safari Zone, so every attempt starts at the reset and includes the walk to your spot. The
walk is fine; the **people** are the problem. Anyone who moves at random takes RNG advances, a different number each
time, and your timing falls apart. **Map refreshing** stops them.

## Map refreshing {#map-refresh}

Open the Start menu, go into a sub-menu (party or bag), and close everything. For about half a second (31 advances)
nobody moves, which is enough for one of these, then you open the menu again:

| Outside | Inside |
|---|---|
| 2 steps running, **or** 1 turn + 1 step running, **or** 1 turn, **or** 1 step walking | 1 turn **or** 1 step walking |

Practise near people who wander (outside the Lilycove Pokémon Center, inside the contest hall): if nobody moves while
you go, you're doing it right. Rocks, boulders, Cut trees and visible items also count as people that turn.

## 1. Pick a target and a path {#plan}

1. **Gen 3 → Wild**, *Seed* 5A0, *Method* Wild 1, the Safari Zone area of your target, *Pokémon*, filters.
   **Generate.** Pick an advance late enough to walk there: a couple of minutes at least.
2. Walk the zones and note where people stand. People unload 2 tiles away but can come back if a free tile lets them,
   so stay 3 tiles away from where they start, or map refresh while near them.
3. Plan the path to your grass and **practise it with the timer running**. If you can't make it in time, pick a later
   advance or a shorter path.

## 2. The attempt {#attempt}

Save outside the Safari Zone entrance. PokeTimerPlus: **RSE Wild**, *Target frame* = your advance.

1. Soft reset and press PokeTimerPlus's **Start** at the same moment (or reset on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on). Load your
   save and go in.
2. Right after entering, open the Start menu and use a **Repel** (so the last step into the grass doesn't start an
   encounter), then walk your path with map refreshes.
3. At the spot, wait in the party menu on **Sweet Scent** and press A on the last beep.

Safari Pokémon can flee. If yours does, start over.

## 3. Which advance did you hit? {#adjust}

As in the [wild guide](/pokeguideplus/rs/wild/#adjust): Wild Generator, *All wild methods*, the species, **IV
Calculator**, **Generate**, then *Frame hit* and **Update**.
