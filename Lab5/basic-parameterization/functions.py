def is_even(n):
    return n % 2 == 0

def factorial(n):
    if n < 0:
        raise ValueError("Negative not allowed")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def apply_discount(price, percent):
    if percent < 0 or percent > 100:
        raise ValueError("Percent must be 0-100")
    return price * (1 - percent / 100)

def is_valid_login(username, password):
    return bool(username) and bool(password)
