from functools import reduce
product = lambda a,b : a*b

def main():
    data = [10,20,30]
    print("input data ",data)

    rdata = reduce(product,data)
    print("reduced data",rdata) 

if __name__ == "__main__":
    main()  