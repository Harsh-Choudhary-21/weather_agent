from pathlib import Path

OPENROUTER_API_KEY = "<YOUR_OPENROUTER_API_KEY>"
OPENROUTER_URL = "https://openrouter.ai/v1/chat/completions"
OPENROUTER_MODEL = "nvidia/nemotron-3-super"

CITIES = [
    "New York",
    "San Francisco",
    "Miami",
    "Chicago",
    "Seattle",
]

PAPER_TRADE_DB = Path("data") / "trades.db"
MAX_DAILY_EXPOSURE = 1000.0
MAX_LOSS_PERCENT = 0.02
MIN_POSITION_SIZE = 10.0
DEFAULT_BUDGET = 2000.0
