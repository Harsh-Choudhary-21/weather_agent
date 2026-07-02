from typing import Dict, List


class WeatherService:
    def fetch_weather(self, cities: List[str]) -> List[Dict[str, object]]:
        """Fetch weather data for cities. Replace the mock data with live API integration later."""
        samples = {
            "New York": {"temperature_c": 22, "condition": "scattered clouds", "forecast": "light rain"},
            "San Francisco": {"temperature_c": 16, "condition": "foggy", "forecast": "light drizzle"},
            "Miami": {"temperature_c": 29, "condition": "sunny", "forecast": "mostly clear"},
            "Chicago": {"temperature_c": 18, "condition": "thunderstorms", "forecast": "rain likely"},
            "Seattle": {"temperature_c": 14, "condition": "rain", "forecast": "steady rain"},
        }

        result = []
        for city in cities:
            data = samples.get(city, {"temperature_c": 20, "condition": "clear", "forecast": "clear skies"})
            item = {
                "city": city,
                "temperature_c": data["temperature_c"],
                "condition": data["condition"],
                "forecast": data["forecast"],
                "source": "mock_apify",
            }
            result.append(item)

        return result
