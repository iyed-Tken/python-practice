def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            result = []
            for line in file:
                if line.strip():
                    result.append(int(line.strip()))
            return result
    except FileNotFoundError:
        return []

def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for amount in expenses:
            file.write(f"{amount}\n")
save("expenses.txt", [100, 250, 50])
print(sum(load("expenses.txt")))