import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from config import PAPER_TRADE_DB


class TradeTool:
    def __init__(self) -> None:
        self.db_path = Path(PAPER_TRADE_DB)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._ensure_schema()

    def _ensure_schema(self) -> None:
        with sqlite3.connect(self.db_path) as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS trades (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    city TEXT,
                    market_id TEXT,
                    price REAL,
                    probability REAL,
                    confidence REAL,
                    kelly_fraction REAL,
                    position_size REAL,
                    expected_value REAL,
                    risk_level TEXT,
                    reason TEXT,
                    status TEXT
                )
                """
            )
            connection.commit()

    def execute_trades(self, risk_reports: List[Dict[str, object]]) -> List[Dict[str, object]]:
        executed = []
        for report in risk_reports:
            if report["risk_level"] != "high" and report["recommended_size"] >= 10:
                trade = self.record_trade(report)
                executed.append(trade)
        return executed

    def record_trade(self, report: Dict[str, object]) -> Dict[str, object]:
        record = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "city": report["city"],
            "market_id": report["market_id"],
            "price": report["price"],
            "probability": report["probability"],
            "confidence": report.get("confidence", 0.0),
            "kelly_fraction": report["kelly_fraction"],
            "position_size": report["recommended_size"],
            "expected_value": report["expected_value"],
            "risk_level": report["risk_level"],
            "reason": "Automatically opened paper trade based on risk recommendation.",
            "status": "open",
        }

        with sqlite3.connect(self.db_path) as connection:
            connection.execute(
                """
                INSERT INTO trades (
                    timestamp, city, market_id, price, probability, confidence,
                    kelly_fraction, position_size, expected_value, risk_level, reason, status
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    record["timestamp"],
                    record["city"],
                    record["market_id"],
                    record["price"],
                    record["probability"],
                    record["confidence"],
                    record["kelly_fraction"],
                    record["position_size"],
                    record["expected_value"],
                    record["risk_level"],
                    record["reason"],
                    record["status"],
                ],
            )
            connection.commit()

        return record

    def list_trades(self, status: Optional[str] = None) -> List[Dict[str, object]]:
        query = "SELECT * FROM trades"
        parameters = []
        if status:
            query += " WHERE status = ?"
            parameters.append(status)

        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.execute(query, parameters)
            rows = cursor.fetchall()
            columns = [column[0] for column in cursor.description]

        return [dict(zip(columns, row)) for row in rows]
