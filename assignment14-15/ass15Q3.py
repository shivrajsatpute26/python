checkodd = lambda no : (no % 2 != 0)


def main():
    data = [12,201,302,33,40]
    print("input data: ",data)

    fdata = (list(filter(checkodd,data)))
    print("filtereed data is :",fdata)

if __name__ == "__main__":
    main()