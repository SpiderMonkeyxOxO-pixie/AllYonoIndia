"""
Data source for generate-static-games.py — the manual, Strapi-free workflow for
adding new All Yono game pages. Add one dict per new game below, run the
generator, review `git diff`, then commit/push as usual.

Each dict:
    name          Display name, e.g. "Win Rummy"
    slug          URL slug, e.g. "win-rummy" -> /all-yono-games/win-rummy/
    category      One of: slots, rummy, arcade, casual, card-games, sports
    description   One or two sentences shown on the game page
    statuses      List of (pill_class, label) tuples shown as status pills.
                  Common combinations already used on the site:
                    [("new", "NEW"), ("active", "DL: Available")]
                    [("active", "Active"), ("active", "DL: Available")]
                  Pill classes in use: new, active, checking, waiting
    promo_status  Text shown next to "Promo Code:", e.g. "Checking" or "Active"
    updated       ISO date the listing was last checked, e.g. "2026-08-02"
    img           Path to the game's icon, e.g. "/assets/images/games/win-rummy.webp"
    download_url  Outbound APK/download link

This does NOT touch all-yono-games/index.html (the listing grid) or the
rummy/arcade category pages — add the new game's card to those by hand, the
same way blog posts get added to blog/index.html one card at a time.
"""

NEW_GAMES = [
    {
        "name": "Cash Rummy",
        "slug": "cash-rummy",
        "category": "rummy",
        "description": "Cash Rummy launched 5 November 2026 as a ten-game real-money platform built around its namesake card game, bundling Rummy and Poker alongside eight chance-based modes including Ludo, Crash, Andar Bahar, Wingo Lottery, 7 Up Down, Dragon &amp; Tiger, Jhandi Munda, and Roulette. The operator's own listing states a &#8377;50&ndash;500 welcome bonus and a &#8377;100 minimum withdrawal, neither of which All Yono India has independently verified.",
        "statuses": [("new", "NEW"), ("active", "DL: Available")],
        "promo_status": "Checking",
        "updated": "2026-11-05",
        "img": "/assets/images/games/cash-rummy.png",
        "download_url": "/go/cash-rummy",
        "download_domain": "cashrummy99.com",
    },
    {
        "name": "123Rummy",
        "slug": "123rummy",
        "category": "rummy",
        "description": "123Rummy launched 16 November 2026 as the newest rummy-category app on the All Yono network, distributed as a direct APK from its own site rather than through Google Play. No promo code or welcome bonus amount has been confirmed for it yet, and a full hands-on review of the app is still pending.",
        "statuses": [("new", "NEW"), ("active", "DL: Available")],
        "promo_status": "Checking",
        "updated": "2026-11-16",
        "img": "/assets/images/games/123rummy.png",
        "download_url": "/go/123-rummy",
        "download_domain": "123rummy2.com",
    },
    {
        "name": "Rush Gala",
        "slug": "rush-gala",
        "category": "slots",
        "description": "Rush Gala launched 23 November 2026 as a multi-game casino-style platform rather than a single card title, bundling Slots, Fishing, Fly, and Roulette into one 33.4 MB APK. A &#8377;50&ndash;500 signup bonus, a &#8377;50&ndash;100 minimum deposit, and a &#8377;100 minimum withdrawal appear on the platform's own listing, but none of those figures have been independently tested on our end yet.",
        "statuses": [("new", "NEW"), ("active", "DL: Available")],
        "promo_status": "Checking",
        "updated": "2026-11-23",
        "img": "/assets/images/games/rush-gala.png",
        "download_url": "/go/rush-gala",
        "download_domain": "rushgala.club",
    },
    {
        "name": "Spin Dost",
        "slug": "spin-dost",
        "category": "arcade",
        "description": "Spin Dost launched 1 December 2026 with a working download link, but its exact game format hasn't been confirmed yet &mdash; the name alone doesn't settle whether \"Spin\" points to a slots-style mechanic or is simply a brand name. App size, welcome bonus, and deposit or withdrawal minimums are all still pending independent review.",
        "statuses": [("new", "NEW"), ("active", "DL: Available")],
        "promo_status": "Checking",
        "updated": "2026-12-01",
        "img": "/assets/images/games/spin-dost.png",
        "download_url": "/go/spindost",
        "download_domain": "spindostagentagent.com",
    },
    {
        "name": "KKK Rummy",
        "slug": "kkk-rummy",
        "category": "rummy",
        "description": "KKK Rummy went live at 8:00 AM IST on 21 December 2026. It sits in the Rummy category because of its name, yet its icon shows slot reels and its download page is branded Saga Slots (the operator confirmed the link), and nobody has confirmed which games it actually carries. The operator, bonus, promo code, deposit and withdrawal minimums, app size and any Play Store listing are all unconfirmed too.",
        "statuses": [("new", "NEW"), ("active", "DL: Available")],
        "promo_status": "Checking",
        "updated": "2026-12-21",
        "img": "/assets/images/games/kkk-rummy.png",
        "download_url": "/go/saga-slots",
        "download_domain": "sagaslots22.com",
    },
]
