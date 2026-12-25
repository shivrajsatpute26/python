def binary(no):
    result = ""

    while no > 0:
        digit = no % 2
        result = str(digit) + result
        no = no // 2

    print("Binary equivalent:", result)


def main():
    value = int(input("Enter a number: "))
    binary(value)


if __name__ == "__main__":
    main()