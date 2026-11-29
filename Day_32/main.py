import smtplib

# Create connection to your email provider
with smtplib.SMTP("smtp.gmail.com") as connection:
    # Secure the connection to your email provider
    connection.starttls()  # it encrpyts the message
    connection.login(user=my_email, password=password)
    connection.sendmail(
        from_addr=my_email,
        to_addrs=receiver_email,
        msg="Subject:Hello\n\nThis is the body of email.",
    )
