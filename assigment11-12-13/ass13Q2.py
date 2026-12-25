def area_circle(raidus):
    area = 3.14 * raidus * raidus
    print("area of circle:", area)


def main():
    raidus = float(input("enter raidus:"))
    

    area_circle(raidus)
if __name__ == "__main__":
    main()