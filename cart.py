
def calculate_cart_total(cart):
    """
    คำนวณยอดรวมสินค้าทั้งหมดในตะกร้า
    """
    total = 0

    for item in cart:
        total += item["price"] * item["qty"]

    return total


def average_price(cart):
    """
    คำนวณราคาเฉลี่ยต่อรายการ
    """
    if not cart:
        return 0

    return calculate_cart_total(cart) / len(cart)


# ทดลองใช้งาน
if __name__ == "__main__":
    cart = [
        {"name": "เสื้อ", "price": 200, "qty": 2},
        {"name": "กางเกง", "price": 300, "qty": 1},
        {"name": "หมวก", "price": 100, "qty": 3}
    ]

    total = calculate_cart_total(cart)

    print(f"ยอดรวมสินค้าในตะกร้า: {total} บาท")
