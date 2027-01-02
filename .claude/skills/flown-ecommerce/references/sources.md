# Sources and how to read them

Checked on 2 January 2027. Follower counts, prices and tool names change, so re-check before relying on one.

## Physical markets (video)
- **El Eulma** (Sétif): streets grouped by category.
- **Belfort** (El Harrach, Algiers).
- **Aïn Oulmene**: car parts (the place name comes from unclear captions, so confirm it).
- **[added]** El Hamiz (Algiers), listed by DjoumlaDZ for electronics and appliances.

## Telegram
The video recommends Telegram wholesale groups but **names none**, and says prices there are 50-200 DA above the market. The channels below were found separately; being listed is not a recommendation.

**Profile read on the check date, recent posts:**

| Channel | What | Subscribers | Last post |
|---|---|---|---|
| @easyshop_eleulma | general, El Eulma | 49,975 | 1 Jan 2027 |
| @eulmiz | general, import | 18,380 | 31 Dec 2026 |
| @zsaccessoires16 | phone accessories | 4,516 | 31 Dec 2026 |
| @rtbelfort | phone accessories, Belfort | 3,605 | 27 Dec 2026 |
| @joumlajoulma | general, El Eulma | 3,152 | 2 Jan 2027 |
| @ghanougros | health and beauty | 2,806 | 10 Nov 2026 |
| @eulmastor | e-commerce products | 2,598 | 1 Jan 2027 |

**Quiet, useful only as an archive:** @Eulma_AZ (last product post Feb 2026), @eulma_gros19 (last post July 2025).

**From the public directory, not opened yet:** @eleulmashop213, @lbi3bjamla, @topjemlaa, @jomlabenali, @eleulmagrow (general); @ziyadelectronic, @MDLGROS16, @thephonehoseeleulma, @HTbelfortdz (phone); @cosmetiquegroskhaled, @hamzacosmy, @cosgrosdz08 (beauty); @topcadeaudz (decor, gifts); @Titosmenages (household); @codinaf19 (children); @plaquieleulma (jewellery). The directory also holds Moroccan channels, so check the country.

Directories for more: `https://ilyesderradji.com/en/telegram_channels` (about 195 Algerian channels by category) and `https://www.djoumladz.com` (search by name **or photo** over 600+ channels, free tier of 20 text and 5 photo searches/day by its own page).

### Reading channels
- **Public channel, with Firecrawl:** `alexandria_library_read` with provider `t-me`: `posts/channel` (size, last post), `posts/posts` (`channel`, `limit`, `since`), `posts/search` (`channel`, `query`). Without it, scrape `https://t.me/s/<channel>`.
- **Private group:** cannot be read from outside. Ask the user to export the chat (Telegram Desktop > ⋮ > Export chat history) or paste the posts. Do not ask for their Telegram login code.
- Prices in posts are usually in alf: "105 الف" = 1,050 DA. Many posts show the price only in a photo or give none: write "price not shown" and prepare a message for the user to send.

Message to a wholesaler: «السلام عليكم، شحال سومة الجملة تاع هذا المنتج؟ شحال أقل كمية؟ متوفر دوك؟ والتوصيل لولايتي شحال؟»

Before paying one **[added]**: ask for a live video of the stock, prefer cash on delivery or pickup for the first order, start with the minimum quantity. Never send the full amount ahead to an unknown channel.

## Online research with Firecrawl
Run through `alexandria_library_read`; read a contract first with `alexandria_library_search` if a call fails. Calls cost the user credits, so start small.

| Need | Provider / capability | Main options |
|---|---|---|
| Marketplace listings | `anyapi` / `facebook/marketplace` | `query`, `lat`, `lng`, `dateListed`, `max_items` |
| One listing | `anyapi` / `facebook/marketplace-item` | `url` |
| Active ads by keyword | `adyntel` / `meta-ads/library/search` | `keyword`, `country_code: DZ` |
| What a video ad says | `anyapi` / `facebook/ad-transcript` | `id` or `url` |
| Likes, comments, shares of a post | `scrapecreators` / `facebook/post` | `url` |
| TikTok search | `scrapecreators` / `tiktok/search-videos` | `query`, `region: DZ`, `trim: true` |
| One TikTok | `scrapecreators` / `tiktok/video` | `url`, `trim: true` |

Coordinates: Algiers 36.7538, 3.0588; Sétif 36.1911, 5.4137; Oran 35.6971, -0.6308.

Notes:
- Ad search returns very large results. Save them and extract page name, start date, link, text, video with `jq`.
- Marketplace matches loosely and carries fake prices (0, 12, 222 DA). Filter by title and a sensible price.
- TikTok order and dates are not reliable, so sort yourself by `collect_count` (saves) + `share_count`.
- The Ad Library does not show likes or sales. A long-running ad is a good sign, not proof.

Manual fallback: `facebook.com/ads/library` with country Algeria, Facebook Marketplace, TikTok search by photo.
