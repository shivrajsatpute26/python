def check_prime(no):
    count = 0
    for i in range(1, no + 1):
        if no % i == 0:
            count = count + 1

    if count == 2:
        print("prime number")
    else:
        print("not a prime number")

def main():
    value = int(input("enter the a number :"))
    check_prime(value)

if __name__ == "__main__":
    main()