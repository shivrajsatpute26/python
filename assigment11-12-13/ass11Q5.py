def check_palindrome(no):
    temp = no
    reverse = 0

    while no > 0:
        digit = no % 10
        reverse = reverse * 10 + digit
        no = no // 10

    if temp == reverse:
        print("palindrome  ")
    else:
        print("not palindrome")

def main():
    value = int(input("enter the number :"))
    check_palindrome(value)

if __name__ == "__main__":
    main()