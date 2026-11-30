##################### Extra Hard Starting Project ######################
import pandas as pd
import datetime as dt
import os, random
import smtplib

# 1. Update the birthdays.csv
birthday_df = pd.read_csv(
    "/Users/selinsevim/Documents/100_days_of_code/Day_32/birthday_challenge/birthdays.csv",
    index_col=False,
)
# 2. Check if today matches a birthday in the birthdays.csv
today = dt.datetime.today()

for index, row in birthday_df.iterrows():
    if row.day == today.day and row.month == today.month:
        print("The birtday of the person is", row["name"])
        # 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
        random_letter = random.choice(
            os.listdir(
                "/Users/selinsevim/Documents/100_days_of_code/Day_32/birthday_challenge/letter_templates"
            )
        )
        print(random_letter)
        with open(random_letter, "r") as letter:
            content = letter.read()
            content = content.replace("[NAME]", row["name"])


# 4. Send the letter generated in step 3 to that person's email address.
my_email = my_email
receiver_email = receiver_email
password = password

with smtplib.SMTP("smtp.gmail.com") as connection:
    connection.starttls()
    connection.login(user=my_email, password=password)
    connection.sendmail(
        from_addr=my_email,
        to_addrs=receiver_email,
        msg=f"Subject:Birthday\n\n{content}",
    )
