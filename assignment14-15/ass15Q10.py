even = lambda no: (no % 2 == 0)

def main():
    data = [21,22,44,41,22]
    print("input data",data)

    fdata = list(filter(even,data))
    print("filterredd data",fdata)
    print(len(fdata))

if __name__ == "__main__":
    main()