import smtplib
import datetime as dt
import random

my_email = my_email
receiver_email = receiver_email
password = password


now = dt.datetime.now()
# print(now)
year = now.year
# print(year)
# print(type(year))
day_of_week = now.weekday()
print(type(day_of_week))
if day_of_week == 6:
    with open(
        "/Users/selinsevim/Documents/100_days_of_code/Day_32/quotes.txt", "r"
    ) as quotes:
        content = quotes.readlines()
        # print(type(content))
        random_quote_selection = random.choice(content)
        print(random_quote_selection)
        # Create connection to your email provider
        with smtplib.SMTP("smtp.gmail.com") as connection:
            # Secure the connection to your email provider
            connection.starttls()  # it encrpyts the message
            connection.login(user=my_email, password=password)
            connection.sendmail(
                from_addr=my_email,
                to_addrs=receiver_email,
                msg=f"Subject:Hello\n\n{random_quote_selection}",
            )


# create datetime object
# date_of_birth = dt.datetime(year=1993, month=9, day=13)
# print(date_of_birth)
