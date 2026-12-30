import random
import smtplib
import time

def get_temperature():
    return random.randint(-10, 40)

def describe_weather():
    temp = get_temperature()
    if temp < 0:
        return "Freezing"
    elif temp < 15:
        return "Cold"
    elif temp < 25:
        return "Pleasant"
    return "Hot"

def send_email(to, subject):
    server = smtplib.SMTP("smtp.example.com")
    server.sendmail("noreply@app.com", to, subject)
    server.quit()
    return True

def notify_user(user_email):
    send_email(user_email, "Welcome!")
    return f"Notified {user_email}"

class PaymentGateway:
    def charge(self, amount):
        raise NotImplementedError("Real gateway not available in tests")

class OrderProcessor:
    def __init__(self, gateway):
        self.gateway = gateway

    def process(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        return f"Order processed: {self.gateway.charge(amount)}"

def charge_with_retry(gateway, amount, max_attempts=3):
    for attempt in range(max_attempts):
        try:
            return gateway.charge(amount)
        except ConnectionError:
            if attempt == max_attempts - 1:
                raise

def get_timestamp():
    return int(time.time())
