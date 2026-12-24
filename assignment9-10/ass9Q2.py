def ChkGreater(a, b):
    if a > b:
        print("Greater number is:", a)
    elif b > a:
        print("Greater number is:", b)
    else:
        print("Both numbers are equal")

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    ChkGreater(num1, num2)

if __name__ == "__main__":
    main()