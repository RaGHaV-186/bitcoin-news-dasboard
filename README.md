# Bitcoin Price & News Dashboard 📈

## Overview
This project is an end-to-end data pipeline that visualizes the relationship between **Bitcoin price volatility** and **global news headlines**. 

It automatically fetches real-time historical data from the CoinGecko API, scrapes relevant news stories from Google News using an RSS feed, and plots them on a unified time-series graph. This tool helps analysts see *why* price drops occurred by correlating them with specific news events.

## Features
* **Automated Data Extraction:** Fetches 30 days of daily Bitcoin prices via the CoinGecko API.
* **Web Scraping:** Scrapes, parses, and cleans news headlines from the Google News RSS feed using `BeautifulSoup`.
* **Time-Series Cleaning:** Converts complex Unix timestamps (API) and RFC text dates (RSS) into a unified format for accurate merging.
* **Correlation Analysis:** Merges two distinct datasets to pinpoint exactly which news stories coincided with price movements.
* **Visualization:** Generates a Matplotlib dashboard with price trends and event markers.

## Tech Stack
* **Python 3.x**
* **Requests:** HTTP requests for API and RSS data.
* **Pandas:** Data manipulation, cleaning, and merging.
* **BeautifulSoup4 (bs4):** XML parsing for the news feed.
* **Matplotlib:** Data visualization and plotting.

## How to Run
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/bitcoin-news-dashboard.git](https://github.com/YOUR_USERNAME/bitcoin-news-dashboard.git)
    ```
2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the dashboard:**
    ```bash
    python main.py
    ```

## Sample Output
The script generates a dashboard window showing:
* **Blue Line:** Bitcoin price trend over the last 30 days.
* **Red Dots:** News articles published on specific dates.
* **Console Output:** A list of major news headlines that occurred during significant price drops (e.g., drops > $1,000).

---
*Created as part of a Data Science portfolio project.*
