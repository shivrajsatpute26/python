from sys import getsizeof

def main():
    value = input("enter a value:")
    
    print("Datatype is:",type(value))
    print("memory address is",id(value))
    print("size in bytes is:",getsizeof(value))

if __name__ == "__main__":
    main()