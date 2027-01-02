# Tassyir: store, products, landing pages

## Connect
Merchant MCP: `https://api.tassyir.io/mcp`, HTTP, signs in with the user's own Tassyir account.
- Claude Code: the project's `.mcp.json` has it; the user runs `/mcp` > tassyir > authenticate.
- Claude app: Settings > Connectors > Add custom connector, paste the address.

Do not confuse it with `@tassyir/dev-mcp`, which is for developers building Tassyir apps.

The address and tool list come from public connector listings; the tools below were not run while writing this. Trust the live tool descriptions over this file. Begin with `whoami` and `list_stores`, and name the store before changing anything.

## Tools
**Read:** `get_analytics_overview`, `get_marketing_analytics`, `get_utm_analytics`, `get_variant_analytics`, `get_finance_summary`, `get_inventory`, `list_products`, `get_product`, `list_categories`, `list_landing_pages`, `get_design`, `get_design_guide`, `get_builder_schema`, `validate_design`, `render_preview`, `list_design_versions`, `get_store`, `list_integrations`.

**Draft/low risk:** `create_category`, `add_section`, `update_section`, `move_section`, `remove_section`, `update_theme`, `upload_image`.

**Live, needs a yes:** `create_product`, `update_product`, `set_product_active`, `adjust_inventory`, `update_store_settings`, `publish_design`, `restore_design_version`. Orders are in `orders-delivery.md`.

## Product
Arabic name, short benefit description, clean photos, price and compare-at price (a price really charged before **[added]**), variants (size; colour with an image per colour), stock. Offer tiers from `pricing.md`. Button «اطلب الآن». Save, then publish.

## Store set-up
7-day trial. The video's Starter plan: about 200 orders/month and one AI landing page (20 credits); paid by SlickPay, Dahabia or card. Check current plans. Arabic storefront, simple logo, remove the cart when there are few products, **delete the template's fake reviews**, real FAQ (delivery time, payment, exchange), test on a phone.

## Design edits
`get_design` and `get_design_guide` → change sections (stays a **draft**) → `validate_design` → `render_preview` → user sees it and says yes → `publish_design`. Ask the user to close the store builder in their browser first: an open builder can overwrite the edits. Undo with `restore_design_version`.

## Landing pages
Better than a product page when the product needs explaining.

**Limit:** the MCP can only *list* landing pages. Creating or editing the AI landing page is done in the dashboard, so prepare everything and let the user paste:

1. Angle: problem → solution → benefits → closing. Audience. Opening (pain, result or gift). Style: clean.
2. Write all texts in Darija/simple Arabic: headline, sub-headline, 3-5 benefits, how to use, offer, FAQ, button.
3. Image list: product-only photos, without text from other shops.
4. Dashboard: create the page, paste, generate, then move the **order form to position 2**.
5. Publish, open on a phone, place a test order.
6. Use **this page's** link in the ads.

Alternative without credits: build the same sections on a storefront design page through the MCP.

## Page check /100 [added]
Offer and price visible without scrolling 20; form near the top and short (name, phone, wilaya, commune) 20; same promise and price as the ad 15; real photos or video 15; trust: cash on delivery, delay, exchange 10; speed and phone layout 10; clear Arabic 10.
