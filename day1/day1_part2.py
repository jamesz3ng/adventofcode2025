if __name__ == "__main__":
    files_path = "day_1_input.txt"

    dial = 50
    counter = 0
    prev_dial = 1
    with open(files_path, "r") as file:
        for line in file:
            line = line.strip()
            direction = line[0]

            # input value cleaning - 100 is a full revolution i.e if we get 432 we can just take 32
            # print(len(line[1::]), line[1::])
            if len(line[1::]) == 3:
                value = int(line[2::])
                counter += int(line[1])
            else:
                value = int(line[1::])

            if direction == "L":
                dial -= value
                # 0
                # L5
                # 0 - 5 == -95 which will trigger the counter += 1
                if dial < 0:
                    dial += 100
                    if prev_dial > 0:
                        counter += 1
                elif dial == 0:
                    counter += 1
                print(f"Dial direction {direction} - value {dial} ")
                print(f"counter = {counter}")
                prev_dial = dial
            elif direction == "R":
                dial += value
                if dial >= 100:
                    dial -= 100
                    if dial != 0:
                        counter += 1
                if dial == 0:
                    counter += 1
                print(f"Dial direction {direction} - value {dial} ")
                print(f"counter = {counter}")
                prev_dial = dial

    print("end")
    print(f"counter = {counter}")
