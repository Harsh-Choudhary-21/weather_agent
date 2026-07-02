from typing import List, Dict

from services.polymarket_service import PolymarketService


class MarketTool:
    def __init__(self) -> None:
        self.service = PolymarketService()

    def run(self, cities: List[str]) -> List[Dict[str, object]]:
        """Return structured market tool output for the requested cities."""
        return self.service.fetch_market_prices(cities)
