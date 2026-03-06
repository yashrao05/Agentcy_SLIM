import datetime


def calculate(expression: str):
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {e}"


def get_time():
    return str(datetime.datetime.now())