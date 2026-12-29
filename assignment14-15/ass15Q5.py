from functools import reduce
maximum = lambda a,b : a if a > b else b

def main():
    data = [10,20,30,40,21]
    print("input data",data)

    rdata = reduce(maximum , data)
    print("reduced list is",rdata)
if __name__ == "__main__":
    main()
