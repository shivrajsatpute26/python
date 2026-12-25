def area_rectangle(length,width):
    area = length * width
    print("area of rectangle:", area)


def main():
    length = float(input("enter length:"))
    width = float(input("enter width:"))

    area_rectangle(length,width)
if __name__ == "__main__":
    main()