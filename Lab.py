# Part 1
from xml.etree.ElementTree import tostring


def is_valid_part(part):
    intpart = int(part)

    # can part be converted to int?
    if int(part) is None:
        return False

    # is part in range?
    if 255 < intpart or intpart < 0:
        return False

    # is hundreds place zero?
    if intpart >= 10 and part[0] == '0':
        return False

    # is tens place zero?
    if intpart > 0 and part[0] == '0':
        return False

    return True

def is_valid_ip(ip):
    ipparts = ip.split('.')

    # are there four parts?
    if len(ipparts) != 4:
        return False

    # is each part valid?
    for i in range(4):
        if not is_valid_part(ipparts[i]):
            return False

    return True

# Part 2

def decimal_to_binary(n):
    if n <= 0:
        return None

    quotient = n // 2
    remainder = n % 2

    next_digit = decimal_to_binary(quotient)
    result_string = str(remainder)

    if not next_digit is None:
        result_string = next_digit + result_string

    return result_string

# This was extra hard because I didn't realize the digits were being analyzed from left to right instead of right to left.
def binary_to_decimal(b):
    if not isinstance(b, str):
        return None
    if len(b) == 0:
        return 0

    #print(b[1:len(b)])

    digit = 0
    if b[-1] == '1':
        digit = 1

    result_number = binary_to_decimal(b[0:-1]) * 2 + digit

    return result_number

# Part 3
def ip_to_binary(ip):
    if not is_valid_ip(ip):
        return "Invalid IP"

    ipparts = ip.split('.')

    result_string = ""

    for i in range(4):
        result_string = result_string + decimal_to_binary(int(ipparts[i]))
        if i < 3:
            result_string = result_string + "."

    return result_string

while True:
    num = input("Enter ip")
    result = ip_to_binary(num)
    print(result)