if __name__ == "__main__":
    files_path = "day_1_input.txt"

    dial = 50
    counter = 0
    with open(files_path, "r") as file:
        for line in file:
            line = line.strip()
            direction = line[0]

            # input value cleaning - 100 is a full revolution i.e if we get 432 we can just take 32
            # print(len(line[1::]), line[1::])
            if len(line[1::]) == 3:
                value = int(line[2::])
            else:
                value = int(line[1::])

            if direction == "L":
                dial -= value
                if dial < 0:
                    dial += 100
                elif dial == 0:
                    counter += 1

            elif direction == "R":
                dial += value
                if dial >= 100:
                    dial -= 100

                if dial == 0:
                    counter += 1

    print("end")
    print(f"counter = {counter}")
