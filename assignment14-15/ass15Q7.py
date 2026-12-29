string = lambda str : len(str) > 5
def main():
    data = ["happy","sad","marvellous"]
    print("input data:",data)

    fdata = list(filter(string,data))
    print("filtered data",fdata)

if __name__ == "__main__":
    main()


