# to find prime factors of any number.
import random
import math


def is_it_prime(num):
    # 1 <= a < p, a is random
    a = random.randint(1, num-1)
    b = (a**num) % num

    if(b == a):
##        print(f"{p} is a prime")
        return True
    else:
##        print(f"{p} is composite")
        return False


def isitprime(num):
    numlimit = math.sqrt(num)
    for i in range(int(numlimit)):
        i = 3
        remainder = num % i
        if remainder != 0:
##            print(f"The number {num} is prime.")
            return True
        elif remainder == 0:
##            print(f"the number {num} is not prime.")
            return False
        i += 1


def Factor_mark1(number):
    factors = []
    factor = 0
    isit_prime = isitprime(number)
    dividend = 0
    j = 1
    if isit_prime != True:
        dividend = number
        for i in range(1, number):
            i = j
            print(dividend, "\n")
            print(j)
            divisible = dividend%j
            if divisible == 0:
                factor = j
                factors.append(factor)
                quotient = dividend/i
                dividend = quotient
                j = 1
                if quotient <= 1:
                    factor = j
                    factors.append(factor)
                    break
            else:
                i += 1
            
    else:
        return number
    return factors


def Factor_mark2(number):
    factors = []
    s = 2
    dividend = 0
    if is_it_prime(number) == False:
        dividend = number
        for i in range(2, dividend):
            #print("   ")
            #print(f"outer loop i value = {i} \n")
            while dividend%i == 0:
                #print(f"i = {i} \n")
                #print(f"dividend = {dividend} \n")
                quotient = dividend/i
                #print(f"quotient (dividend/i) = {dividend}/{i}")
                dividend = quotient
                #print(f"new dividend (quotient) = {dividend} \n")
                factors.append(i)
                #print(f"updated factors list = {factors} \n")
                i = s
                #print(f"reset i value = {i}")
                primality = True
            if dividend%i != 0 and dividend!=1:
                i += 1
                #print(f"incremented i value = {i} ")
            elif dividend == 1:
                break
                
    elif is_it_prime(number) == True:
        factors.append(number)
    else:
        print("there is a problem.")

    return factors


def Factor_mark3(number):
    factors = []
    factor_found = False
    s = 2
    dividend = 0
    quotient = 0
    if is_it_prime(number) == True:
        factors.append(number)
    else:
        dividend = number
        for i in range(s, number):

            if factor_found == True:
                i = s
            
            if dividend%i == 0:
                factor_found = True
                factors.append(i)
                quotient = dividend/i
                dividend = quotient
            else:
                factor_found = False
                i += 1
                    
                    
                   
    return factors



def Factor_mark4(number):
    factors = []
    s = 2
    dividend = 0
    primality = False
    if is_it_prime(number) == False:
        dividend = number
        for i in range(2, dividend):
            if primality == True:
                i = s
            else:
                i += 1
                
            while dividend%i == 0:
                quotient = dividend/i
                dividend = quotient
                factors.append(i)
                i = s
                primality = True
                if dividend == 1:
                    break
                
    elif is_it_prime(number) == True:
        factors.append(number)
    else:
        print("there is a problem.")

    return factors


#print(Factor_mark4(15))


def add_to_factors(array, element):
    array.append(element)
    return array

def Factor_mark5(number):
    if is_it_prime(number) == True:
        factor = True
        factors.append(number)
        return factors
    else:
        s = 2
        factor = False
        
        dividend = number
        print(f"dividend = {dividend} \n")
        print(f"s  = {s}")
        factors = []
        if dividend%s == 0:
            factor = True
            quotient = dividend/s
            factors.append(s)
            print(f"quotient = {quotient}")
            return Factor_mark5(quotient)
        elif dividend%s != 0:
            factor = False
            if s < number:
                s += 1
                print(f"incremented s = {s}")
                return Factor_mark5(number)
            elif s >= number:
                print(f"exceeded s value = {s}")
                return factors
        

print(Factor_mark4(25))


















































