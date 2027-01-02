# Orders (commandes) and Ecom Delivery

## Why it decides the profit
Every unconfirmed or refused order still cost an ad. In the video's demo: 499 orders, 325 confirmed (65%), 297 delivered (91% of confirmed); $622 spent = $1.25 per order but **$2.09** per delivered by these figures (the demo screen read about $2.30). Aim for 75-80% confirmation.

## Confirmation
- Call **every** customer, as early as possible, the same day.
- Help first: answer questions, then ask «عندك أي سؤال؟» and not "confirm or cancel?", which invites a no.
- Check product, colour/size, quantity, total with delivery, wilaya and commune, home or stop desk, when they are available.
- Custom statuses: No answer 1, 2, 3. Call at different hours, then a short message.
- Agreed changes (size, offer price, delivery fee) go in the order before shipping.

Script: «السلام عليكم، معاك [المتجر]. راك طلبت [المنتج] بـ [السعر] دج. عندك أي سؤال على المنتج؟ ... التوصيل لـ [البلدية] خلال [المدة]، والدفع عند الاستلام. وقتاش تكون متوفر؟»

You cannot phone people. Prepare the call list and script, the user or their team calls, then you record the results they give you. Never mark an order confirmed because it "looks good".

## Queue through Tassyir
1. `get_order_stats`, `list_orders` (new, no answer, scheduled), `list_custom_statuses`.
2. Call list, oldest first, flagging duplicates, bad phone numbers, missing commune, customers with past returns.
3. After the calls, one summary of changes → yes → `confirm_order`, `schedule_order`, `cancel_order`, `update_order`, `add_order_comment`.
4. `list_delivery_agents`, `list_delivery_fees`, `lookup_town` for communes → list parcels (order, wilaya, home/desk, amount to collect) → yes → `dispatch_orders`.
5. Read orders back, report successes and failures separately. **Do not repeat a dispatch that timed out** before checking: it can create a second parcel.
6. Labels are printed from the dashboard.

## Follow-up, every day
`list_order_tracking` and `list_returns`. Act on **suspended / no answer / postponed** the same day: call the customer, add a comment with the new date. Then arrived-in-wilaya and out-for-delivery parcels. Weekly: return rate by product, wilaya and ad; stop or re-price the worst.

## Connect Ecom Delivery
In Ecom Delivery: dashboard > development/web section > copy **key** and **token**. In Tassyir: Delivery & shipping > carriers > Ecom Delivery > paste > connect. The user does this: the MCP has no tool for credentials. Then `list_delivery_agents` should show it. Send one real parcel first and check it appears in Ecom Delivery.

This is the normal route: Tassyir creates the parcels and follows them.

## Direct API, only without Tassyir
`scripts/ecom_delivery.py` speaks to `ecom-dz.net`. Its endpoints come from the open-source npm package `courier-dz`, **not** from official documentation, and were tested only against a local simulation. Run `check` first.

Set `ECOM_DELIVERY_TOKEN` and `ECOM_DELIVERY_KEY` as environment variables on the user's machine.

```bash
python3 scripts/ecom_delivery.py check
python3 scripts/ecom_delivery.py track TRACKING1 TRACKING2
python3 scripts/ecom_delivery.py history TRACKING1
python3 scripts/ecom_delivery.py create parcels.json            # preview only
python3 scripts/ecom_delivery.py create parcels.json --confirm  # creates
python3 scripts/ecom_delivery.py ship TRACKING1 --confirm       # ready to ship
```
Never use it for an order already dispatched from Tassyir: that makes a duplicate parcel. Delete parcel files afterwards, they hold customer data.
