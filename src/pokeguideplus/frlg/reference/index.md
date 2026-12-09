---
description: FireRed and LeafGreen RNG reference - the final button press for every static encounter and gift, the Day-Care egg presses and the earliest Sweet Scent users.
toc: true
checked: 2026-12-06
---

## Final press of each static encounter {#final-press}

The press that generates the Pokémon. "Facing it" means there is no text before the encounter: stand in front of it
and press A on the last beep.

| Pokémon | Final press |
|---|---|
| Bulbasaur, Charmander, Squirtle | A on "This POKéMON is really quite energetic!" |
| Magikarp | A on **YES** to "So, you'll buy it, am I right?" |
| Omanyte, Kabuto, Aerodactyl | A on "Your fossil is back to life!…" |
| Eevee | Facing its Poké Ball |
| Abra, Clefairy, Dratini, Porygon, Pinsir, Scyther (Game Corner) | A on **YES** to "So, you want the …?" |
| Hitmonlee, Hitmonchan | A on **YES** to "You want the …?" |
| Lapras | A on "I want you to have this POKéMON for saving us." |
| Togepi (egg) | A on "Please, I'd like you to have this." |
| Snorlax | A on "It attacked in a grumpy rage!" |
| Hypno (Berry Forest) | A on "Waaaaaaah! I want my daddy!" |
| Mewtwo | A on its cry ("Mew!") |
| Electrode (Power Plant), Lugia | Facing it |
| Articuno, Zapdos, Moltres | Facing it: the bird is made when you press A, before its cry |
| Deoxys | Facing the red triangle |
| Ho-Oh | **Up**, facing up, one tile before the spot where it lands |
| Raikou, Entei, Suicune | A on Celio's "Thanks to you, my dream came true…" ([roamers](/pokeguideplus/frlg/roamers/)) |

Compiled by the retailrng.com team.

## Day-Care eggs {#daycare}

The two timed presses of an egg (Four Island Day-Care). From the game's code (pret decompilation), checked 2026-12-09.

| Moment | Press | What it decides |
|---|---|---|
| Held | The **255th step** after you leave the second parent, then every 256 steps (an egg only comes if the Day-Care's roll succeeds on that step) | the PID's lower half: gender and ability |
| Pickup | A on **"Take good care of it."**: after **YES** and "received the EGG", not on YES | the PID's upper half (with Held: shininess and nature) and the IVs |

The Held step counts when you arrive on the next tile: about 16 frames after the press walking, 8 running. Save
**facing a free tile**: a press in another direction only turns you, and a press into a wall counts no step.

How to use them: [Shiny egg breeding](/pokeguideplus/frlg/shiny-egg-breeding/).

## Earliest Sweet Scent users {#sweet-scent}

| Pokémon | Where | Sweet Scent |
|---|---|---|
| Bulbasaur | Starter, both games | Level 25; don't evolve it (Ivysaur learns it at 29) |
| Oddish | Route 5, **FireRed** | Already knows it when caught |
| Bellsprout | Route 5, **LeafGreen** | Level 30; don't evolve it (Weepinbell learns it at 33) |
