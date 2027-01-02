# Finding products

## Types
- **Burned (محروق) products**: many sellers already run them. Proven demand, heavy competition, roughly 300-700 DA net each. Best for beginners.
- **Exclusive/new**: little competition, hard to find. Best in a field the user already knows.
- **Brand**: best long term, protected margin, needs capital and patience. Next step after about 30-50 orders/day.

## Procedure
1. **Niches.** List about 10: car, kitchen, plumbing, DIY, gardening, baby, beauty, phone, home storage, health/comfort. Ask what the user knows; familiarity is an advantage.
2. **Keywords.** For each niche write 5-10 searches in Arabic, Darija and French. Include names people really type ("كوزينة", "organisateur cuisine").
3. **Marketplace.** Search each keyword around Algiers, Sétif and Oran. The manual version: open products, ask sellers the price (this also trains the Facebook feed), then scroll the feed and note sponsored "Shop now / Order now" ads. About a week per niche.
4. **Meta Ad Library**, country DZ: who sells it, how many sellers, since when, at what price, with which video. No result means little competition *or* a bad keyword, so try variants before concluding.
5. **TikTok**: search the product in Arabic and French; saves and shares matter more than likes.
6. **Telegram wholesale channels**: is it in stock, at what wholesale price? See `sources.md`.
7. **Price check**: run `cod_calc.py profit` with the *lowest* serious competitor price.

## Winner ratio (from the video)
`likes ÷ (comments + shares)` on the ad's post. Lower is better, because buyers comment and share while browsers only like.

| Ratio | Reading |
|---|---|
| ≤ 5 | excellent |
| ≤ 10 | good |
| 10-20 | average |
| ~20 and above | weak |

Examples: 1000 ÷ 200 = 5; 500 ÷ (100+50) = 3.3. **[added]** Ignore it under about 100 likes, and read the comments: 200 complaints also give a "good" ratio.

## Product score /100 [added]
Use it to rank a shortlist, not to promise a winner.

| Criterion | Points |
|---|---|
| Demand: ratio, recent orders/price questions in comments, several sellers | 25 |
| Net profit per delivered order (0 under 300 DA, full from 700 DA) | 25 |
| Competition: beatable price or a clear new angle | 15 |
| Creatives: 5+ good usable videos exist | 15 |
| Supply: wholesaler found, in stock, restock possible | 10 |
| Low return risk: no sizes, not fragile, does what the video shows | 10 |

If net profit is negative or supply was not found, say "not ready" whatever the total.

## Avoid [added]
Counterfeit brands, medicines and supplements with cure claims, weapons, and anything restricted by Meta or by Algerian rules. Seasonal products close to the end of their season.

## Output
Table: product, niche, competitor price (lowest / usual), wholesale price + source + date, ratio, number of active advertisers and oldest ad date, net DA per delivered order, score, links. Then the top 3 with one reason and the next action each. Save the shortlist to `flown-data/products.csv` when the user is building one over several days.

Before buying: get a sample, and buy a **small** quantity only after the ad test. At the market, go the first time with the list only to collect prices, buy later.
