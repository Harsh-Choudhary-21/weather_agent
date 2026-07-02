from typing import List, Dict

from config import DEFAULT_BUDGET, MAX_DAILY_EXPOSURE, MIN_POSITION_SIZE
from models.kelly import calculate_expected_value, kelly_fraction, recommended_position_size


class RiskTool:
    def run(
        self,
        predictions: List[Dict[str, object]],
        market_data: List[Dict[str, object]],
    ) -> List[Dict[str, object]]:
        results = []
        market_by_city = {item["city"]: item for item in market_data}

        for prediction in predictions:
            city = prediction["city"]
            market = market_by_city.get(city, {})
            price = float(market.get("price", 0.5))
            probability = float(prediction["probability"])
            confidence = float(prediction.get("confidence", 0.0))

            expected_value = calculate_expected_value(probability, price)
            kelly = kelly_fraction(probability, price)
            size = recommended_position_size(kelly, DEFAULT_BUDGET, MAX_DAILY_EXPOSURE, MIN_POSITION_SIZE)
            risk_level = self._determine_risk_level(expected_value, kelly, size)

            results.append(
                {
                    "city": city,
                    "market_id": market.get("market_id", "unknown"),
                    "price": price,
                    "probability": probability,
                    "confidence": confidence,
                    "expected_value": round(expected_value, 4),
                    "kelly_fraction": round(kelly, 4),
                    "recommended_size": round(size, 2),
                    "risk_level": risk_level,
                }
            )

        return results

    def _determine_risk_level(self, expected_value: float, kelly: float, size: float) -> str:
        if expected_value < 0 or kelly <= 0 or size <= 0:
            return "high"
        if expected_value < 0.01 or kelly < 0.05:
            return "medium"
        return "low"
