---
description: Shiny starters, roaming Raikou and Entei, legendaries and gifts in Pokémon HeartGold and SoulSilver by RNG manipulation, checked with Irwin's phone calls, with PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: Your TID and SID in a PokeFinderPlus profile, Juggler Irwin's phone number (not for the starters), a Master Ball (optional)
toc: true
credit: "Checking a seed with phone calls comes from Smogon's [Gen 4 RNG guide](https://www.smogon.com/ingame/rng/dpphgss_rng_part2)."
written_for: PokeFinderPlus 4.4.2-plus.3 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

HeartGold and SoulSilver build their seed like Diamond, Pearl and Platinum: from the console's **date and time** and the
**delay** (how long the game ran before you pressed A on Continue). What changes is how you check it: there is no Coin
Flip app, but the **Pokégear** tells you which seed you hit in under a minute.

From the seed, the RNG only moves when something random happens. Each move is one **advance**, and your Pokémon is
decided by the advance you start the encounter on. New to Gen 4? The [DPPt static guide](/pokeguideplus/dppt/static/)
explains the same steps with a Chatot.

## What moves the RNG {#moves}

| What | Advances |
|---|---|
| Loading the save | 1 per roaming Pokémon still free (Raikou, Entei, Latias or Latios); now and then one more |
| A phone call to **Irwin** | 1 |
| A Chatot's Chatter | 1 |
| Someone nearby who turns or walks at random | 1 each time |
| Walking where wild Pokémon appear | varies: save next to your target |

So with Raikou and Entei roaming, the first advance you can use is **2**. With none, it's **0**.

**Irwin** is a juggler on Route 35. Battle him and take his number. He gives one of three answers, picked by the RNG,
at any point of the game except while Team Rocket holds Goldenrod's Radio Tower. Prefer him to Professor Elm, whose
three answers only come after the credits and once he has told you about Pokérus. Don't call other trainers here.

**No signal:** Lugia's cave, the Safari Zone and the League rooms. There, aim for the first advance after loading, or
use a Chatot.

## 1. Pick a target {#target}

**Gen 4 → Static**, **Searcher** tab, with your profile.

1. *Min Delay* 600, *Max Delay* 1200. *Min Advance*: the number of Pokémon roaming. *Max Advance*: 10 more, or the
   same number for the quickest attempt (no call to make).
2. *Category* and *Pokemon*, *Shiny* Star/Square, then a nature or IVs if you want them.
3. **Search**, pick a result and note its **advance**.

Right-click it → **Generate times for seed**. That opens **Seed to Time**, tab **HGSS**. Pick a date and time. Rather
keep the clock as it is? See [A seed you can hit today](/pokeguideplus/dppt/seed-today/).

## 2. Hit the seed {#seed}

Save **right next to your target**, with a free party slot. If Pokémon are roaming, open the Pokégear's map before you
save and note their routes.

PokeTimerPlus: **DS**, RNG **HGSS Static**, *Target delay* and *Target second* from Seed to Time, *Calibrated
delay* **488** for a first try (see [Starting values](/pokeguideplus/timers-and-calibration/#starting-values)). Note the minutes before target.

1. Set the console's date, and the time minus those minutes; confirm the time and press **Start** together.
2. Start the game on the first countdown's last beep.
3. Wait on the **Continue** screen and press A on the last beep.

## 3. Check the seed {#check}

Fill in Seed to Time's HGSS tab **before** the attempt:

- **R**, **E** and **L**: tick the ones that are roaming (Raikou, Entei, Latias or Latios) and type the route each was
  on **when you saved**. **Map** shows the route numbers.
- *Player Location*: the route you were on just before the map you're standing on; 0 if it wasn't a route.
- In **Calibration**, *Delay* 20 and *Second* 1, then **Generate**: the seeds around yours, with their *Calls* and
  *Roamers*.

After loading, don't change maps:

1. **Roamers:** open the Pokégear's map and compare their new routes with the *Roamers* column. Often one row is left.
   Two neighbouring seconds can give the same routes, so confirm with a call or two.
2. **Calls:** call Irwin. Click **Search Calls**, choose **Irwin**, and press **K**, **E** or **P** for each answer (the
   window shows the three texts) until one seed is left.

Another seed: type its delay in PokeTimerPlus's *Delay hit*, **Update**, and start again. If you miss the second, change
*Calibrated second* by one. Always one delay off? Change the console's **year** by one to flip odd and even, and keep the
year in PokeFinderPlus as it was.

## 4. Reach the advance {#advance}

In the Static **Generator** tab, generate the seed you hit. The *Call* column gives Irwin's answer for each advance.

Keep calling Irwin until you hear the answer on the row **just before your target**, then start the encounter. For
target advance 6 with two roamers, that's 4 calls: 2 + 4 = 6.

## The starters {#starters}

Professor Elm's three Poké Balls hold Pokémon made **one after the other** when the choice screen opens, 4 advances
apart:

| Starter | Advance |
|---|---|
| Chikorita | *n* |
| Cyndaquil | *n* + 4 |
| Totodile | *n* + 8 |

*n* is the advance you open the choice on: **0** if you load the save and go straight to the machine. So:

1. Search your starter (*Category* Starters) with *Min Advance* and *Max Advance* both on its number: 0, 4 or 8.
2. Save in front of the machine, hit the seed, and open the choice **at once**. Don't advance anything by hand: the
   game makes the other starters itself.
3. The screen shows each Pokémon in its real colours. Shiny? Take it. Not shiny? Reset without choosing.

You have no Irwin at this point. To see which seed you hit, take a starter and find its nature and stats with the
[**IV Calculator**](/pokeguideplus/iv-calculator/), as in the
[DPPt starter guide](/pokeguideplus/dppt/tid-starter/#starter-adjust), then reset.

*The three positions are read in the game's code, and a shiny starter was obtained this way on a retail cartridge.*

## Raikou and Entei: both shiny {#roamers}

The scene in the Burned Tower's basement makes both roamers, 5 advances apart:

| Roamer | Advance |
|---|---|
| Raikou | *n* |
| Entei | *n* + 5 |

*n* is any advance you can reach. A seed with **two shiny advances 5 apart** makes both of them shiny in one go.

**Find such a seed:**

1. Static **Searcher**: *Category* Roamers, *Pokemon* Raikou, *Shiny* Star/Square, no other filter. *Min Delay* 600,
   *Max Delay* 3000, *Min Advance* 0, *Max Advance* 35. The two beasts are made the same way, so this one search serves
   both.
2. Copy the rows into a spreadsheet and sort them by seed, then by advance. You want the same seed twice, with advances
   5 apart.

Such pairs are few: expect a handful in that range, sometimes none. If there's none, raise *Max Delay* (1000 is about 17
seconds of waiting) or *Max Advance*. Only want one of them? Any shiny seed does: count *n* for Raikou, or *n* = its
advance − 5 for Entei.

**Release them:**

1. Get Irwin's number first. Save in the basement, **one step** from starting the scene.
2. Hit the seed. Nothing roams yet, so you start on advance 0: check it with calls to Irwin.
3. After *n* calls in all, start the scene. **Don't save** afterwards.
4. Find one of them and look at it. Shiny: save, and hunt them at your pace. A shiny roamer stays shiny when it flees.
   Not shiny: reset.

About one seed in 16, the game draws Raikou's first route twice and Entei comes out on *n* + 6. If Raikou is shiny and
Entei isn't, that's the usual reason: use another seed.

*Both roamers came out shiny on a retail cartridge this way, with n = 0.*

## When it goes wrong {#problems}

- **No row fits the roamers' routes:** check the routes you noted before saving, and that you didn't change maps after
  loading. Then trust the calls only.
- **Right seed, wrong Pokémon:** someone nearby moved the RNG, or you walked in wild grass or a cave. Save closer to the
  target and be quicker, or aim for a lower advance.
- **Irwin always says the same thing:** Team Rocket is in the Radio Tower. Finish that first.
