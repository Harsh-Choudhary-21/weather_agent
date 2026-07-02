from random import uniform
from typing import Dict, List


class PolymarketService:
    def fetch_market_prices(self, cities: List[str]) -> List[Dict[str, object]]:
        """Fetch current market prices for cities. Replace with live Polymarket logic later."""
        markets = []
        for city in cities:
            price = round(uniform(0.15, 0.85), 4)
            markets.append(
                {
                    "city": city,
                    "market_id": f"polymarket-{city.lower().replace(' ', '-')}",
                    "market_name": f"Rain in {city} Tomorrow",
                    "price": price,
                    "volume": round(uniform(1000, 5000), 2),
                    "outcome": "rain",
                    "source": "mock_polymarket",
                }
            )
        return markets
