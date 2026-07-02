from typing import List, Dict

from models.prediction import PredictionResult


class PredictionTool:
    def run(
        self,
        weather_data: List[Dict[str, object]],
        market_data: List[Dict[str, object]],
    ) -> List[Dict[str, object]]:
        predictions = []

        market_by_city = {item["city"]: item for item in market_data}

        for weather in weather_data:
            city = weather["city"]
            market = market_by_city.get(city, {})
            forecast = weather.get("forecast", "clear")
            condition = weather.get("condition", "unknown")
            price = float(market.get("price", 0.5))

            probability = self._compute_probability(forecast, condition, price)
            confidence = self._compute_confidence(weather, market)
            reasoning = (
                f"Base forecast for {city} is '{forecast}' with current condition '{condition}'. "
                f"Market price is {price:.2f}, produced probability {probability:.2f}."
            )

            prediction = PredictionResult(
                city=city,
                market_id=market.get("market_id", "unknown"),
                probability=probability,
                confidence=confidence,
                reasoning=reasoning,
            )
            predictions.append(prediction.to_dict())

        return predictions

    def _compute_probability(self, forecast: str, condition: str, price: float) -> float:
        score = 0.5
        if "rain" in forecast.lower():
            score += 0.2
        if "storm" in condition.lower() or "rain" in condition.lower():
            score += 0.15
        if price < 0.4:
            score += 0.05
        if price > 0.7:
            score -= 0.05
        return max(0.0, min(1.0, round(score, 4)))

    def _compute_confidence(self, weather: Dict[str, object], market: Dict[str, object]) -> float:
        confidence = 0.4
        if weather.get("temperature_c") is not None:
            confidence += 0.2
        if market.get("price") is not None:
            confidence += 0.2
        if "rain" in weather.get("forecast", "").lower():
            confidence += 0.1
        return max(0.0, min(1.0, round(confidence, 4)))
