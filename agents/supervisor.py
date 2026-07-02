from typing import Any, Dict, List

from config import CITIES
from tools.market_tool import MarketTool
from tools.prediction_tool import PredictionTool
from tools.risk_tool import RiskTool
from tools.trade_tool import TradeTool
from tools.weather_tool import WeatherTool


class Supervisor:
    def __init__(self) -> None:
        self.weather_tool = WeatherTool()
        self.market_tool = MarketTool()
        self.prediction_tool = PredictionTool()
        self.risk_tool = RiskTool()
        self.trade_tool = TradeTool()

    def handle_request(self, user_request: str, cities: List[str] = None) -> Dict[str, Any]:
        cities = cities or CITIES

        weather_output = self.weather_tool.run(cities)
        market_output = self.market_tool.run(cities)
        prediction_output = self.prediction_tool.run(weather_output, market_output)
        risk_output = self.risk_tool.run(prediction_output, market_output)
        trade_output = self.trade_tool.execute_trades(risk_output)

        response = {
            "user_request": user_request,
            "cities": cities,
            "weather": weather_output,
            "markets": market_output,
            "predictions": prediction_output,
            "risk": risk_output,
            "paper_trades": trade_output,
        }

        return response
