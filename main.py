import random
from math import gcd

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5)+1):
        if num % i == 0:
            return False
    return True

def generate_prime(start=100, end=300):
    while True:
        p = random.randint(start, end)
        if is_prime(p):
            return p

def choose_e(phi):
    e = 3
    while gcd(e, phi) != 1:
        e += 2
    return e

def modinv(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def generate_keys():
    p = generate_prime()
    q = generate_prime()
    while p == q:
        q = generate_prime()

    n = p * q
    phi = (p - 1) * (q - 1)
    e = choose_e(phi)
    d = modinv(e, phi)

    return ((e, n), (d, n))  # (public_key, private_key)

def encrypt(msg, public_key):
    e, n = public_key
    cipher = [pow(ord(char), e, n) for char in msg]
    return cipher

def decrypt(cipher, private_key):
    d, n = private_key
    msg = ''.join([chr(pow(char, d, n)) for char in cipher])
    return msg

print("RSA algoritmi")
public_key, private_key = generate_keys()
print("🔑 Ochiq kalit (e, n):", public_key)
print("🔐 Yopiq kalit (d, n):", private_key)
while True:
    while True:
        tanlov=input("1.Shifrlash\n2.Deshirlash\n3.Chiqish\n->").strip()
        if tanlov in ["1","2","3"]: break
    if tanlov=="1":
        message = input("\n✉️ Xabarni kiriting: ")
        encrypted = encrypt(message, public_key)
        print("\n🔒 Shifrlangan xabar:", encrypted)
    elif tanlov=="2":
        message = map(int,input("\n✉️ Shifrlangan xabarni kiriting: ").split(","))
        decrypted = decrypt(message, private_key)
        print("\n🔓 Deshifrlangan xabar:", decrypted)
    elif tanlov=="3":
        print("Dastur tugatilmoqda!!!!")
        break