def is_valid_part(part):
    if len(part) > 1 and part[0] == '0':
        return False
    try:
        num = int(part)
        return 0 <= num and num <= 255
    except ValueError:
        return False
print(is_valid_part('255'))
print(is_valid_part('256'))
print(is_valid_part('01'))
print(is_valid_part('0'))

print("------Task 2-------")

def is_valid_ip(ip):
    parts = ip.split('.')

    if len(parts) !=4:
        return False
    for part in parts:
        if not is_valid_part(part):
            return False
    return True
print(f"192.168.1.1 is valid? - {is_valid_ip("192.168.1.1")}")
print(f"192.168.256.1 is valid? - {is_valid_ip("192.168.256.1")}")
print(f"192.168.1 is valid? - {is_valid_ip("192.168.1")}")
print(f"192.168.01.1 is valid? - {is_valid_ip("192.168.01.1")}")
print("------PART 2__TASK 1-------")
def decimal_to_binary(n):
    return bin(int(n))[2:]
print(f"The decimal 10 in binary - {decimal_to_binary(10)}")
print(f"The decimal 255 in binary - {decimal_to_binary(255)}")
print(f"The decimal 1 in binary - {decimal_to_binary(1)}")
print("--------PART 2__TASK 2------")
def binary_to_decimal(b):
    return int(b, 2)


print(f"Binary 1010 in decimal - {binary_to_decimal("1010")}")
print(f"Binary 11111111 in decimal - {binary_to_decimal("11111111")}")
print(f"Binary 1 in decimal - {binary_to_decimal("1")}")
print("-------PART 3__TASK 1--------")
def ip_to_binary(ip):
    isValidIP = is_valid_ip(ip)
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        if not is_valid_part(part):
            return False
    return '.'.join([decimal_to_binary(p) for p in parts])
print(ip_to_binary("192.168.1.1"))
print(ip_to_binary("255.255.255.0"))
print(ip_to_binary("256.1.1.1"))
print("-------PART 3__TASK 2--------")
def is_valid_binary_part(part):
    for c in part:
        if c not in ('0', '1'):
            return False
    return True


def is_valid_binary_ip(ip):
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        if not is_valid_binary_part(part):
            return False
    return True


def binary_to_ip(ip):
    if not is_valid_binary_ip(ip):
        return False
    parts = ip.split('.')
    return '.'.join([str(binary_to_decimal(p)) for p in parts])

def ip_convert(ip):
    if is_valid_ip(ip):
        return ip_to_binary(ip)
    elif is_valid_binary_ip(ip):
        return binary_to_ip(ip)
    else:
        return "Invalid Ip Format"


print(ip_convert("192.168.1.1"))
print(ip_convert("11111111.11111111.11111111.00"))
print(ip_convert("256.255.0.1"))

echo "# python_Lab5" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/SAnaya597/python_Lab5.git
git push -u origin main