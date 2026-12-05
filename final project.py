
import requests

URL = "https://store.steampowered.com/api/storesearch/"

print("=" * 55)
print("             🎮 STEAM PRICE FINDER")
print("=" * 55)

game_name = input("\nWhat game are you looking for? ")

params = {
    "term": game_name,
    "cc": "ua",
    "l": "english"
}

try:
    response = requests.get(URL, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()
    games = data.get("items", [])

    if not games:
        print("\nNo games found. Try another name!")
    else:
        currency = "USD"

        for game in games:
            if game.get("price"):
                currency = game["price"]["currency"]
                break

        budget = float(input(
            f"\nWhat is your budget ({currency})? "
        ))

        print("\n" + "=" * 55)
        print("              SEARCH RESULTS")
        print("=" * 55)

        affordable = []

        for game in games:
            name = game["name"]
            price_info = game.get("price")

            if price_info:
                price = price_info["final"] / 100
                currency = price_info["currency"]

                if price <= budget:
                    affordable.append((name, price, currency))

                if price_info.get("discount_percent", 0) > 0:
                    discount = price_info["discount_percent"]
                    price_text = (
                        f"{price:.2f} {currency} "
                        f"(-{discount}%)"
                    )
                else:
                    price_text = f"{price:.2f} {currency}"

            else:
                price = None
                price_text = "Price unavailable"

            print(f"\n🎮 {name}")
            print(f"   Price: {price_text}")

            if price is not None:
                if price <= budget:
                    print("   Status: ✅ Within your budget")
                else:
                    print("   Status: ❌ Too expensive")

        print("\n" + "=" * 55)
        print("             YOUR BEST OPTIONS")
        print("=" * 55)

        affordable.sort(key=lambda x: x[1])

        if affordable:
            for name, price, currency in affordable:
                print(f"\n🎮 {name}")
                print(f"   💰 {price:.2f} {currency}")

            print("\nYou can afford these games!")
        else:
            print("\nNo games found within your budget.")

except requests.exceptions.RequestException as error:
    print("\nConnection error:", error)

except ValueError:
    print("\nPlease enter a valid budget!")