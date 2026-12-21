def multiplication(no1,no2):
    result = 0
    result = no1 * no2
    return result

def main():

    value1 = int(input("enter a first no:"))
    value2 = int(input("enter a second no:"))

    result = multiplication( value1, value2 )

    print("multiplication is :",result)

if __name__ == "__main__":
    main()