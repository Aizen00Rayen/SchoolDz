# Scoring creatives /100

The video gives a selection method (many videos, most saves and shares, spoken Darija, price on screen). The points below are **[added]**: a structured opinion to choose what to test. Only cost per delivered order proves a creative, and the score should say so.

## Look before scoring
- **Video file:** `python3 scripts/video_frames.py video.mp4 --out <folder>` gives format, length, sound, and a contact sheet with dense frames for the first 3 seconds. Open the image. Frames do not carry speech: get a transcript or ask the user what is said.
- **Link:** TikTok or ad data and transcript through `sources.md`. If only text and statistics were available, say the visuals were **not seen**, and leave visual criteria blank.
- **Image:** open it directly.

## Rubric

| Key | Max | Full marks when |
|---|---|---|
| `hook` | 20 | first 3 s show the problem, result or a surprise; understood without sound |
| `demo` | 15 | product clearly seen working, real size and use |
| `desire` | 10 | one clear pain, before/after or benefit; not a list of specifications |
| `offer` | 10 | price on screen in the local way (250 ألف), cash on delivery, delivery to all wilayas |
| `voice` | 10 | natural Darija voice, clear sound; AI voice is fine if it sounds human |
| `trust` | 10 | real hands/home/customer, honest claim, matches the delivered product |
| `cta` | 5 | says and shows what to do: «اطلب الآن» |
| `format` | 10 | vertical 9:16 or 4:5, about 15-45 s, sharp, large captions, no foreign watermark |
| `market` | 10 | strong saves + shares for its views, or the ad has run for weeks |

Reading `market`: compare (saves + shares) ÷ views with other videos of the same product rather than a fixed number.

## Calculate
```bash
python3 scripts/cod_calc.py creative hook=16 demo=12 desire=8 offer=4 voice=7 trust=8 cta=3 format=9 market=6
```
Leave out what could not be judged: the script rescales and shows coverage. Under 70% coverage call it provisional. Add `--blocker "reason"` for a rights, policy or false-claim problem: the score is then capped at 40, because a good video that gets rejected earns nothing.

| Score | Action |
|---|---|
| 80+ | test first |
| 65-79 | test, fix the weak points if quick |
| 50-64 | re-edit first |
| < 50 | leave it |

## Output
Score, one-line verdict, table (criterion, points, the evidence with its second), three fixes in order of impact, and a rewritten hook plus voice-over in Darija ready to record. When comparing several, rank them and name which to launch.

## Getting 5-20 creatives
1. TikTok search by product photo, and by name in Arabic/French.
2. Keep those with the most saves and shares.
3. Ask the supplier for theirs, or film with the sample.
4. Re-edit: new hook, Darija voice-over, price on screen, clean captions. The presenter prefers voice or nasheed to music.

**[added]** Another seller's video belongs to them; copies risk takedown and ad rejection. Prefer supplier clips with permission or own footage, and tell the user when a source is not theirs.

## Hook patterns (Darija)
- Problem: «عييت من ... كل يوم؟»
- Result: «شوف كيفاش ولات الكوزينة في دقيقة»
- Gift: «إذا راك تحوس على هدية ...»
- Price: «بـ 250 ألف برك، والدفع عند الاستلام»
