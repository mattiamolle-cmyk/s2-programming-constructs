# Iterates over numbers from 2 to 5, prints each number, collects them in a list, and verifies the result.
risultati = []

for i in range(2, 6):  # I changed 5 to 6 because Python's range() is half-open: it includes the start and excludes the stop.
    print(f"this is number {i}")
    risultati.append(i)

assert risultati == [2, 3, 4, 5], f"Expected [2, 3, 4, 5], got {risultati}"
