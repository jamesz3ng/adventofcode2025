if __name__ == "__main__":
    filepath = "day_2_input.txt"
    invalid_numbers = []

    with open(filepath, "r") as file:
        puzzle_input = file.read()
        split_input = puzzle_input.strip().split(",")

        separator = "-"

        for input in split_input:
            idx = int(input.index(separator))
            start = int(input[:idx])
            end = int(input[idx + 1 :])

            for id in range(start, end + 1):
                id = str(id)
                # components of the string can repeat between 2 - max_repetition times
                max_repetition = len(id)

                for n in range(2, max_repetition + 1):
                    # if n repetition for this string is possible
                    if len(id) % n == 0:
                        # split the string into n parts
                        increment = int(len(id) / n)
                        parts = [
                            id[i : i + increment] for i in range(0, len(id), increment)
                        ]
                    else:
                        continue

                    if parts and len(set(parts)) == 1:
                        invalid_numbers.append(int(id))
                        break

    print(sum(invalid_numbers))
