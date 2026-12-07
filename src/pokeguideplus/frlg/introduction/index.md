---
description: How FireRed and LeafGreen pick their RNG seed at the title screen, why every attempt starts from a hard boot, and the order to follow the FireRed/LeafGreen guides in.
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-06
---

FireRed and LeafGreen take more care than Emerald: the RNG doesn't start from a fixed seed, so every attempt needs
**two** timed presses. Once you have done one, the others work the same way.

## Where the seed comes from {#seed}

The game reads a very fast hardware timer when you leave the title screen, and uses it as the RNG's **initial seed**
(4 hex digits, such as `E476`). That timer only runs the same way every time from a **hard boot**: switching the
console on, not a soft reset. So each attempt is:

1. Switch the game on, let the whole intro play **without touching anything**, and press A at the title screen at a
   precise time. That press picks the seed.
2. Load your save and press A at a precise time again. That press picks the advance from that seed.

Players with bots have recorded which seed each title-screen time gives. PokeFinderPlus ships those tables (from
Lincoln-LM's Ten Lines and the players who farmed them) and tells you, for any target, the **seed time** and the
**advances** to wait.

## What changes the seed {#settings}

The same title-screen time gives a different seed when any of these change, so PokeFinderPlus asks for them:

| Option in PokeFinderPlus | What it is |
|---|---|
| *Game* | Your game and language group (the English, Japanese and European versions boot differently) |
| *Console* | Game Boy Advance, Game Boy Player or Nintendo DS (each boots at its own speed) |
| *Sound* | The game's **SOUND** option: Mono or Stereo |
| *Button Mode* | The game's **BUTTON MODE** option: Help, LR or L=A |
| *Seed Button* | The button you press and hold at the title screen: A, Start, or L (L only with Button Mode L=A) |
| *Extra Button* | A button held earlier during the boot. **None** to start with; the others are in the [perfect IV guide](/pokeguideplus/frlg/perfect-iv-static/#extra-buttons) |

*Any* searches every value. When a target needs settings you don't have, change **SOUND** and **BUTTON MODE** in the
game's options and **save**: the game reads them from the save while booting.

## One attempt, step by step {#attempt}

PokeTimerPlus: **GB / GBA**, RNG **FRLG Static** or **FRLG Wild** (each guide says which), **Played on** your
console, *Seed time* and *Target advance* from PokeFinderPlus.

1. Switch the game on and press **Start** on PokeTimerPlus at the same moment:
    - **GBA**: flick the power switch.
    - **DS or DS Lite**: press A on the GBA game in the DS menu.
    - **Game Boy Player**: confirm the hard reset (*Change Game Pak*).
2. Let the whole intro play. Don't press anything.
3. On the title screen, **press and hold** your *Seed Button* (A by default) on the last beep of the first countdown.
   Let go once the file screen appears.
4. Load your save and mash B through the "Previously on your quest" recap.
5. Get into position for your encounter (the guide says where), and press on the last beep of the second countdown.

## Calibrating both presses {#calibrate}

A miss can be off on the seed, on the advance, or both. PokeFinderPlus's Generator finds both at once: its **Seed ±**
box also generates from the seeds before and after yours in the farmed list (20 each side by default), with an
*Initial Seed* and *Seed Time* column for each result.

Type the seed time you hit in the first *Hit* field of PokeTimerPlus and the advance in the second, then **Update**.
Each part has its own calibration, and a *Hit* left empty leaves its part unchanged.

You're calibrated when you land within about **50 ms** of the seed and **3 advances** of the target. From there it is
practice: two presses in a row have to be right.

## The order {#order}

1. [Starter and SID](/pokeguideplus/frlg/starter-sid/): a shiny starter, and with it your Secret ID. Everything else
   needs the SID.
2. [Static encounters](/pokeguideplus/frlg/static/): legendaries, gifts, the Game Corner.
3. [Wild encounters](/pokeguideplus/frlg/wild/): grass, caves and water with Sweet Scent.
4. [Fishing](/pokeguideplus/frlg/fishing/), the [Safari Zone](/pokeguideplus/frlg/safari-zone/) and the
   [roaming beasts](/pokeguideplus/frlg/roamers/).
5. [Perfect IV static](/pokeguideplus/frlg/perfect-iv-static/): a chosen nature, IVs and Hidden Power, using every seed
   option.

New to RNG? Read [Getting started](/pokeguideplus/getting-started/) and
[Timers and calibration](/pokeguideplus/timers-and-calibration/) first.
