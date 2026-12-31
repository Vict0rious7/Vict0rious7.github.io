---
description: Shiny and perfect-IV legendaries, gifts and fossils in Pokémon Black, White, Black 2 and White 2, by RNG manipulation with Chatot, PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: A [calibrated](/pokeguideplus/bw/calibration/) profile (with your [TID and SID](/pokeguideplus/bw/tid-sid/) for shinies), a save in front of the Pokémon or the person giving it, two Chatot with a recorded Chatter (for IV targets), a Master Ball (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-30
---

Static encounters are **stationary** Pokémon you battle (Cobalion, Kyurem, Zoroark…), **gifts** you receive (fossils,
the Marvelous Bridge Magikarp, Curtis's and Yancy's Pokémon…) and the starters, which have their own guides. Roaming
Tornadus and Thundurus work differently: see [their guide](/pokeguideplus/bw/roamers/). N's Zorua in Black 2 and White 2
is always the same and can't be manipulated.

Stationary and gift Pokémon are generated differently: a seed that gives a shiny Cobalion also gives shiny Terrakion
and Virizion, but not, as a rule, a shiny gift.

## Two ways {#ways}

- **Quick shiny**: a seed whose very first advances give the shiny. You start the game and take the Pokémon at once.
  Random IVs. Best for a first try.
- **Shiny with IVs and nature**: the IVs come from the seed (IV advance 0), and the shiny from an advance you reach
  by hand with **Chatot**.

## Before you start {#prepare}

- Save **in front of** the Pokémon or person, facing it, with a free party slot.
- For stationary Pokémon, don't lead with Arena Trap, Compound Eyes, Cute Charm, Illuminate, No Guard, Quick Feet,
  Stench, Sticky Hold, Suction Cups, Synchronize or White Smoke, unless you searched with that lead. They change how
  the encounter is generated.
- **Count the people who walk or turn at random** near your target (see [RNG noise](/pokeguideplus/bw/noise/)): each
  moves the RNG while the game loads.
- **Chatot** (IV targets): learns Chatter at level 21. In the field menu, use Chatter to record a cry: a steady,
  medium "aaaa" works well. All your Chatot share the recording; it's erased when the last Chatot leaves your party.
  Two Chatot let you flip between their summaries quickly.

## 1. Pick a target {#target}

**Gen 5 → Static**, Searcher, with your profile. IV searches need the **IV Cache** in your profile (see the
[ID guide](/pokeguideplus/bw/tid-sid/#starter-target)). *Initial IV Advances* and *Max IV Advances* 0, *Category*
and *Pokemon*, *Shiny* Star/Square.

*Initial Advances* depends on the walkers near your target, *Max Advances*, the date range and the keypresses on what
you want:

| Walkers nearby | Quick shiny: *Initial Advances* | With Chatot: *Initial Advances* |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 2 | 20 |
| 2 | 4 | 20 |
| 3 | 6 | 20 |
| 4 | 8 | 30 |
| 5 | 12 | 30 |
| 6 | 14 | 30 |

For a quick shiny, **save on the target's date** before your attempts. Loading on a later date than your last save uses
[1 advance](/pokeguideplus/bw/noise/#new-day): add 1 to *Initial Advances* if you keep an older save.

| You want | *Max Advances* | Date range | Keypresses |
|---|---|---|---|
| Quick shiny | 0 | 1 day | 0 |
| Shiny and nature | 10 | 1 day | 0 |
| 5 IVs and nature (not shiny) | 25 | 1 month | 0–2 |
| Shiny, 5 IVs and nature | 500 | 1 year | 0–3 (stationary: add a Synchronize lead of your nature) |
| Shiny, 6 IVs and nature | 1000 | 1 year (gifts: 5 years) | 0–5 |

No result: another date range (no downside), more advances, or more keypresses. Pick a comfortable second and note the
date, time, buttons and the target's **advance**.

**Braviary (White 2)**: the sandstorm moves the RNG fast. Add 244 to *Initial Advances* for a quick shiny, 450 for a
Chatot target, and stop **185** advances before the target instead of 1 (181, 189 or 193 have worked for some players).

## 2. The attempt {#attempt}

PokeTimerPlus: **BW / B2W2**, *Mode* Standard, *Target second* from the result; note the minutes before target.

1. Set the date, then the time minus those minutes; confirm at the same moment you press **Start**.
2. Back to the menu; on the last beep start the game, holding the result's buttons until the star appears.
3. Continue, turn the C-Gear off, and mash A through the season screen (walkers already move during it).

**Quick shiny**: take the Pokémon or start the battle right away. Done.

**With Chatot**: as the season screen fades, press X for the menu (don't hold it: X also closes it), go to the party
and open a Chatot's summary.

1. In the **Generator** tab, generate your seed. Listen to each Chatter and follow the *Chatot* column: low values are
   deep, high values shrill. Focus on the clearly low and clearly high ones. With no walkers, the first Chatter is the
   first advance shown; each walker adds about 2 before you can open the menu.
2. Once the pitches match your seed, flip between your Chatot's summaries (you don't need to let the cry finish) until
   you've heard the pitch of the advance **just before** your target (for target 40, the one on row 39).
3. Close the party with X and press A at once to start the battle or take the gift (hold Up for Zoroark, Right for
   Latios / Latias).

No Chatot? Save the game instead and read the needle, as in the
[starter guide](/pokeguideplus/bw/bw-starter/#advance). It's slower, and walkers can move between saves.

**Several targets in one session:** [send your results to PokeTimerPlus](/pokeguideplus/timers-and-calibration/#ds-clock)
and it aims at the next one each time, with no clock to set again (next versions of both apps).

## 3. Not shiny? {#troubleshooting}

If you followed the pitches correctly and still missed, a walker moved in the instant between closing the menu and the
encounter: just try again. If the pitches never match your seed, you're getting another Timer0: try 5 times in Black
and White, 10 in Black 2 and White 2.

Still nothing: do one [calibration attempt](/pokeguideplus/bw/calibration/#attempt) on your target date and time.
Another second: correct PokeTimerPlus with *Second hit*. Right second, other Timer0: try again, or choose a target that
suits your usual Timer0.
