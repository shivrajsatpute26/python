def reverse(no):
    for i in range(no, 0  , -1):
        print(i, end = None)

def main():
    value = int(input("enter the no:"))
    reverse(value)

if __name__ == "__main__":
    main()