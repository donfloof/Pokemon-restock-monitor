import os
import re
import requests
from bs4 import BeautifulSoup

# Loaded securely from GitHub Secrets (do NOT hardcode your URL here)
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

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}


def send_discord_alert(product, matched_price=None):
    min_p = product["min_price"]
    max_p = product["max_price"]
    price_text = (
        f"**Detected Price:** ${matched_price:.2f} (Target range: ${min_p:.2f}–${max_p:.2f})\n"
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

        out_of_stock_phrases = ["out of stock", "sold out", "currently unavailable"]
        in_stock_phrases = ["add to cart", "add to bag", "buy now"]

        is_in_stock = any(p in page_text for p in in_stock_phrases) and not any(
            p in page_text[:2000] for p in out_of_stock_phrases
        )

        if not is_in_stock:
            return False, None

        # Extract all dollar amounts on the page (e.g., $54.99, $1,200.00)
        raw_prices = re.findall(r"\$(\d[\d,]*\.\d{2})", page_text)
        prices = [float(p.replace(",", "")) for p in raw_prices]

        min_p = product["min_price"]
        max_p = product["max_price"]

        if prices:
            # Find any listed price that falls inside your [min_price, max_price] window
            in_range_prices = [p for p in prices if min_p <= p <= max_p]
            if not in_range_prices:
                print(
                    f"[SKIP PRICE] {product['name']} prices found {prices[:5]} "
                    f"are outside ${min_p:.2f}–${max_p:.2f}"
                )
                return False, None
            return True, min(in_range_prices)

        # Fallback if "Add to Cart" appeared without a parseable dollar sign
        return True, None

    except Exception as e:
        print(f"[ERROR] {product['name']}: {e}")
        return False, None


def main():
    for product in PRODUCTS:
        in_stock, price = check_stock(product)
        if in_stock:
            send_discord_alert(product, price)
        else:
            print(f"[OUT OF STOCK / SKIPPED] {product['name']}")


if __name__ == "__main__":
    main()
    # Add more items here...

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}


def send_discord_alert(product, price=None):
    price_text = f"**Price:** ${price:.2f}\n" if price else ""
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

        out_of_stock_phrases = ["out of stock", "sold out", "currently unavailable"]
        in_stock_phrases = ["add to cart", "add to bag", "buy now"]

        is_in_stock = any(p in page_text for p in in_stock_phrases) and not any(
            p in page_text[:2000] for p in out_of_stock_phrases
        )

        price_match = re.search(r"\$(\d+\.\d{2})", res.text)
        price = float(price_match.group(1)) if price_match else None

        if price is not None and price > product["max_price"]:
            print(f"[SKIP] {product['name']} is ${price:.2f} (above ${product['max_price']:.2f})")
            return False, price

        return is_in_stock, price

    except Exception as e:
        print(f"[ERROR] {product['name']}: {e}")
        return False, None


def main():
    for product in PRODUCTS:
        in_stock, price = check_stock(product)
        if in_stock:
            send_discord_alert(product, price)
        else:
            print(f"[OUT OF STOCK] {product['name']}")


if __name__ == "__main__":
    main()