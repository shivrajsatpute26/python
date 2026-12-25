def reverse_number(no):
    reverse = 0

    while no > 0:
        digit = no % 10
        reverse = reverse * 10 + digit
        no = no // 10

    print("reverse number :", reverse)

def main():
    value = int(input("enter the number :"))
    reverse_number(value)

if __name__ == "__main__":
    main()