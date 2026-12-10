---
description: "Choose your Trainer ID and Secret ID on a new game of Pokémon X or Y: tap along with the professor's blinks in PokeFinderPlus, then let PokeTimerPlus time your four presses and the last A."
status: retail-author
facts:
  You need: X or Y on a 3DS or 2DS, a computer next to it with sound, PokeFinderPlus and PokeTimerPlus
  Time: About 10 minutes per try, plus the wait for the ID you pick
toc: true
written_for: PokeFinderPlus 4.4.2-plus.3 (Gen 6 → IDs) and PokeTimerPlus 0.3.0 (3DS → XY TID)
checked: 2026-12-10
---

In X and Y, your [Trainer ID and Secret ID](/pokeguideplus/glossary/#tid-sid) come from one number, drawn a few
seconds after you accept your name. The RNG that draws it moves every time a character on screen **blinks**, so the
ID depends on how long the opening lasts. You can choose both numbers, and with them your
[TSV](/pokeguideplus/glossary/#tsv): the value every shiny you RNG later must match.

It takes two tools:

- **PokeFinderPlus** finds where the RNG is from about ten blinks of the professor that you tap along with, and lists
  the IDs ahead.
- **PokeTimerPlus** follows the blinks from there, takes a key press at four moments of the opening, then counts down
  to the A press that gives your ID.

!!! warning "A new game deletes your save"
    This guide starts from an empty save. Move anything you want to keep to Pokémon Bank first. Once you're in the new
    game, nothing is saved until you save it yourself: you can reset and try again as often as you like.

!!! note "Credits"
    Method and timeline values: BZL's 6genTidSearch, used with his permission
    ([his X/Y guide](https://blog.bzl-web.com/entry/2020/08/31/202306), in Japanese).

## 1. Before you start {#setup}

1. Open **PokeFinderPlus** → **Gen 6** → **IDs**, tab **X/Y**.
2. Open **PokeTimerPlus** → **3DS** tab → **XY TID**. Under **Protagonist**, pick **Boy** or **Girl**: the one you'll
   choose in the game. The timings differ, so it must match.
3. Under **Calibration**, start with **A press** −1265 ms and **Blink offset** 20 frames: the values that hit on an
   original 2DS, for the boy and the girl alike. **Save to profile**.
4. Delete your save: on the title screen, hold **Up + B + X** and confirm.
5. Start a new game and play through the professor's speech, past the Pokémon montage, until his face fills the
   screen on **"We live together with these Pokémon, lending our strength to one another to live and prosper."**: his
   last line before the boy and girl choice. **Stop there**: don't press A. He blinks every 3 to 9 seconds.

!!! warning "Not on his first lines"
    Tap the blinks on that close-up only. On the earlier screens other characters blink too (the Pokémon of the montage),
    for as long as you stay on them, and the ID list goes wrong by as many blinks.

## 2. Find the seed {#seed}

1. In PokeFinderPlus, press **Space** (or **Blink (Space)**) each time the professor blinks. The first press starts
   the clock; each next one adds the gap in frames to **Blink Gaps**. Tap about **10 blinks** (the box says "10
   gaps"). Click on an empty part of the window if Space types into a field.
2. Leave **Min Blink Advance** and **Max Blink Advance** at 5 and 20. Choose **All Seeds** and click **Search**. It
   tries every seed and can take several minutes; leave the game on the professor meanwhile.
3. Most of the time one seed comes out. **Click it**: the Generator's **State** and **First Tap** are filled, and so is
   **Base Seed** for your next tries.
    - **Several seeds:** keep tapping a few more blinks (the list goes on) and search again.
    - **No seed:** a tap was off. **Clear**, and tap again.

## 3. Choose your ID {#choose}

1. In the **Generator**, under **Filters**, pick what you want (**TID**, **SID**, **TID/SID** or **TSV**) and type it,
   one per line (`12345/54321` for TID/SID). Leave it empty to list everything.
2. **Max Advances**: 5000 by default. Each blink of any character is one advance; 5000 can be more than an hour away.
3. Click **Generate**, select the ID you want, and click **Send to PokeTimerPlus**.

PokeTimerPlus switches to XY TID and **starts at once**, beeping on the professor's blinks. If it says "Not sent", the
details are on the clipboard: in PokeTimerPlus click **Paste**, then **Start**.

## 4. Line up the beeps {#beeps}

Watch the professor. Each beep should land on a blink:

- Beep **after** the blink: **Faster**.
- Beep **before** the blink: **Slower**.

Each click moves the beeps by one frame. **Blink offset** keeps the total, and **Save to profile** keeps it for your
next try. The beeps are only a guide: if they drift a little later on, that's fine.

## 5. The four presses {#presses}

At each of these moments, press **A on the console and Space on the computer together**, with PokeTimerPlus in front.
**Next step** names the one that's coming:

| Next step | In the game |
|---|---|
| 1. Professor blinking screen | The A on "We live together with these Pokémon…", the close-up where you tapped. Then choose your character and appearance. |
| 2. "Tell me your name?" | The A on "Would you tell me your name?". Then type your name and put the cursor on the Enter arrow. |
| 3. Name entered | The A on the Enter arrow |
| 4. Name right? "Yes" | The A on **Yes** at "Did I get that right?" |

Take your time between them: only the moment of each press counts. Choose the character you picked in
PokeTimerPlus, and always answer **Yes** to your name: a "No" breaks the plan.

## 6. The last A {#last-a}

After the fourth press, the game waits for your A: don't touch it. PokeTimerPlus lists every ID you can still get:

| Column | What it means |
|---|---|
| TID, SID, TSV, TRV | The ID that row gives (TRV plays no part in shininess) |
| Wait (f) | Frames from your fourth press to the A press |
| Window (f) | How many frames the A can land in and still give that ID |
| A in | Time left before the A press; "passed" when it's too late |

The ID you sent is already selected. If it has passed, pick another row: one with a wide **Window**, a few minutes
away. Very long waits drift, and an ID less than a few seconds away is refused ("Too soon: pick a later ID").

Press **A on the last beep**. Your TID is on your trainer card as soon as the intro ends.

## 7. After a miss {#miss}

1. In PokeTimerPlus, type the TID you got in **Hit** and click **Update**. It corrects **A press** by the frames you
   were early or late. **Save to profile**.
2. Reset the game (**L + R + Start**) and play to the professor again.
3. In PokeFinderPlus, tap the blinks again, choose **Near Base Seed** and **Search**: it only looks after your base
   seed, so it takes seconds. Then go on from [step 3](#choose).

What the TID you got says:

- **A row or two from your target:** the last A was early or late. **Update** takes care of it. If your misses then
  jump from one side of the target to the other, Update went too far: set **A press** halfway between your last two
  values.
- **Many rows off, or "not near the target":** the opening went wrong. Most often the blinks were tapped, or press 1
  made, on another of the professor's lines than the close-up; or a press was missed, or the wrong protagonist picked.
  Keep the calibration and try again.

Narrow windows are the best test of your calibration: a hit on one says your A press is right to a few frames.

Only save once your trainer card shows the ID you wanted.
