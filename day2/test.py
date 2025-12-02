if __name__ == "__main__":
    invalid_numbers = []
    start = 1188511880
    end = 1188511890

    for id in range(start, end + 1):
        id = str(id)
        # components of the string can repeat between 2 - max_repetition times
        max_repetition = len(id)

        for n in range(2, max_repetition + 1):
            # if n repetition for this string is possible
            if len(id) % n == 0:
                # split the string into n parts
                increment = int(len(id) / n)
                parts = [id[i : i + increment] for i in range(0, len(id), increment)]
            else:
                continue

            if parts and len(set(parts)) == 1:
                invalid_numbers.append(int(id))
                break

print(invalid_numbers)
