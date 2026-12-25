def count_digit(no):
    count = 0
   
    while no > 0:
        no = no // 10
        count = count + 1

    print("count of digits:", count)


def main():
    value = int(input("enter the a no :"))
    count_digit(value)
if __name__ == "__main__":
    main()