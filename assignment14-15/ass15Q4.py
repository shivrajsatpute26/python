from functools import reduce

addition = lambda a,b : a + b

def main():
    data = [1,2,3,4,5,6]
    print("input data:",data)

    rdata = reduce (addition,data)
    print("data after reduce: ",rdata)

if __name__ == "__main__":
    main()