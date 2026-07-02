import sqlite3
from pathlib import Path

import streamlit as st
from config import PAPER_TRADE_DB


DB_PATH = Path(PAPER_TRADE_DB)


def load_trades() -> list[dict]:
    if not DB_PATH.exists():
        return []

    with sqlite3.connect(DB_PATH) as connection:
        cursor = connection.execute("SELECT * FROM trades ORDER BY timestamp DESC")
        rows = cursor.fetchall()
        columns = [column[0] for column in cursor.description]

    return [dict(zip(columns, row)) for row in rows]


def main() -> None:
    st.set_page_config(page_title="Weather Prediction Market Dashboard", layout="wide")
    st.title("Weather Prediction Market Dashboard")

    trades = load_trades()
    active_positions = [trade for trade in trades if trade["status"] == "open"]
    closed_positions = [trade for trade in trades if trade["status"] != "open"]

    st.header("Active Positions")
    st.write(active_positions or "No active positions yet.")

    st.header("Trade History")
    st.write(closed_positions or trades or "No trades recorded yet.")

    if trades:
        total_pnl = sum((trade.get("expected_value", 0) * trade.get("position_size", 0)) for trade in trades)
        st.metric("Estimated PnL", f"{total_pnl:.2f}")
        st.metric("Trades", len(trades))

        st.subheader("Trade Details")
        st.dataframe(trades)

    st.sidebar.header("Quick Links")
    st.sidebar.write("Run `python main.py` to generate or refresh trades.")


if __name__ == "__main__":
    main()
