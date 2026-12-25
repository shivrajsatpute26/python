def check_perfect(no):
    sum = 0

    for i in range(1, no):
        if no % i == 0:
            sum = sum + i

    if sum == no:
        print("Perfect Number")
    else:
        print("Not Perfect Number")


def main():
    value = int(input("Enter a number: "))
    check_perfect(value)


if __name__ == "__main__":
    main()