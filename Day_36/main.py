import os
import requests
from datetime import date
from datetime import timedelta
import requests_cache

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

session = requests_cache.CachedSession(
    "stock_cache", expire_after=3600  # Cache responses for 1 hour
)

STOCK_API = os.environ.get("STOCK_API")

stock_parameters = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK,
    "apikey": STOCK_API,
}

stock = session.get(url="https://www.alphavantage.co/query?", params=stock_parameters)
# stock = requests.get(url="https://www.alphavantage.co/query?", params=stock_parameters)
stock.raise_for_status()
stock_data = stock.json()

if stock.from_cache:
    print("Using cached data!")
else:
    print("Making a new API request!")


today = date.today()
print("Today is: ", today)

# Yesterday date
yesterday = today - timedelta(days=1)
print("Yesterday was: ", yesterday)

# print(stock_data["Time Series (Daily)"][str(yesterday)]["4. close"])

# The day before yesterday
day_before_yesterday = today - timedelta(days=2)
print("The day before Yesterday was: ", day_before_yesterday)
# print(stock_data["Time Series (Daily)"][str(day_before_yesterday)]["4. close"])

# Get the stock prices
difference = abs(
    float(stock_data["Time Series (Daily)"][str(yesterday)]["4. close"])
    - float(stock_data["Time Series (Daily)"][str(day_before_yesterday)]["4. close"])
)

print(difference)

if difference >= 5:
    print("Get News")

## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME.

## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number.


# Optional: Format the SMS message like this:
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""
