# to simplify fractions.
def HCF(a, b):
    global dividend, divisor
    if a > b:
        dividend = a
        divisor = b
    elif a < b:
        dividend = b
        divisor = a

    remainder = dividend % divisor
    while remainder != 0:
        if remainder != 0:
            dividend = divisor
            divisor = remainder
            remainder = dividend % divisor
        else:
            HCF = divisor
            return HCF
    else:
        hcf = divisor
        return hcf


def fractionsimplifire():
    n = 0
    d = 0
    while True:
        kill = input("Type 'go' to continue, 'end' to terminate program. \n")
        if (kill == 'go'):
            try:
                a_string = (input("enter the numerator:  \n"))
                b_string = (input("enter the denominator: \n"))
                a = int(a_string)
                b = int(b_string)
            except:
                ValueError
                print("Enter a VALID integer. \n")
                UnboundLocalError
                print("Retry. \n")

            n = a
            d = b
            rem = n % d
            if (rem != 0):
                hcf = HCF(n, d)
                while (hcf != 1):
                    n = n/hcf
                    d = d/hcf
                    hcf = HCF(n, d)
                    if (hcf == 1):
                        print(f"{a}/{b} = {n}/{d} \n")
                        break
                if (hcf == 1):
                    print(f"{a}/{b} is in simplest form. \n")

            else:
                print(f"{a}/{b} = {int(n)/int(d)} \n")
        else:
            break

