---
description: "Read X and Y's field TinyMT from your character's idle animation with PokeFinderPlus's Gen 6 Field TinyMT, then plan the presses for a shiny of the species you choose on Route 8."
status: method-proven
facts:
  You need: X or Y on a 3DS or 2DS, PokeFinderPlus and PokeTimerPlus, your seed from the Seed Finder
  Time: About 1 to 2 minutes of standing still per read
toc: true
written_for: the next PokeFinderPlus (after 4.4.2-plus.3), not released yet
checked: 2026-12-18
---

*The Field TinyMT window comes with the next PokeFinderPlus release, after 4.4.2-plus.3.*

In X and Y, which Pokémon a turn in the grass finds comes from a second RNG, the field TinyMT. Your seed (the MT)
decides whether it is shiny. Standing still, your character plays an idle animation every 12 to 15 seconds (on the boy,
he reaches for his pocket). The gaps between them give the field TinyMT. PokeFinderPlus's **Gen 6 → Field TinyMT** reads
it in the **Searcher** tab, then the **Generator** tab plans the presses that put the species you want on a shiny frame.

Reading works on a retail 2DS (three filmed boots in the Ambrette fossil lab). The **Generator** has only been checked in an
emulator so far, and only on Route 8.

## The 3DS clock {#clock}

The game seeds the field TinyMT from the console's own clock when it boots, not from the date and time in System
Settings. Use **today's real date** and the time PokeTimerPlus's 3DS clock showed when you pressed A in the HOME Menu
(your Start). If you ever set the 3DS's time by hand, the game's clock can be several seconds off from what the HOME Menu
shows: that's what **Clock Min** and **Clock Max** cover. Changing the 3DS's date doesn't matter.

## Read: Searcher {#read}

1. **Spot**: where you stand. **Ambrette Lab** is the fossil lab, after Continue. **Route 8** is the tall grass by the ledge,
   after a battle; **Route 8 (After a Read)** after you read a Pokémon's summary from the X menu.
2. **Seed From**: **3DS Clock** right after a boot, with your **Start** and **Clock Min** / **Clock Max** around it (−15000 and
   15000 ms by default). Once you know the boot's TinyMT seed, pick **Seed** and type it.
3. **Draws Min** / **Draws Max**: leave the spot's defaults.
4. **Stretches**: when each idle animation starts, in frames after the first image of the map, separated by spaces or commas.
   A 60 fps phone film gives them to a frame; taps on PokeTimerPlus work with a wider **Tolerance**.
5. **Search**. Keep standing still and add stretches until one row is left. **Next** says when the next one should come:
   if it does, the read is right.

**Settings:** **Tolerance** is how far each stretch may be off (1.6 frames for a film). **Delay Min** / **Delay Max** is how
late you see a stretch after the game draws it; changing **Spot** sets them. In the lab, **Walkers** holds the two walking
people's start once a read has found it (the **Walkers** column). It's the same on every boot of that save, and it makes the
next reads instant.

## Aim: Generator {#aim}

1. In the **Searcher**, double-click a Route 8 row: the **Generator** fills its TinyMT side and **After** (**Battle** or **Read**).
2. **Map Image**: the timer frame of that first map image. **Now**: the timer frame you're at.
3. **MT Seed**: this boot's seed. **Offset**: a turn pressed on timer frame f is found on advance f + Offset. Work it out
   from your last caught Pokémon: its advance minus the frame you pressed for it, minus what the catch cost.
4. **Pokémon**: the species you want. **Max Frames**: how far ahead to look (36000 frames, 10 minutes).
5. **Generate**. You get the presses in timer frames: one **Step**, four **Turn**, **X** to open the menu, **X** to close it,
   then **Aim**, the turn that finds the Pokémon. The **Aim** row shows its advance, the species and the share of simulated
   presses with normal hand errors that still find that species.

Step into the grass tile next to you, then turn up and down on the four **Turn** frames. Stay in the menu between the two
**X**: the field TinyMT waits while it's open.
