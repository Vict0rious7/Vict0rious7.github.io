---
description: A shiny Raikou, Entei or Suicune in FireRed and LeafGreen, calibrated on a Game Corner prize first, with PokeFinderPlus and PokeTimerPlus. Covers the roamer IV bug and the Roar bug.
status: method-proven
facts:
  You need: Your TID and SID, the Sapphire from the Sevii Islands (not yet given to Celio), Game Corner coins, a free party slot, a Master Ball, many Max Repels
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-06
---

The roaming beast is the one your starter doesn't beat: **Entei** if you chose Bulbasaur, **Raikou** with Squirtle,
**Suicune** with Charmander. It is released when you hand Celio the Sapphire in the One Island Pokémon Center.

Two things make it harder than a [static encounter](/pokeguideplus/frlg/static/):

- **The IV bug.** The roamer keeps its HP IV, but its Attack IV is cut to 0–7 and every other IV is **0**. Its
  stats tell you little about where you landed.
- **Finding it** takes many Max Repels and map changes each time.

The roamer is generated exactly like a gift Pokémon, so a **Game Corner prize** calibrated on the same seed and advance
gives the same personality value. Calibrate on the prize, then use the same timers on the roamer.

## 1. Pick a target and calibrate on a prize {#prize}

1. **Gen 3 → Static**, Searcher: *Category* **Game Corner**, a prize you can afford (Abra is the cheapest),
   *Method* Method 1, *Shiny* Star/Square, a nature if you like. **Search** and note the *Seed Time*, *Advances* and
   *Settings*. The roamer released on that seed and advance gets the same nature and shininess.
2. Do the [static guide](/pokeguideplus/frlg/static/) on that prize until it comes out shiny.
3. Keep PokeTimerPlus exactly as it is: its calibration is now right for the roamer too.

## 2. Release the roamer {#release}

Save next to Celio, with the game's options set as the target needs. PokeTimerPlus: **FRLG Static**, same timers as
the prize.

1. Power on and press **Start** at the same moment; let the intro play.
2. Hold your *Seed Button* at the title screen on the first countdown's last beep.
3. Load your save, talk to Celio and go through the text up to **"Thanks to you, my dream came true…"**.
4. Press A on the last beep.

## 3. Find it {#find}

The roamer moves every time you change maps. Route 2 north of Viridian City works well:

1. Lead with a Pokémon between levels 6 and 49, and use a Max Repel.
2. Run in the grass for 10 to 20 seconds. Nothing: walk into the Viridian Forest gate and back out to move the
   roamer, and run again.

Throw the Master Ball if it's shiny. If not, you can catch it to check where you landed, or just reset: your timers
were calibrated on the prize.

## 4. Which seed and advance did you hit? {#adjust}

In the Generator, with the target's seed and settings: *Category* **Roamers**, your beast, *Seed ±* 5, advances
20 on each side of the target, [**IV Calculator**](/pokeguideplus/iv-calculator/) with level and stats. PokeFinderPlus accounts for the IV bug, but
several results often fit.

- If one candidate is on your target seed and a few advances off, trust it and the prize calibration.
- Update only the seed part when you keep landing early or late on seed: leave the advance *Hit* empty.
- Update the advance only from attempts that hit the target seed. Moving both at once makes a moving target.
- If results drift away, recalibrate on the prize.

## 5. Catching a shiny roamer {#catch}

Let it **flee** the first time you meet it. It stays shiny, it's registered in your Pokédex, and you can save, then
come back prepared.

Raikou and Entei learn **Roar**, and a roamer that uses Roar on you counts as **fainted**: it is gone for good. If it
happens, switch off without saving.

| To stop it fleeing | To stop Roar |
|---|---|
| Arena Trap, Shadow Tag | Soundproof, Suction Cups |
| Mean Look or Block (until you switch) | Ingrain or Imprison (until you switch) |
| Sleep (a few turns) | Encore or Taunt, or Sleep (a few turns) |

You must outspeed it, and its Speed depends only on its nature (Speed IV 0):

| Species | −Speed | Neutral | +Speed |
|---|---|---|---|
| Suicune | 81 | 90 | 99 |
| Entei | 94 | 105 | 115 |
| Raikou | 108 | 120 | 132 |

Helpers you can get without trading: Parasect (Spore, False Swipe as an egg move from Scyther), Jynx (Lovely Kiss,
Mean Look, Taunt), Tangela (Sleep Powder, Ingrain), Butterfree (Compound Eyes, Sleep Powder), Haunter (Mean Look,
Hypnosis, Taunt), Snorlax (Block, Yawn). Its HP damage stays between encounters, as long as it doesn't Roar.
