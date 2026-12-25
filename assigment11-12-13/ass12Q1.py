def check_vowel(ch):
    if ch in ('a','e','i','o','u'):
        print("vowel")
    else:
        print("not a vowel")

def main():
    value = input("enter the character:")
    check_vowel(value)

if __name__ == "__main__":
    main()