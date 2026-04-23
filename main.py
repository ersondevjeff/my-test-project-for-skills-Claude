def add_numbers(a, b):
    return a + b

def get_user_data(id):
    # no error handling
    data = fetch_user(id)
    return data

def divide(a, b):
    return a / b  # no check for division by zero

print(add_numbers(1, 2))