def test_division():
    try:
        result = 10 / 2
    except ZeroDivisionError:
        print("Division by zero is not allowed.")
    finally:
        print("Execution completed.")
test_division()