import requests
import pandas as pd
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup

url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=30&interval=daily"

response = requests.get(url).json()

#print(response)

bitcoin_prices = response['prices']

#print(bitcoin_prices[0])

df = pd.DataFrame(bitcoin_prices,columns=["Timestamp","Price"])

#print(df.head())

df['Date'] = pd.to_datetime(df['Timestamp'],unit='ms')

print(df.head())

# plt.figure(figsize=(15,10))
#
# plt.plot(df['Date'],df['Price'])
#
# plt.title("Bitcoin prices Trend (Last 30 days)")
#
# plt.xlabel("Date")
#
# plt.ylabel("Price (USD)")
#
# plt.xticks(rotation=45)

#plt.show()

url_news = "https://news.google.com/rss/search?q=bitcoin"

response2 = requests.get(url_news).text

#print(response2)

soup = BeautifulSoup(response2,"xml")

news_items = soup.find_all("item")

news_data_list = []

for item in news_items:
    title = item.title.text
    date = item.pubDate.text

    news_dict = {"Title": title,"Date":date}
    news_data_list.append(news_dict)


news_df = pd.DataFrame(news_data_list)

print(news_df.head())

news_df["Date"] = pd.to_datetime(news_df["Date"], utc = True)

news_df["Date"] = news_df["Date"].dt.tz_localize(None)

print(news_df.head())

df["DateOnly"] = df["Date"].dt.date

news_df["DateOnly"] = news_df["Date"].dt.date

merged_data = pd.merge(news_df,df[["DateOnly","Price"]],on='DateOnly',how="inner")

print(merged_data[["Price","Title"]].head())


plt.figure(figsize=(12,6))

plt.plot(df['Date'],df['Price'],label="Bitcoin Price",color="blue",linewidth=2)

plt.scatter(merged_data['Date'], merged_data['Price'], color='red', label="News Event", s=50)

plt.title("Bitcoin Price vs News Events (Last 30 Days)")
plt.xlabel("Date")
plt.ylabel("Price (USD)")

plt.legend()

plt.grid(True,alpha=0.3)

plt.xticks(rotation=45)

plt.show()

merged_data['PriceChange'] = merged_data['Price'].diff()

big_drops = merged_data[merged_data['PriceChange'] < -2000]

print("\n--- NEWS DURING BIG DROPS ---")
print(big_drops[['Date', 'Title', 'PriceChange']])
