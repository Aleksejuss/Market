# MSFT & AAPL Daily Prices

A Streamlit app that downloads daily adjusted close prices for Microsoft (MSFT) and Apple (AAPL), computes simple daily percent returns, and displays both tables and charts.

## Quickstart

1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app locally:
   ```bash
   streamlit run app.py
   ```

## How it works

- Data is pulled from Yahoo Finance via the `yfinance` package.
- You can pick a lookback window (1mo, 3mo, 6mo, 1y, 2y, 5y).
- The app shows adjusted closing prices and simple daily returns (percent change) for both tickers.
- Data is cached for one hour to reduce repeated calls.

## Deploy to Streamlit Community Cloud

1. Push this project to a GitHub repository (see next section).
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**, select your repository, branch, and set **Main file path** to `app.py`.
4. Under **Python version** pick a version supported by your repo; requirements are read from `requirements.txt`.
5. Deploy. Streamlit will install the dependencies and launch the app.

## Prepare the GitHub repo

From the project root:

```bash
git init
git add .
git commit -m "Add Streamlit stock app for MSFT and AAPL"
git branch -M main
git remote add origin <YOUR_REPO_URL>
git push -u origin main
```

After pushing, the repo is ready for Streamlit Community Cloud.
