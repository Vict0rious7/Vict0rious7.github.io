---
description: Shiny starter in Pokémon FireRed and LeafGreen on a GBA or DS, and your Secret ID with it, using PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: A new game of FireRed or LeafGreen, with text speed set to Fast before you start it
  Time: An evening or two, most of it calibrating
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

You can't choose your IDs in FireRed and LeafGreen, but you can narrow your Secret ID down to a handful of values while
starting the game, then confirm the right one by hitting a shiny starter. Read the
[introduction](/pokeguideplus/frlg/introduction/) first: the starter is your first two-press attempt.

## How it works {#how}

Your Trainer ID is set when you leave the naming screen, and the game uses it as a seed for the RNG. The Secret ID is
drawn from that RNG a fixed number of advances after you close the last text box of Oak's speech. Time that press and
you know roughly which advance the SID came from, so you have a short list of candidates.

## 1. Time the intro {#intro}

Set **TEXT SPEED** to **FAST** first. The game keeps your options when you start a new game over an old save, so if
you have no save yet, start one, change the option, save, then start the real new game.

1. Start a new game and go as far as the naming screen. Type your name but don't confirm it yet.
2. In PokeTimerPlus, open **GB / GBA**, RNG **RSE Static** (a plain advance timer), set **Played on**,
   *Target frame* **901**, *Calibration* 0.
3. Confirm your name and press PokeTimerPlus's **Start** at the same moment (or confirm it on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on).
4. Go through the text until **"Your very own POKéMON legend is about to unfold!"** and press A on the last beep.
5. In your room, open your Trainer Card and note your **TID**.

## 2. List the candidate SIDs {#candidates}

The SID is drawn a set number of advances after that last press. The number depends on your language, because the
next text box has a different length:

| Language | SID advance after a 901 press |
|---|---|
| English | 1150 |
| French | 1106 |
| German | 1109 |
| Italian | 1137 |
| Spanish | 1103 |
| Japanese | 1095 |

In PokeFinderPlus: **Gen 3 → IDs**, tab **FRLGE**.

1. *TID*: your TID (in decimal, as on the card).
2. *Initial Advances*: your language's advance minus 10 (1140 in English), *Max Advances* **20**, **Generate**.
3. Keep this list. The SID on your language's advance is the first candidate; its neighbours are the next ones.

## 3. Save in front of the Poké Ball {#save}

Play until you stand in front of the Poké Ball of the starter you want in Oak's lab. Pick up the Potion from the PC
in your room on the way: it helps you win the first rival battle. In the options, set **SOUND** Mono and
**BUTTON MODE** L=A (you may change them in the next step). **Save.**

## 4. Find a shiny starter for a candidate {#target}

1. In **Profile Manager** (Gen 3), create a profile: *Version* FireRed or LeafGreen, your TID, the candidate SID.
2. Open **Gen 3 → Static** with that profile. Above the tabs, in the **FRLG initial seed** box: your *Game* and
   *Console*, *Sound* Mono, *Button Mode* L=A, *Seed Button* A, *Extra Button* None.
3. **Searcher** tab: *Method* Method 1, *Category* Starters, *Pokemon* your starter, *Shiny* Star/Square. Leave the
   IVs wide open (the search takes a little longer).
4. **Search.** Results are sorted by **Total Time**; take one of the first. Its *Seed Time (ms)* and *Advances* are your
   two targets.

No result in a reasonable time? Try another *Sound* or *Button Mode* (or *Any*), then change the game's options to
match and save again.

## 5. Attempts {#attempts}

Right-click your result → **Calibrate in Generator**. The Generator tab fills in your seed, its neighbours (*Seed ±*)
and the advances around the target: this is where you will look up each attempt.

PokeTimerPlus: **FRLG Static**, *Seed time* and *Target advance* from the result, both calibrations 0.

1. Do the [attempt](/pokeguideplus/frlg/introduction/#attempt): power on with **Start**, hold A at the title screen
   on the first countdown's last beep, load your save.
2. Talk to the Poké Ball and go through the text up to **"This POKéMON is really quite energetic!"**.
3. Press A on the last beep.

## 6. Which seed and advance did you hit? {#adjust}

1. Read the starter's nature and stats (Pokémon → Summary).
2. In the Generator: *Shiny* Any, [**IV Calculator**](/pokeguideplus/iv-calculator/) with level 5 and the stats, **Generate**.
3. Level 5 stats leave many matches. Win the rival battle to reach level 6, add a row to the IV Calculator with the
   new stats and generate again. Don't save. Battle wild Pokémon instead if you lost, without gaining more than 3 EVs
   in any stat, or the calculator gets wrong numbers.
4. One result left: type its *Seed Time* and advance in PokeTimerPlus's two *Hit* fields, **Update**, and try again.
   None: the attempt went wrong (check the game options and the timer) or the hit is outside the window: widen
   *Seed ±* to 50 and the advances by 1000 each way.

Once you're within about 50 ms and 3 advances, lower *Seed ±* to 10 and the advance window to 10 each way: one level
5 starter is then usually enough to know where you landed.

## 7. Hit, but not shiny? {#wrong-sid}

When you hit the target seed and advance and the starter isn't shiny, your SID is not that candidate. Go back to
[step 4](#target) with the next one from your list (one advance on either side): change the SID in the profile and find
that SID's nearest shiny. Your calibration carries over.

Most players are within 5 advances of their language's number. If none of those 11 candidates works, the intro press
was probably off by more: start a new game and try again, or keep checking further out.

Once a starter comes out shiny, **that SID is yours**: keep it in your profile for every FireRed/LeafGreen guide. You
can reset over the shiny to nickname it, with the same timers.
