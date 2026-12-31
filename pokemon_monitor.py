import os
import re
import requests
from bs4 import BeautifulSoup

DISCORD_WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]

PRODUCTS = [
    # ==========================================
    # 1. POKÉMON TCG: 30TH CELEBRATION
    # ==========================================
    {
        "name": "30th Celebration Elite Trainer Box (Target)",
        "url": "https://www.target.com/p/pok-233-mon-trading-card-game-30th-celebration-elite-trainer-box/-/A-1010892076",
        "min_price": 45.00,
        "max_price": 80.00,
    },
    {
        "name": "30th Celebration Booster Bundle (Target)",
        "url": "https://www.target.com/p/pok-233-mon-trading-card-game-30th-celebration-booster-bundle-box/-/A-1011407490",
        "min_price": 24.00,
        "max_price": 50.00,
    },
    {
        "name": "30th Celebration UPC - Night (Target)",
        "url": "https://www.target.com/p/pok-233-mon-trading-card-game-30th-celebration-ultra-premium-collection-night/-/A-1012850572",
        "min_price": 190.00,
        "max_price": 270.00,
    },
    {
        "name": "30th Celebration Elite Trainer Box (Best Buy)",
        "url": "https://www.bestbuy.com/product/pokemon-pokemon-tcg-30th-celebration-elite-trainer-box/JJG2TL38W2",
        "min_price": 45.00,
        "max_price": 80.00,
    },
    {
        "name": "30th Celebration Booster Bundle (Best Buy)",
        "url": "https://www.bestbuy.com/product/pokemon-trading-card-game-30th-celebration-booster-bundle/JJG2TL8X2V",
        "min_price": 24.00,
        "max_price": 50.00,
    },
    {
        "name": "30th Celebration UPC - Day or Night (Best Buy)",
        "url": "https://www.bestbuy.com/product/pokemon-trading-card-game-30th-celebration-day-or-night-ultra-premium-collection/6685563",
        "min_price": 190.00,
        "max_price": 270.00,
    },
    {
        "name": "30th Celebration Elite Trainer Box (GameStop)",
        "url": "https://www.gamestop.com/toys-games/trading-cards/products/pokemon-trading-card-game-30th-celebration-elite-trainer-box/20036324.html",
        "min_price": 45.00,
        "max_price": 110.00,
    },
    {
        "name": "30th Celebration Booster Bundle (GameStop)",
        "url": "https://www.gamestop.com/toys-games/trading-cards/products/pokemon-trading-card-game-30th-celebration-booster-bundle/20036326.html",
        "min_price": 24.00,
        "max_price": 110.00,
    },
    {
        "name": "30th Celebration Ultra-Premium Collection (GameStop)",
        "url": "https://www.gamestop.com/toys-games/trading-cards/products/pokemon-trading-card-game-30th-celebration-ultra-premium-collection-styles-may-vary/20036364.html",
        "min_price": 190.00,
        "max_price": 415.00,
    },
    {
        "name": "30th Celebration Elite Trainer Box (Walmart)",
        "url": "https://www.walmart.com/ip/Pokemon-TCG-30th-Celebration-Elite-Trainer-Box/20640569221",
        "min_price": 45.00,
        "max_price": 80.00,
    },

    # ==========================================
    # 2. MEGA EVOLUTION: ASCENDED HEROES
    # ==========================================
    {
        "name": "Ascended Heroes Elite Trainer Box (Target)",
        "url": "https://www.target.com/p/2025-pok-me-2-5-elite-trainer-box/-/A-95082118",
        "min_price": 45.00,
        "max_price": 70.00,
    },
    {
        "name": "Ascended Heroes Elite Trainer Box (Best Buy)",
        "url": "https://www.bestbuy.com/product/pokemon-trading-card-game-mega-evolution-ascended-heroes-elite-trainer-box/JJG2TLXSFV/sku/6665449",
        "min_price": 45.00,
        "max_price": 70.00,
    },
    {
        "name": "Ascended Heroes Booster Bundle (Best Buy)",
        "url": "https://www.bestbuy.com/product/pokemon-trading-card-game-mega-evolution-ascended-heroes-booster-bundle/JJG2TL3JP8/sku/12601018",
        "min_price": 24.00,
        "max_price": 40.00,
    },
    {
        "name": "Ascended Heroes Elite Trainer Box (GameStop)",
        "url": "https://www.gamestop.com/toys-games/trading-cards/products/pokemon-trading-card-game-ascended-heroes-elite-trainer-box/20030564.html",
        "min_price": 45.00,
        "max_price": 130.00,
    },

    # ==========================================
    # 3. SCARLET & VIOLET: DESTINED RIVALS
    # ==========================================
    {
        "name": "Destined Rivals Elite Trainer Box (Target)",
        "url": "https://www.target.com/p/pok-mon-destined-rivals-elite-trainer-box-tcg-official-expansion-pack/-/A-1012899197",
        "min_price": 45.00,
        "max_price": 70.00,
    },
    {
        "name": "Destined Rivals Booster Bundle (Target)",
        "url": "https://www.target.com/p/pok-233-mon-trading-card-game-scarlet-38-violet-8212-destined-rivals-booster-bundle/-/A-94300067",
        "min_price": 24.00,
        "max_price": 40.00,
    },
    {
        "name": "Destined Rivals Elite Trainer Box (Best Buy)",
        "url": "https://www.bestbuy.com/product/pokemon-trading-card-game-scarlet-violet-destined-rivals-elite-trainer-box/JJG2TL83ZH",
        "min_price": 45.00,
        "max_price": 70.00,
    },
    {
        "name": "Destined Rivals 6-Pack Booster Bundle (Best Buy)",
        "url": "https://www.bestbuy.com/product/pokemon-trading-card-game-scarlet-violet-destined-rivals-6pk-booster-bundle/6624828",
        "min_price": 24.00,
        "max_price": 40.00,
    },
    {
        "name": "Destined Rivals Booster Bundle (GameStop)",
        "url": "https://www.gamestop.com/toys-games/trading-cards/products/pokemon-trading-card-game-destined-rivals-booster-bundle/20021585.html",
        "min_price": 24.00,
        "max_price": 80.00,
    },

    # ==========================================
    # 4. WALMART & AMAZON FILTERED SEARCH LINKS
    # ==========================================
    {
        "name": "Walmart Sold-by-Walmart 30th Celebration Search",
        "url": "https://www.walmart.com/search?q=pokemon+30th+celebration+elite+trainer+box&facet=retailer_type%3AWalmart",
        "min_price": 45.00,
        "max_price": 80.00,
    },
    {
        "name": "Walmart Sold-by-Walmart Ascended Heroes Search",
        "url": "https://www.walmart.com/search?q=pokemon+ascended+heroes+elite+trainer+box&facet=retailer_type%3AWalmart",
        "min_price": 45.00,
        "max_price": 70.00,
    },
    {
        "name": "Walmart Sold-by-Walmart Destined Rivals Search",
        "url": "https://www.walmart.com/search?q=pokemon+destined+rivals+elite+trainer+box&facet=retailer_type%3AWalmart",
        "min_price": 45.00,
        "max_price": 70.00,
    },
    {
        "name": "Amazon Sold-by-Amazon Pokemon TCG Search",
        "url": "https://www.amazon.com/s?k=pokemon+tcg+elite+trainer+box&rh=p_6%3AATVPDKIKX0DER",
        "min_price": 45.00,
        "max_price": 80.00,
    },
]

import json
from datetime import datetime, timezone

STATE_FILE = "state.json"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    return {}


def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def send_discord_alert(product, matched_price=None):
    min_p = product["min_price"]
    max_p = product["max_price"]
    price_text = (
        f"**Detected Price:** ${matched_price:.2f} (Target: ${min_p:.2f}–${max_p:.2f})\n"
        if matched_price is not None
        else f"**Target Range:** ${min_p:.2f}–${max_p:.2f}\n"
    )
    payload = {
        "content": "@everyone Pokémon Restock Alert!",
        "embeds": [
            {
                "title": f"IN STOCK: {product['name']}",
                "url": product["url"],
                "description": f"{price_text}[Click here to buy]({product['url']})",
                "color": 3066993,
            }
        ],
    }
    response = requests.post(DISCORD_WEBHOOK_URL, json=payload, timeout=10)
    print(f"[DISCORD] Status {response.status_code} for {product['name']}")


def check_stock(product):
    try:
        res = requests.get(product["url"], headers=HEADERS, timeout=15)
        if res.status_code != 200:
            print(f"[WARN] {product['name']} returned HTTP {res.status_code}")
            return False, None

        soup = BeautifulSoup(res.text, "html.parser")
        page_text = soup.get_text(" ", strip=True).lower()

        # Check the FULL page for out-of-stock signals (not just the first 2,000 chars)
        out_of_stock_phrases = [
            "out of stock",
            "sold out",
            "currently unavailable",
            "coming soon",
            "notify me",
            "not available",
            "temporarily out of stock",
        ]
        # Skip if any strong out-of-stock text appears near the main product area
        if any(p in page_text[:6000] for p in out_of_stock_phrases):
            return False, None

        # Only look at actual <button> elements so random links/ads don't trigger it
        button_texts = " ".join(b.get_text(" ", strip=True).lower() for b in soup.find_all("button"))
        in_stock_phrases = ["add to cart", "add to bag", "buy now", "pre-order"]
        is_in_stock = any(p in button_texts for p in in_stock_phrases)

        if not is_in_stock:
            return False, None

        # Extract dollar prices and check your min/max window
        raw_prices = re.findall(r"\$(\d[\d,]*\.\d{2})", page_text)
        prices = [float(p.replace(",", "")) for p in raw_prices]
        min_p, max_p = product["min_price"], product["max_price"]

        if prices:
            in_range_prices = [p for p in prices if min_p <= p <= max_p]
            if not in_range_prices:
                return False, None
            return True, min(in_range_prices)

        return False, None  # Require a valid in-range price before alerting

    except Exception as e:
        print(f"[ERROR] {product['name']}: {e}")
        return False, None


def main():
    state = load_state()

    for product in PRODUCTS:
        url = product["url"]
        was_in_stock = state.get(url, {}).get("in_stock", False)
        is_in_stock, price = check_stock(product)

        if is_in_stock and not was_in_stock:
            # Transitioned Out of Stock -> In Stock: PING ONCE!
            send_discord_alert(product, price)
            state[url] = {"in_stock": True, "price": price, "updated": datetime.now(timezone.utc).isoformat()}
        elif not is_in_stock and was_in_stock:
            # Reset silently when it sells out again so the NEXT restock pings you
            print(f"[SOLD OUT] {product['name']} (resetting state)")
            state[url] = {"in_stock": False, "updated": datetime.now(timezone.utc).isoformat()}
        else:
            print(f"[NO CHANGE] {product['name']} (in_stock={is_in_stock})")

    save_state(state)


if __name__ == "__main__":
    main()