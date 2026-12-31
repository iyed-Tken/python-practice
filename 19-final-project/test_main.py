from main import amount, total
assert amount("abc") is None
assert amount(0) is None
assert amount(-5) is None
assert amount(250) ==250
assert total([])== 0
assert total([100, 250]) == 350
print("OK")