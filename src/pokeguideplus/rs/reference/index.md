---
description: Pokémon Ruby and Sapphire RNG reference - the final button press for every static encounter, the Day-Care egg presses and the earliest Sweet Scent users.
toc: true
checked: 2026-12-06
---

## Final press of each static encounter {#final-press}

"No text": wait in the Start menu, close it with B a little before the end, press A facing the Pokémon on the last
beep.

| Pokémon | Final press |
|---|---|
| Treecko, Torchic, Mudkip | A on **YES** to "Do you choose this Pokémon?" |
| Lileep, Anorith | A on the box announcing which fossil Pokémon it was |
| Castform | A on the scientist's box offering you the Pokémon |
| Wynaut (egg) | A on the box handing you the Egg at Lavaridge |
| Beldum | A on **YES** to "Take the Poké Ball?" |
| Kecleon | A on "The startled Pokémon attacked!" |
| Kyogre | A on the box saying your Blue Orb began glowing |
| Groudon | A on the box saying your Red Orb began glowing |
| Voltorb, Electrode, Regirock, Regice, Registeel, Latias, Latios (Southern Island), Rayquaza | No text: A facing it |
| Roaming Latios / Latias | A on the colour you choose on the TV |

Compiled by ZSpica for retailrng.com.

## Day-Care eggs {#daycare}

The two timed presses of an egg (Route 117 Day-Care). From the game's code (pret decompilation), checked 2026-12-09.

| Moment | Press | What it decides |
|---|---|---|
| Held | The **255th step** after you leave the second parent, then every 256 steps (an egg only comes if the Day-Care's roll succeeds on that step) | the PID's lower half: gender and ability |
| Pickup | A on **"Take good care of it."**: after **YES** and "received the EGG", not on YES | the PID's upper half (with Held: shininess and nature) and the IVs |

The Held step counts when you arrive on the next tile: about 16 frames after the press walking, 8 running. Save
**facing a free tile**: a press in another direction only turns you, and a press into a wall counts no step.

How to use them: [Shiny egg breeding](/pokeguideplus/rs/shiny-egg-breeding/).

## Earliest Sweet Scent users {#sweet-scent}

- **Surskit**, Route 102: learns Sweet Scent by level-up, but it is a rare encounter there.
- **Oddish**, Route 110, after delivering the Devon Goods to Captain Stern: a wild one already knows Sweet Scent.
