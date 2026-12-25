def sum_digits(no):
    sum = 0

    while no > 0:
        digit = no % 10
        sum = sum + digit
        no = no // 10

    print("sum of digits :", sum)

def main():
    value = int (input ("enter a number :"))
    sum_digits(value)
    
if __name__ =="__main__":
    main()