---
description: Shiny legendaries, gifts and stationary Pokémon in Diamond, Pearl and Platinum by RNG manipulation, with a Chatot to reach the advance, PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: Your TID and SID in a PokeFinderPlus profile, a Chatot that knows Chatter (with a recorded cry), a Master Ball for calibrating (optional), the Coin Flip Pokétch app (optional), Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

Static encounters are the Pokémon you talk to, step onto or receive: legendaries, gifts, fossils and the overworld
Pokémon. Roaming Pokémon are not covered here. In HeartGold and SoulSilver, follow the
[HGSS guide](/pokeguideplus/hgss/static/).

Gen 4 needs two things: the right **seed** (clock and delay, as in the [ID guide](/pokeguideplus/dppt/tid-starter/))
and the right **advance** from it. You reach the advance by hand with **Chatot**: each time its summary plays Chatter,
the RNG moves one step, and the cry's pitch tells you where you are.

## Before you start {#prepare}

- **Chatot** learns Chatter at level 21. Catch one on Route 222, or trade a Buizel for one in Eterna City. Record a cry
  once: choose Chatter from the party menu and speak into the microphone.
- The **Coin Flip** app reads a seed in a few seconds: a boy in a house at the Grand Lake hotels gives it (needs
  Rock Climb). Optional, but much faster than catching to check.
- **Lead**: Synchronize or Cute Charm help with wild-style encounters, not gifts. Don't lead with Pressure, Static,
  Keen Eye or other abilities that act outside battle.
- Save **in front of your target**, in a spot with as few walking people as possible.

## 1. Pick a target {#target}

**Gen 4 → Static**, **Searcher** tab, with your profile.

1. *Min Delay* 600, *Max Delay* 1200 (10 to 20 seconds of waiting), *Min Advance* 5, *Max Advance* 50.
2. *Category* and *Pokemon*, then filters: *Shiny* Star/Square, nature, IVs, ability, Hidden Power.
3. **Search** and pick a result. Note its **advance**.

In Platinum's Distortion World, loading the map costs 11 advances (and again each time you close a menu there): set
*Min Advance* to 11 or more for Giratina's Origin Forme.

Right-click the result → **Generate times for seed**. Pick a date and time, then in **Calibration** set *Delay* ± 20
and **Generate**: the list of nearby seeds, with their coin flips, is what you'll read a miss from.

## 2. The seed {#seed}

PokeTimerPlus: **DS**, RNG **DPPt Static**, *Target delay* and *Target second* from Seed to Time, *Calibrated delay*
**578** for a first try (see [Starting values](/pokeguideplus/timers-and-calibration/#starting-values)). Note the minutes before target.

1. Set the console's date, and the time minus those minutes; confirm the time and press **Start** together.
2. Either wait in the menu and start the game on the first countdown's last beep, or start the game earlier and soft
   reset on that beep (steadier on DSi and 3DS, which boot slowly).
3. Wait on the **Continue** screen and press A on the last beep.

## 3. Check the seed {#check}

**With Coin Flip**: in Seed to Time, click **Search Flips**. Flip the coin in the game and click heads or tails for each
flip until one seed is left. That's your hit: type its delay in PokeTimerPlus's *Delay hit*, **Update**, and start
again until you land on your seed. Then go on to [step 4](#advance).

**Without Coin Flip**: go on to step 4 directly, then [catch and check](#catch).

Delays usually come in **steps of 2**: if you always land one off, start a new game, back out with B, and the parity
flips. If you miss the second, change *Calibrated second* by one.

## 4. Reach the advance {#advance}

1. In the Static **Generator** tab: the seed you hit, your profile and target, **Generate**. The *Chatot* column shows
   the pitch of each advance.
2. Open the party, then Chatot's summary: Chatter plays. Flip to another Pokémon's summary and back: it plays again,
   one advance further. Follow along in the *Chatot* column.
3. Stop once you've **heard the pitch of the advance just before your target**. For target 100, look at the pitch on row
   99: when you've heard it, close the summary, the party and the menu, and start the encounter.

Hard to tell the pitches apart? Count the cries as well. The first one is advance 0, so target 100 takes 100 cries if
nothing else moved the RNG.

## 5. Catch and check {#catch}

If you missed, catch it and read its stats, nature and **characteristic**.

1. [**IV Calculator**](/pokeguideplus/iv-calculator/) (Searcher or Generator): your game, the species, stats, nature, characteristic. Rare Candies add
   rows. PokeFinderPlus uses today's characteristic names: "Often dozes off" is *Takes plenty of siestas*, "Often
   scatters things" is *Nods off a lot*.
2. Searcher: add the nature, ability and gender, delays around your target, **Search**, sort by **Seed**.
3. Find one of the seeds from your Seed to Time list: its delay goes in *Delay hit*, **Update**. If the seed was right
   and the advance wasn't, count the Chatot cries again, and check for people moving nearby.
