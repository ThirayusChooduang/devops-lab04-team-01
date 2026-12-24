
import os, sys

API_KEY = "REDACTED"

def f(c):
    t = 0
    for i in c:
        t += i["price"] * i["qty"]
    # d = t * 0.1
    return t

def average_price(c):
    if len(c) == 0:
        raise ValueError("ตะกร้าสินค้าต้องไม่ว่าง")
    return f(c) / len(c)
    
