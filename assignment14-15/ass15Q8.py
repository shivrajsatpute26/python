funct = lambda no : (no % 3 == 0 and no % 5 == 0)

def main():
    data = [10,9,15,30]
    print("input data",data)

    fdata = list(filter(funct,data))
    print("filtered data ",fdata)

if __name__ == "__main__":
    main()