from functools import wraps

def errors_handler(func):
    """Decorator used to process the exceptions raised during the code execution."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            func(*args, **kwargs)
        except Exception as e:
            print(f"{e}")

    return wrapper        