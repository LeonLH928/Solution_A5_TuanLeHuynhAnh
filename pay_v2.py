import json, sys

def is_valid_amount(val, max_val=1_000_000_000):  # [v2] thêm max_val để tái sử dụng cho eligible (<= subtotal)
    if isinstance(val, bool) or not isinstance(val, int):
        return False
    return 0 <= val <= max_val

def solve(x):
    total = 0
    voucher_discount = 0
    automatic_discount = 0

    order_id = x.get('id')
    subtotal, shipping = x.get('subtotal'), x.get('shipping')
    eligible = x.get('eligible')  # [v2] đọc thêm trường eligible

    if (not is_valid_amount(subtotal)
            or not is_valid_amount(shipping)
            or not is_valid_amount(eligible, subtotal)):  # [v2] kiểm tra eligible là int trong [0, subtotal]
        return {"id": order_id, "error": "INVALID_INPUT"}

    if eligible > 500_000:  # [v2] dùng eligible thay cho subtotal để xét điều kiện và tính giảm giá
        automatic_discount = min(eligible * 8 // 100, 90_000)

    if subtotal >= 1_050_000:  # giữ nguyên: miễn phí giao hàng tính trên subtotal đầy đủ
        shipping = 0

    total = subtotal - automatic_discount - voucher_discount + shipping  # giữ nguyên: tổng tính trên subtotal đầy đủ

    return {'id': order_id, 'automatic_discount': automatic_discount, 'voucher_discount': voucher_discount, 'shipping': shipping, 'total': total}

if __name__=='__main__':
    rows=json.load(open(sys.argv[1])) if len(sys.argv)>1 else json.load(sys.stdin)
    print(json.dumps([solve(x) for x in rows]))
