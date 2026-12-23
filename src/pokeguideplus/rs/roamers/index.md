---
description: Shiny roaming Latios or Latias in Pokémon Ruby and Sapphire (dry battery), with the roamer IV bug explained, using PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: A dry battery, your TID and SID, the Elite Four beaten, Max Repels, a lead between level 30 and 39, Poké Balls (Master Ball recommended), a few Rare Candies
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

After the Elite Four, the TV in your house asks which colour you saw: the roaming Latios (Ruby) or Latias (Sapphire)
is generated **at that answer**, as a normal static encounter.

## The IV bug {#iv-bug}

The game stores the roamer correctly, but rebuilds it with a bug each time you meet it: its **Defense, Special Attack,
Special Defense and Speed IVs are always 0**, and its Attack IV is 7 at most. Only the **HP IV, the nature and the
shininess** are worth choosing. (FireRed and LeafGreen have the same bug; Emerald fixed it.) PokeFinderPlus already
shows the bugged IVs for these roamers.

## 1. Pick a target {#target}

**Gen 3 → Static**, Generator, your Ruby/Sapphire profile: *Seed* **5A0**, *Max Advances* 100000, *Method* Method 1,
*Category* **Roamers**, your Lati. Filters: *Shiny* Star/Square, a nature, HP IV if you like (leave the other IVs open).
**Generate.** Your starter's shiny advance works here too.

## 2. The attempt {#attempt}

Save **in front of the TV** in your house. PokeTimerPlus: **RSE Static**, *Target frame* = your advance.

1. Soft reset and press PokeTimerPlus's **Start** at the same moment (or reset on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on). Load the save
   and talk to the TV up to the colour question.
2. Press A on your answer on the last beep.

## 3. Find the roamer {#find}

1. Put the lead between levels 30 and 39 (low enough to meet it, high enough for Repel to keep the rest away) and use
   a Max Repel.
2. Route 118 is a frequent spot: hop on the Acro Bike in its grass. If it doesn't come, step onto Route 123 until the
   route name shows, come back, and repeat.
3. When it appears, catch it (a Master Ball: it flees on its first turn otherwise).

## 4. Which advance did you hit? {#adjust}

With only the HP and Attack IVs and the nature to go on, several advances can match. Use Rare Candies until the HP and
Attack IVs are exact (three are often enough), then: Static Generator, *Initial Advances* = target − 1000,
*Max Advances* 2000, *Shiny* Any, [**IV Calculator**](/pokeguideplus/iv-calculator/), **Generate**. Take the closest match, *Frame hit*, **Update**.

If several matches stay close together, aim at the middle of them next time: you will find out which side you are on.
