result = []

def divider(a, b):
    if a < b:
        raise ValueError("a меньше b")
    if b > 100:
        raise IndexError("b больше 100")
    return a / b

data = {10: 2, 2: 5, "123": 4, 18: 0, 8: 4}  

for key in data:
    try:
        res = divider(key, data[key])
        result.append(res)
    except ZeroDivisionError as e:
        print("ZeroDivisionError:", e)
    except ValueError as e:
        print("ValueError:", e)
    except IndexError as e:
        print("IndexError:", e)
    except TypeError as e:
        print("TypeError:", e)
    except Exception as e:
        print("Другое исключение:", e)

print("Результат:", result)