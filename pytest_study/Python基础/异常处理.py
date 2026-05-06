try:
    print(1/0)
except ZeroDivisionError as e:
    print(e)
    raise ZeroDivisionError("除数不能为0")