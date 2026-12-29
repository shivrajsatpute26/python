from functools import reduce
minimum = lambda a,b : a if a < b else b

def main():
    data = [10,20,30,5,40,21]
    print("input data",data)

    rdata = reduce(minimum , data)
    print("reduced list is",rdata)

if __name__ == "__main__":
    main()
