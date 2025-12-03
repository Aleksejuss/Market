import datetime as dt
from typing import Dict, List

import pandas as pd
import streamlit as st
import yfinance as yf


st.set_page_config(
    page_title="MSFT & AAPL Daily Prices",
    page_icon=":chart_with_upwards_trend:",
    layout="wide",
)


@st.cache_data(ttl=60 * 60)
def fetch_prices(tickers: List[str], period: str = "1y") -> pd.DataFrame:
    """Download adjusted close prices for the given tickers and period."""
    data = yf.download(
        tickers=tickers,
        period=period,
        interval="1d",
        auto_adjust=True,
        progress=False,
        threads=False,
    )

    if data.empty:
        return pd.DataFrame()

    # yfinance returns a multi-index when requesting multiple tickers.
    if isinstance(data.columns, pd.MultiIndex):
        prices = data["Close"].copy()
    else:
        prices = data[["Close"]].copy()
        prices.columns = tickers

    prices = prices.dropna(how="all")
    return prices


def compute_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Compute daily percent returns from price data."""
    returns = prices.pct_change().dropna() * 100
    return returns


def display_summary(prices: pd.DataFrame) -> None:
    latest_date = prices.index.max()
    if pd.isna(latest_date):
        return

    cols = st.columns(len(prices.columns))
    for idx, ticker in enumerate(prices.columns):
        latest_price = prices[ticker].iloc[-1]
        prev_price = prices[ticker].iloc[-2] if len(prices) > 1 else latest_price
        latest_return = (latest_price / prev_price - 1) * 100 if prev_price else 0
        cols[idx].metric(
            label=f"{ticker} closing price",
            value=f"${latest_price:,.2f}",
            delta=f"{latest_return:+.2f}%",
            delta_color="normal",
        )

    st.caption(f"Last updated: {latest_date.date().isoformat()}")


def main() -> None:
    st.title("Microsoft (MSFT) & Apple (AAPL) Daily Prices")
    st.write(
        "This app fetches daily adjusted closing prices for Microsoft (MSFT) and "
        "Apple (AAPL), computes daily returns, and shows the results in tables and charts."
    )

    period_options: Dict[str, str] = {
        "1 Month": "1mo",
        "3 Months": "3mo",
        "6 Months": "6mo",
        "1 Year": "1y",
        "2 Years": "2y",
        "5 Years": "5y",
    }
    selected_label = st.selectbox("Select lookback period", list(period_options.keys()), index=3)
    period = period_options[selected_label]

    with st.spinner("Fetching data..."):
        prices = fetch_prices(["MSFT", "AAPL"], period=period)

    if prices.empty:
        st.error("No data returned. Please try again later.")
        return

    returns = compute_returns(prices)

    display_summary(prices)

    price_tab, return_tab = st.tabs(["Prices", "Daily Returns (%)"])

    with price_tab:
        st.subheader("Adjusted Closing Prices")
        st.line_chart(prices)
        st.caption("Data source: Yahoo Finance via yfinance")
        st.dataframe(
            prices.tail().round(2),
            use_container_width=True,
            height=250,
        )

    with return_tab:
        st.subheader("Daily Returns (%)")
        st.line_chart(returns)
        st.dataframe(
            returns.tail().round(3),
            use_container_width=True,
            height=250,
        )

    st.markdown("---")
    st.write(
        "Built with Streamlit. Data updates may be subject to exchange delays. "
        "Returns are simple daily percent changes based on adjusted closing prices."
    )


if __name__ == "__main__":
    main()
