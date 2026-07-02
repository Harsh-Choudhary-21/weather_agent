from dataclasses import dataclass


@dataclass
class PredictionResult:
    city: str
    market_id: str
    probability: float
    confidence: float
    reasoning: str

    def to_dict(self) -> dict:
        return {
            "city": self.city,
            "market_id": self.market_id,
            "probability": self.probability,
            "confidence": self.confidence,
            "reasoning": self.reasoning,
        }
