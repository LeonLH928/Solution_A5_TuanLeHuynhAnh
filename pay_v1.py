import json, sys

def is_valid_amount(val):
    if isinstance(val, bool) or not isinstance(val, int):
        return False
    return 0 <= val <= 1_000_000_000

def solve(x):
    total = 0
    voucher_discount = 0
    automatic_discount = 0

    order_id = x.get('id')
    subtotal, shipping = x.get('subtotal'), x.get('shipping')

    if not is_valid_amount(subtotal) or not is_valid_amount(shipping):
        return {"id": order_id, "error": "INVALID_INPUT"}

    if subtotal > 500_000:
        automatic_discount = min(subtotal * 8 // 100, 90_000)

    if subtotal >= 1_050_000:
        shipping = 0

    total = subtotal - automatic_discount - voucher_discount + shipping

    return {'id': order_id, 'automatic_discount': automatic_discount, 'voucher_discount': voucher_discount, 'shipping': shipping, 'total': total}

if __name__=='__main__':
    rows=json.load(open(sys.argv[1])) if len(sys.argv)>1 else json.load(sys.stdin)
    print(json.dumps([solve(x) for x in rows]))
