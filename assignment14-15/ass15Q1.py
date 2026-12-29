square = lambda no : no * no

def main():
    data = [10,20,30,40,50]

    print("input data",data)

    mdata = list(map(square,data))

    print("data after map :",mdata)

if __name__ == "__main__":
    main()