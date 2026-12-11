import os
import requests
from datetime import date
from datetime import timedelta
import requests_cache
import smtplib
import sys

sys.stdout.reconfigure(encoding="utf-8")

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

MY_EMAIL = os.environ.get("MY_EMAIL")
RECEIVER_EMAIL = os.environ.get("RECEIVER_EMAIL")
PASSWORD = os.environ.get("PASSWORD")

STOCK_API = os.environ.get("STOCK_API")
NEWS_API = os.environ.get("NEWS_API")

## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

session_stock = requests_cache.CachedSession(
    "stock_cache", expire_after=3600  # Cache responses for 1 hour
)

stock_parameters = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK,
    "apikey": STOCK_API,
}

stock = session_stock.get(
    url="https://www.alphavantage.co/query?", params=stock_parameters
)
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

## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME.

session_news = requests_cache.CachedSession(
    "news_cache", expire_after=3600  # Cache responses for 1 hour
)

news_parameters = {
    "q": COMPANY_NAME,
    "apikey": NEWS_API,
}

news = session_news.get(
    url="https://newsapi.org/v2/everything?", params=news_parameters
)

news.raise_for_status()
news_data = news.json()
first_2_articles = news_data["articles"][0:2]

## STEP 3: Use https://www.twilio.com / instead send email
# Send a seperate message with the percentage change and each article's title and description to your phone number.
if difference >= 1:
    for article in first_2_articles:
        print(article["description"])
        from email.message import EmailMessage

        msg = EmailMessage()
        msg["Subject"] = f"Stock News: {article['title']}"
        msg["From"] = MY_EMAIL
        msg["To"] = MY_EMAIL

        msg.set_content(
            f"{article['title']}\n\n{article['description']}", charset="utf-8"
        )

        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()  # it encrpyts the message
            connection.login(user=MY_EMAIL, password=PASSWORD)
            connection.send_message(msg)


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
