def to_string(func):
    def wrapper(*args):
        result = func(*args)
        return str(result)
    return wrapper
