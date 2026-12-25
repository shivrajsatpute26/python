def arithematic(no1,no2):
    print("addition :", no1 + no2)
    print("subtraction :", no1 - no2)
    print("multiplication :", no1 * no2)

    if no2 != 0:
        print("division :", no1 / no2)
    else:
        print("division not possible")

def main():
    value1 = int(input("enter the first number :"))
    value2 = int(input("enter the second number :"))

    arithematic(value1,value2)

if __name__ == "__main__":
    main() 