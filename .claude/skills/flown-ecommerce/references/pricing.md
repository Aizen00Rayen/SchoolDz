# Pricing and profit

## Rules from the video
- Burned product: never price above competitors. After ordering, buyers keep seeing cheaper ads and then refuse the parcel.
- Know the wholesale price **before** testing.
- Real ad cost = Facebook cost per purchase ÷ (confirmation rate × delivery rate). Shortcut: 65%/60% ≈ ×2.5; 60%/60% ≈ ×3 (exactly 2.78).

Worked example: sell 1,900, buy 800, margin 1,100. Packaging 30, calls 20, transport 50 leaves 1,000. Ads $0.60 × 3 × 280 ≈ 500. About **500 DA** net.

## What the video leaves out [added]
Each refused parcel can cost a return fee and wasted packaging. Many "profitable" products lose money here. Ask for the carrier's real return fee; if unknown, show the result with 0 and say it is optimistic.

Also check who pays delivery. With "free delivery" the seller pays it, so put it in `--delivery-paid`.

## Calculate
```bash
python3 scripts/cod_calc.py profit --sell 1900 --buy 800 --cpa 0.6 --rate 280 \
  --confirm 60 --deliver 60 --packaging 30 --calls 20 --transport 50 --return-fee 200
```
It prints net profit per delivered order, the **break-even** cost per purchase and the target cost that leaves the wanted profit (`--want`, default 500 DA). That target is what `decide` needs in the ad test.

Costs entered with `--packaging`, `--calls` and `--transport` are per delivered order, as in the video.

## Offers
Bundles raise profit because ad and delivery cost is shared. Video example: 1 = 2,700, 2 = 5,000, 3 = 6,500 DA with free delivery. Calculate each tier separately: sell = tier price, buy = quantity × unit cost. Test one variable at a time: product, then price, then offer.
