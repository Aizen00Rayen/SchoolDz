# Meta ads

## 1. Foundations
- Account restrictions happen to everyone. Use the **real** name, surname and birth date as on the ID card. Correct the old profile rather than make a new one (a new one needs 1-2 weeks of normal use). If asked, send a clean scan of the ID; an answer usually takes 24-48 h.
- Confirm identity, turn on two-factor, add the phone **before** creating the Business Manager.
- Create the page, then the business portfolio, then the ad account in **USD**, timezone GMT+1. Give yourself full access and verify the business email.
- Add the card to the portfolio first, then to the ad account. CIB and Dahabia do not work for Meta.
- WhatsApp number is verified when publishing the first ad.

**Warm-up:** engagement ad $1/day × 3 days, then traffic to the profile $2/day × 3 days (about $9). Turn off and check the bill was really charged. Do not open with $50/day.

Do not help evade a ban with fake identities or bought accounts: appeal with real documents.

## 2. Pixel and Conversions API
1. Events Manager > Connect data > Web > create the pixel, copy its ID.
2. Tassyir > Settings > Pixel & tracking > Meta: paste the ID.
3. Events Manager > pixel > Settings > Conversions API > generate the access token. The user pastes it in Tassyir themself. If it errors: verify the business email, then the developers.facebook.com account by email and phone.
4. Copy the test code from **Test events** into Tassyir, place a test order, confirm that **Purchase** arrives (up to 30 min).

No Purchase event, no sales campaign.

## 3. Test structure
One **Sales** campaign, catalogue off, campaign budget **$10-15/day** → one ad set (website, maximise conversions, pixel, Purchase, Algeria, 18-65, automatic placements) → **5-20 ads**.

- Start at **midnight**. Set it up earlier so review is done.
- 5 primary texts and 5 headlines, no description, button "Shop now" (اشتري).
- Link = the landing page's own address, not the product page's.
- To add creatives, duplicate at **ad** level only.
- Ignore ABO/CBO debates, CPM and CTR at the beginning.

### Through a Meta Ads connector (Opus Growth operations)
Check the connection first. If Meta is not connected, give the user the sign-in link from `connect_meta_ads`.

1. Read: `list_meta_ad_accounts`, `list_meta_pages`, `list_meta_pixels`.
2. `create_meta_campaign`: `OUTCOME_SALES`, `daily_budget` 10-15.
3. `create_meta_adset`: `OFFSITE_CONVERSIONS`, `pixel_id`, `custom_event_type: PURCHASE`, `destination_type: WEBSITE`, `countries: DZ`, ages 18-65, platforms empty (automatic), `start_time` next midnight `+0100`, no ad set budget.
4. `upload_meta_video`, then `create_meta_video_ad` with `cta_type: SHOP_NOW`. It takes one text and one headline per ad, so vary them across ads, or have the user add the 5 + 5 in Ads Manager.
5. Everything is created paused. Each write is a preview until `confirm=true`: show the preview, get the yes, then confirm.
6. Turning on is a separate step (`update_meta_campaign`, `update_meta_adset`, `update_meta_ad`) with its own yes. State daily spend in USD and DA.
7. Read back the status before saying it is live.

Operation schemas change: call `operation_help` when unsure. Budget rises through this connector are limited to +50% per change and +100% per 24 h.

## 4. Verdict after 24 h
Target = the cost per purchase from `cod_calc.py profit`.

```bash
python3 scripts/cod_calc.py decide --spend 12 --purchases 14 --target 0.7
```

| Cost vs target | Video's action |
|---|---|
| at or under | **winner**: pause, buy a small stock, turn the *same* campaign back on |
| up to 1.3× | one more day |
| 1.3-2× | the video gives no rule. **[added]** one more day only if creatives or price can be improved, else stop |
| 2-3× and above | stop, next product |

**[added]** Few purchases make the cost unstable: under about 5, treat the verdict as provisional. If an ad has spent 3× the target with no purchase, recommend stopping it.

When it fails, look for the zero: clicks but no orders = page, price or offer; no clicks = creative; orders but poor confirmation = price, targeting or calling too late; no purchases recorded while Tassyir shows orders = pixel.

## 5. Scaling
- Burned product: do not raise the budget; **add another product**. Leave a stable campaign alone.
- Wide margin only: +20% every 24 h while cost holds. If cost climbs, cut 30%.
- Brands can start at $20-100/day.
- Watch spend, purchases, cost per purchase. Optionally CPM, CTR, CPC.

## 6. Daily routine
`meta_insights_query` or `meta_campaign_insights` by ad for yesterday and the last 7 days, then Tassyir delivered orders for the same ads. Rank by **cost per delivered order**. The latest 1-3 days are incomplete. Report: keep / pause / watch, with the number that decides, and wait for the yes.
