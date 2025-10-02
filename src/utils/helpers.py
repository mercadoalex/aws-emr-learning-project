def log_message(message):
    print(f"[LOG] {message}")

def handle_error(error):
    print(f"[ERROR] {error}")

def validate_input(data, expected_type):
    if not isinstance(data, expected_type):
        handle_error(f"Invalid input: expected {expected_type}, got {type(data)}")
        return False
    return True

def format_response(response):
    return {
        "statusCode": 200,
        "body": response
    }