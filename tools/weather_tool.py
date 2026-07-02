from typing import List, Dict

from services.weather_service import WeatherService


class WeatherTool:
    def __init__(self) -> None:
        self.service = WeatherService()

    def run(self, cities: List[str]) -> List[Dict[str, object]]:
        """Return structured weather tool output for the requested cities."""
        return self.service.fetch_weather(cities)
