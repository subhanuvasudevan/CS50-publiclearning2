def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not s.isalnum():
        return False
    if not s[0:2].isalpha():
        return False
    if len(s)<2 or len(s)>6:
        return False
    number_begin=False
    for i in s:
        if i.isdigit():
            if not number_begin:
                if i=="0":
                    return False
                number_begin=True
        else:
            if number_begin:
                return False
    return True

main()
