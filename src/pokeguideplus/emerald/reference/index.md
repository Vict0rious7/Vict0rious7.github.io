---
description: Pokémon Emerald RNG reference - the final button press for every static encounter, the Day-Care egg presses, the earliest Sweet Scent user, and easy Explosion and Self-Destruct users for Battle Records.
toc: true
checked: 2026-12-06
---

## Final press of each static encounter {#final-press}

The press that generates the Pokémon. "Text" means you wait on that text box and press A on the last beep; "no text"
means you wait in the Start menu, close it with B a little before the end, and press A (or Up) on the last beep.

| Pokémon | Final press |
|---|---|
| Treecko, Torchic, Mudkip | A on **YES** to "Do you choose this Pokémon?" |
| Lileep, Anorith | A on the box announcing which fossil Pokémon it was |
| Castform | A on the scientist's box offering you the Pokémon |
| Wynaut (egg) | A on the box handing you the Egg at Lavaridge |
| Beldum | A on **YES** to "Take the Poké Ball?" |
| Chikorita, Cyndaquil, Totodile | A on **YES** to the question naming the Pokémon |
| Kecleon (Routes 119, 120) | A on "The startled Pokémon attacked!" |
| Sudowoodo (Battle Frontier) | A on "The weird tree attacked!" |
| Voltorb (New Mauville), Electrode (Aqua Hideout) | No text: A facing it |
| Regirock, Regice, Registeel | No text: A facing it |
| Latias, Latios (Southern Island) | No text: A facing it |
| Rayquaza, Deoxys, Mew, Lugia | No text: A facing it |
| Kyogre, Groudon, Ho-Oh | No text: **Up**, one step away from the tile that starts it |
| Roaming Latios / Latias | A on the colour you choose on the TV |

Compiled by ZSpica for retailrng.com.

## Day-Care eggs {#daycare}

The two timed presses of an egg (Route 117 Day-Care). From the game's code (pret decompilation), checked 2026-12-09.

| Moment | Press | What it decides |
|---|---|---|
| Held | The **255th step** after you leave the second parent, then every 256 steps (an egg only comes if the Day-Care's roll succeeds on that step) | the whole PID: shininess, nature, gender and ability |
| Pickup | A on **"Take good care of it."**: after **YES** and "received the EGG", not on YES | the IVs |

The Held step counts when you arrive on the next tile: about 16 frames after the press walking, 8 running. Save
**facing a free tile**: a press in another direction only turns you, and a press into a wall counts no step.

PokeFinderPlus's Emerald egg *Calibration* (checked 2026-12-09 in the code and in an emulator): **19**, **20** while
Latios or Latias is roaming, **1 more** when the save was made on an earlier day (the lottery number is redrawn on
each load). 19 is the 12 frames the game counts before its frame counter starts, plus 6 random numbers on the way to
the step, plus 1. Each redraw adds 3: any menu screen that leaves the map (Pokédex, Pokémon, Bag…) is one.

How to use them: [Shiny egg breeding](/pokeguideplus/emerald/shiny-egg-breeding/).

## Earliest Sweet Scent user {#sweet-scent}

**Oddish** on Route 110, which you can reach after delivering the Devon Goods to Captain Stern. A wild Oddish there
already knows Sweet Scent.

## Explosion and Self-Destruct users {#explosion}

For ending Battle Tower battles quickly when you make a [Battle Record](/pokeguideplus/emerald/safari-zone/#record).

| Pokémon | Learns it at |
|---|---|
| Koffing / Weezing | Level 17 |
| Baltoy / Claydol | Level 19 |
| Geodude / Graveler | Level 21 |
| Voltorb / Electrode | Level 27 |
| Regirock / Regice / Registeel | Move Reminder |
