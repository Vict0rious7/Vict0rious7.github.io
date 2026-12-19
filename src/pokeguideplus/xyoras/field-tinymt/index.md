---
description: "Read X and Y's field TinyMT from your character's idle animation with PokeFinderPlus's Gen 6 Field TinyMT, then plan the presses for a shiny of the species you choose on Route 8."
status: method-proven
facts:
  You need: X or Y on a 3DS or 2DS, PokeFinderPlus and PokeTimerPlus, your seed from the Seed Finder
  Time: About 2 minutes of standing still per read
toc: true
written_for: the next PokeFinderPlus (after 4.4.2-plus.3) and PokeTimerPlus (after 0.3.2), not released yet
checked: 2026-12-19
---

*The Field TinyMT window comes with the next PokeFinderPlus release (after 4.4.2-plus.3); stretch taps with the next
PokeTimerPlus (after 0.3.2).*

In X and Y, which Pokémon a turn in the grass finds comes from a second RNG, the field TinyMT. Your seed (the MT)
decides whether it is shiny. Standing still, your character plays an idle animation every 12 to 15 seconds (on the boy,
he reaches for his pocket). The gaps between them give the field TinyMT. PokeFinderPlus's **Gen 6 → Field TinyMT** reads
it in the **Searcher** tab, then the **Generator** tab plans the presses that put the species you want on a shiny frame.

Reading works on a retail 2DS (filmed boots in the Ambrette fossil lab, and five reads on Route 8). The **Generator** has only
been checked in an emulator so far, and only on Route 8.

**Where you stand matters.** Each patch of grass has its own set of things that use the field TinyMT. The first tall grass on
Route 8 coming from Ambrette (**First Grass**) has only your character and one person; the grass by the ledge further up
(**Ledge**) also has a 16-frame timer. Hunt on the **bottom-left tile of the first grass**: the cliff on your left is used to
nudge the TinyMT (bumps).

## The 3DS clock {#clock}

The game seeds the field TinyMT from the console's own clock when it boots, not from the date and time in System
Settings. Use **today's real date** and the time PokeTimerPlus's 3DS clock showed when you pressed A in the HOME Menu
(your Start). If you ever set the 3DS's time by hand, the game's clock can be several seconds off from what the HOME Menu
shows: that's what **Clock Min** and **Clock Max** cover. Changing the 3DS's date doesn't matter.

## Your hands {#hands}

- **Turns: press and hold, never tap.** Held 0.1 s or more, however long, a turn always checks for a battle the same way.
  Holding longer just walks on.
- **Left "until you stop":** hold Left until the cliff stops you.
- **Bumps:** on the bottom-left tile, facing the cliff, press Left the number of times the plan asks, at any rhythm, between its
  two beeps. Each one moves the TinyMT by one, without any chance of a battle.
- **Stretch taps:** in PokeTimerPlus, press **Space** the moment your character starts reaching for his pocket
  ([timers guide](/pokeguideplus/timers-and-calibration/#stretch-taps)).

## Read: Searcher {#read}

1. **Spot**: where you stand and what you did last. **Ambrette Lab**: the fossil lab, after Continue. **Route 8, First Grass
   (After Moves)**: the first grass after you walked around (the usual one when hunting). **Route 8, First Grass** and **(After a
   Read)**: right after a battle, or after reading a Pokémon's summary from the X menu, without moving. **Route 8, Ledge**: the
   same for the grass by the ledge.
2. **Seed From**: **3DS Clock** right after a boot, with your **Start** and **Clock Min** / **Clock Max** around it (−15000 and
   15000 ms by default). Once you know the boot's TinyMT seed, pick **Seed** and type it.
3. **Draws Min** / **Draws Max**: leave the spot's defaults (30 to 6000 on Route 8).
4. **Stretches**: **Get Taps** takes your taps and your **Start** from PokeTimerPlus. In the lab or right after a battle, tap
   once when the map appears, then on each stretch; after moves, tap only the stretches. You can also type frames from a film.
5. **Search**. With taps, count on about 10 stretches; keep tapping and press **Get Taps** and **Search** again until one
   **Draws** value is left. **Next** says when the next stretch should come.

**Settings:** **Tolerance** is how far each stretch may be off (1.6 frames for a film; **Get Taps** sets 7 for taps). **Delay
Min** / **Delay Max** is how late you see a stretch after the game draws it. In the lab, **Walkers** holds the two walking
people's start once a read has found it: it's the same on every boot of that save and makes the next reads instant.

## Aim: Generator {#aim}

1. In the **Searcher**, double-click a Route 8 row: the **Generator** fills its TinyMT side, **Spot** and **After**.
2. **MT Seed**: this boot's seed. **Offset**: a turn pressed on timer frame f is found on advance f + Offset. Work it out from
   your last caught Pokémon: its advance minus the frame you pressed for it, minus what the catch cost.
3. **Pokémon**: the species you want. **Tap Lag**: how late your stretch taps come, in frames (18 to start). **Max Frames**: how
   far ahead to look.
4. **Generate**, then **Send**: the plan's frames become targets of PokeTimerPlus's running timer.

At the first grass after moves, the plan is two rows: **Bump ×k** (press Left k times between its two frames) and **Aim (Up)**
(hold Up on that beep). Its **Rate** is the share of the read's possibilities and normal hand errors that still find your
species. If the plan is far away, keep tapping stretches and plan again: more taps, sooner plans.

**Caught** and **Calibrate**: if an aim finds another species (or no battle), pick what came and press **Calibrate**. It works out
which **Tap Lag** values explain every aim so far and sets the middle one. An aim that finds the planned species tells it
nothing: plans already hold for a tap lag 12 frames either way.

At the ledge, the plan is a **Step**, four **Turn**, **X** twice (stay in the menu between them) and **Aim**, all after a battle or a read.
