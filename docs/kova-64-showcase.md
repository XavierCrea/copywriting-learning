# Case Study 1 Walkthrough: KOVA 64 Coffee Grinder × Six Genres

[English Homepage](../README.md) · [中文完整演练](kova-64-showcase.zh-CN.md) · [Case Study 2: B2B Trade-Show Follow-Up](trade-show-follow-up.md)

This walkthrough demonstrates the **6-Genre Copy Firewall** inside `copywriting-learning`: starting from one locked fact sheet (zero invented specs), the skill produces six completely different deliverables tuned to each channel's job. Short-hook deliverables (Genres 1, 2, and the 3-second video opener in Genre 4) present **3 distinct angles—including a Blank-Slate Native Option drafted by a clean subagent with zero skill context**—while long-form structures (Genres 3, 5, and 6) ship **1 cohesive primary draft**.

![CASE 01 · One KOVA 64 Grinder × Six-Genre Copy Firewall Panoramic Card](assets/kova64-six-genres-en.png)

---

## Single Locked Fact Sheet (Demo Hardware · Zero Invented Claims)

- **Product:** `KOVA 64` (fictionalized demonstration hardware paired with a studio single-dose grinder photo), positioned as a mid-to-upper home single-dose flat-burr grinder at `` `$549` ``.
- **3 Hero Facts Emphasized by the Brand:**
  1. **64mm Red Titanium Flat Burrs (Espresso or All-Purpose selectable):** Ships pre-installed with one set; second set available for `` `+$85` ``; compatible with standard 64mm flat burrs.
  2. **400W Closed-Loop Servo Motor:** Holds steady torque under load; cold-starts dense light-roast beans at 800 RPM without stalling (`~10–14s` per 18g espresso dose).
  3. **800–1800 RPM Digital Variable-Speed Display:** 100-RPM digital steps so a great cup repeats cleanly the next morning.
- **Supporting Specs & Fixed Honest Limits:**
  - Angled short chute + silicone bellows: seasoned 18g light- and medium-roast tests average **`≤ 0.1g` retention** with bellows (`0.1–0.2g` without bellows; never print bare `"0.00g"` or `"100% zero retention"`).
  - Built-in exit-chute plasma ionizer (brush plasma pins every two weeks on oily dark roasts).
  - Tool-free quick-release burr chamber + stepless grind dial.
  - **`5.4 kg`** pure single-dose home design (no bean hopper, no timed dosing—not built for high-volume café rush); region-locked `110V` or `220V`; `2`-year motor and body warranty (burrs excluded as wear items).

---

## Genre 1 · Brand / Outdoor Short Lines (3 Angles · Zero Specs, Zero Footnotes)

> **Genre boundary:** Stop the glance in 1–3 seconds with one crisp idea or physical proof. **No spec tables, no pricing, and no disclaimer footnotes**—all formal conditions belong on the Genre 5 PDP.

- **Angle A (Mechanism Restraint · `M-029` + `M-031`)**
  > **800 RPM. Light roast. Zero stall.**
  - *Best fit:* Passing-distance outdoor or dark-studio print line; zero-adjective factual restraint aimed straight at upgrading home baristas.
  - *`qa_check.py --preset outdoor_short`:* `PASS · 6 words · 33 chars · warnings: []`
- **Angle B (Sensory Cup Rhythm · `M-027` + `M-012`)**
  > **Set the RPM. Keep the sweetness.**
  - *Best fit:* Lifestyle/flavor-led brand placement translating digital RPM control into repeatable cup sweetness.
  - *`qa_check.py --preset outdoor_short`:* `PASS · 6 words · 32 chars · warnings: []`
- **Angle C (`[Blank-Slate Native Option · Clean Subagent, Zero Skill Context]`)**
  > **Lock the RPM. Cold-start the light roast.**
  - *Origin note:* Drafted by an isolated clean subagent with zero access to the skill or case library—pairs repeatable speed and light-roast torque in insider shorthand.
  - *`qa_check.py --preset outdoor_short`:* `PASS · 7 words · 41 chars · warnings: []`

---

## Genre 2 · Instagram / Meta Feed Static Ad (3 In-Image Angles + Out-of-Image Caption + Handoff)

> **Genre boundary:** Keep **only 1 sharp hook inside the image**; place the scenario, burr choice, and retention conditions in the **out-of-image Caption**.

### 1. In-Image Single-Line Hook (3 Cold-Traffic Test Angles)
- **Angle A (Pain-to-Mechanism · `M-028` + `M-029`, Primary):** `Light roast at 800 RPM shouldn't stall your grinder.` (`brand_ad PASS · 9 words`)
- **Angle B (Dual Burrs + Repeatable RPM · `M-012`):** `Choose your 64mm Red Titanium burrs. Lock your digital RPM.` (`brand_ad PASS · 10 words`)
- **Angle C (`[Blank-Slate Native Option · Clean Subagent]`):** `Cold-starts dense light roasts at 800 RPM without stalling. $549.` (`brand_ad PASS · 10 words`)

### 2. Out-of-Image Caption (Paired with Angle A)
> **Slow-grinding dense light roasts shouldn't stall your motor—or leave you guessing yesterday's RPM.** *(Above the fold · `meta_primary PASS · 98/125 chars`)*
>
> KOVA 64 pairs a 400W closed-loop servo with an 800–1800 RPM digital display (100 RPM steps) so the shot that tasted sweet on Tuesday repeats on Wednesday. Choose 64mm Red Titanium Espresso or All-Purpose burrs out of the box—or add the second set later.
>
> Angled short chute + bellows keep average retention ≤ 0.1g (tested on 18g light/medium roasts), and a built-in plasma ionizer cuts static mess without daily misting. `` `$549` `` · See full burr guide & specs.

### 3. Copy-Visual Handoff Note for `art-direction-learning`
1. **Division of labor:** Copy states the 800 RPM light-roast stalling friction; visual demonstrates build precision via the angled brushed-aluminum silhouette and 1 subtle callout to the 400W servo housing.
2. **In-image vs. caption boundary:** Keep only 1 headline + 1 short callout (`400W Closed-Loop Servo`) + `KOVA 64` mark inside the image; keep burr options, `≤ 0.1g` test conditions, and pricing in the caption.
3. **Hard terms:** Preserve exact `800 RPM`, `400W`, `64mm`; never print bare `"100% Zero Retention"`.

---

## Genre 3 · Substack / Editorial Long-Form Post (1 Cohesive Draft · `M-030` + `M-005` + `M-031`)

> **Genre boundary:** Reads like an honest maker's note rather than ad copy—opens on shared frustration (Gradualization), reframes weight into engineering proof, and openly disqualifies café rush buyers.

> **Why we built a 5.4 kg servo grinder—and why we refuse to call it "zero retention"**
>
> If you have ever dialed a variable-speed grinder down to 800 RPM for a dense washed Ethiopian light roast, you know the sound: the motor groans, the burrs seize, and you end up dumping half a dose just to clear the chamber.
>
> Most home grinders in the `` `$400` `` bracket use open-loop motors. They spin fine when empty, then lose torque the moment hard beans hit flat steel. Worse, analog speed knobs give you no repeatable number—when Tuesday's espresso finally lands sweet and syrupy, you are guessing where the dial sat by Wednesday morning.
>
> That is why KOVA 64 pairs a 400W closed-loop servo with an 800–1800 RPM digital display in 100 RPM steps. The motor reads load and holds speed steady through light roasts at 800 RPM, while the screen turns flavor tuning into a recipe you can actually repeat.
>
> Out of the box, you pick 64mm Red Titanium Espresso burrs (heavier body, rounder sweetness) or All-Purpose burrs (cleaner pour-over and bright espresso). The tool-free quick-release chamber lets you clean or swap standard 64mm flat burrs without wrestling screws.
>
> Now for two trade-offs most grinder ads hide. First, KOVA 64 weighs 5.4 kg and has no bean hopper or timed dosing—it is a single-dose home tool, not a café workhorse for twenty back-to-back lattes.
>
> Second, we will not write "zero retention" without conditions. With the angled short chute, built-in plasma ionizer, and two taps on the silicone bellows, seasoned 18g light- and medium-roast tests average ≤ 0.1g retention (0.1–0.2g without bellows). Better you hear that from us than discover it on your scale.

- *`qa_check.py --preset editorial_long`:* `PASS · 288 words · 7 paragraphs · warnings: []`

---

## Genre 4 · 25-Second TikTok / Reels Script (3 Opening Hooks + 1 Complete 3-Column Script)

> **Genre boundary:** Natural spoken cadence, split into Visual / Spoken / On-Screen columns; show specs through sound and camera proof rather than reading spec sheets aloud, and respect 9:16 UI safe zones.

### First 3-Second Spoken Opening Hooks (3 A/B Angles · all `video_hook PASS`)
- **Hook A (Audio Stress-Test · Primary):** `"Most grinders choke when you drop light-roast beans in at 800 RPM."` (`PASS · 12 words`)
- **Hook B (Dial-In Frustration · `M-003`):** `"Why does Tuesday's sweet espresso never taste the same on Wednesday?"` (`PASS · 11 words`)
- **Hook C (`[Blank-Slate Native Option · Clean Subagent]`):** `"18 grams of dense light roast, 800 RPM—let's see if it stalls."` (`PASS · 13 words`)

### Complete 25-Second 3-Column Script

| Time | Visual (Show, Don't Read Specs) | Spoken Voiceover | On-Screen Text (9:16 Safe Zone) |
| :--- | :--- | :--- | :--- |
| **0–3s** | Tight macro: finger taps display to `800`, drops dense light-roast beans into running chute; **raw mic audio** catches steady low hum | *"Most grinders choke when you drop light-roast beans in at 800 RPM."* | `800 RPM · LIGHT ROAST` |
| **3–10s** | Display stays locked at `800` under load; quick cut stepping up to `1600` for faster espresso pull | *"A 400W closed-loop servo holds torque under load, and 100-RPM digital steps mean you can actually repeat a great shot tomorrow."* | `400W CLOSED-LOOP SERVO`<br>`800–1800 RPM DIGITAL` |
| **10–17s** | Tool-free twist unlocks burr chamber; hold 64mm Red Titanium Espresso & All-Purpose burrs side-by-side | *"Pick 64mm Red Titanium Espresso or All-Purpose burrs out of the box—and open the quick-release chamber without a screwdriver."* | `64MM RED TITANIUM BURRS`<br>`TOOL-FREE QUICK RELEASE` |
| **17–22s** | Macro on chute: clean drop into brushed cup with plasma ionizer (no RDT bottle); two bellows taps; scale `18.0g → 17.9g` | *"Built-in plasma cuts static without daily spraying. Two taps on the bellows, and seasoned 18-gram doses average under 0.1 grams retained."* | `PLASMA IONIZER · ≤ 0.1G AVG` |
| **22–25s** | Wide counter shot of brushed silver + oak `KOVA 64` | *"Home espresso and pour-over on one counter—burr guide is in the link."* | `KOVA 64 · $549` |

---

## Genre 5 · DTC Product Page Hero & 3-Step Spec/Boundary Modules (1 Cohesive Draft · `QA-1` Active)

> **Genre boundary:** Directly contrasts Genre 1's restraint—here the **Confirmed Fact → Concrete Use → Condition / Limit** ladder closes every buying question transparently.

- **Hero Headline (`hero_headline PASS · 10 words / 58 chars`):** `400W Servo. 800–1800 RPM Display. 64mm Red Titanium Burrs.`
- **Subhead:** `Single-dose home flat-burr grinder · Espresso or All-Purpose burr set pre-installed · $549`
- **Primary CTA (`cta PASS · 3 words`):** `Compare Burr Sets`

### Module 1 · 64mm Red Titanium Flat Burrs (Fact → Concrete Use → Limit)
> **64mm Red Titanium Flat Burrs — Choose Your Geometry.** Order pre-installed with Espresso burrs for thicker crema and syrupy sweetness, or All-Purpose burrs for clearer pour-overs and bright light-roast espresso.
>
> Need both? Add the second burr set for `` `$85` ``, or swap in standard 64mm flat burrs via the tool-free quick-release chamber. **Limit:** one set ships installed; burrs are wear items excluded from the 2-year warranty.
> *(`qa_check.py --preset pdp_section`: `PASS · 64 words · warnings: []`)*

### Module 2 · 400W Closed-Loop Servo & 800–1800 RPM Display (Fact → Concrete Use → Limit)
> **400W Closed-Loop Servo + 800–1800 RPM Digital Display (100 RPM steps).** Holds steady RPM cold-starting dense light roasts at 800 RPM (~10–14s per 18g espresso dose) and gives you an exact number to log when dialing in new beans.
>
> **Limit:** Set target RPM before dosing beans for cleanest step tracking; ships in dedicated 110V or 220V regional versions (not dual-voltage).

### Module 3 · Low-Retention Chute, Plasma Ionizer & Home Positioning (Fact → Concrete Use → Limit)
> **Angled Short Chute + Silicone Bellows + Plasma Ionizer + Stepless Dial.** Adjust continuously from coarse pour-over to fine espresso with far less static mess and no daily RDT spray routine.
>
> **Measured conditions & limits:** Seasoned 18g light/medium roasts average **≤ 0.1g retention** with two bellows taps (**0.1–0.2g** without bellows). Brush the chute plasma pins every two weeks on oily dark roasts. Pure single-dose **5.4 kg** home machine—**no bean hopper or timed dosing**, not built for high-volume café service. Covered by a 2-year motor and body warranty.

---

## Genre 6 · Justified-Reason Promotional Email (1 Cohesive Draft · `M-019` + Collier Mechanism)

> **Genre boundary:** Applies `M-019` and [Gradualization, Redefinition, and Justified Price Cuts](../library/cases/en/C-schwartz-gradualization-and-redefinition.md)—backs a price cut with a verifiable operational reason instead of fake countdown urgency, and states clearly what is identical vs. what differs.

- **Subject (`email_subject PASS · 43 chars / 9 words`):** `38 KOVA 64 units in Batch-1 boxes — $70 off`
- **Body (`cold_email PASS · 123/125 words`):**

> Hi [First Name],
>
> For Batch 2 of KOVA 64, we switched from high-density foam inserts to a smaller molded-pulp box to cut freight volume by 18%. That leaves 38 silver units already sealed in Batch-1 foam cartons sitting in our warehouse.
>
> Instead of unboxing and repacking 38 new grinders by hand, we are taking `` `$70` `` off (`` `$479` `` instead of `` `$549` ``) until those 38 boxes clear.
>
> What is identical: the 400W closed-loop servo, 800–1800 RPM digital display, your choice of 64mm Red Titanium Espresso (19 left) or All-Purpose burrs (19 left), and the full 2-year warranty.
>
> What is different: it arrives in the Batch-1 foam carton. No coupon code—once the 38 boxes ship, pricing returns to `` `$549` ``.
>
> `[Claim a Batch-1 Unit ($479)]`

---

## Verified `scripts/qa_check.py` Output Across All 6 Genres

```text
[PASS] EN-G1-AngleA       (outdoor_short ) | chars=  33 words=  6 | warnings: []
[PASS] EN-G1-AngleB       (outdoor_short ) | chars=  32 words=  6 | warnings: []
[PASS] EN-G1-Native       (outdoor_short ) | chars=  41 words=  7 | warnings: []
[PASS] EN-G2-AngleA       (brand_ad      ) | chars=  52 words=  9 | warnings: []
[PASS] EN-G2-AngleB       (brand_ad      ) | chars=  59 words= 10 | warnings: []
[PASS] EN-G2-Native       (brand_ad      ) | chars=  65 words= 10 | warnings: []
[PASS] EN-G2-CaptionFold  (meta_primary  ) | chars=  98 words= 14 | warnings: []
[PASS] EN-G3-Editorial    (editorial_long) | chars=1657 words=288 | warnings: []
[PASS] EN-G4-HookA        (video_hook    ) | chars=  66 words= 12 | warnings: []
[PASS] EN-G4-HookB        (video_hook    ) | chars=  68 words= 11 | warnings: []
[PASS] EN-G4-Native       (video_hook    ) | chars=  62 words= 13 | warnings: []
[PASS] EN-G5-Hero         (hero_headline ) | chars=  58 words= 10 | warnings: []
[PASS] EN-G5-PDP-Sec1     (pdp_section   ) | chars= 419 words= 64 | warnings: []
[PASS] EN-G5-CTA          (cta           ) | chars=  17 words=  3 | warnings: []
[PASS] EN-G6-Subject      (email_subject ) | chars=  43 words=  9 | warnings: []
[PASS] EN-G6-Body         (cold_email    ) | chars= 715 words=123 | warnings: []
```
