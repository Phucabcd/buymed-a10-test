# Starter deliberately incomplete; replace or use any language.
from re import sub
import json,sys

#Hàm kiểm tra dữ liệu đầu vào có hợp lệ hay không
def is_valid_amount(value):
    if isinstance(value, bool):
        return False
    if not isinstance(value, int):
        return False
    return 0 <= value <= 1000000000

def is_valid_eligible(value, subtotal):
    if isinstance(value, bool):     
        return False
    if not isinstance(value, int):
        return False
    return 0 <= value <= subtotal

#Hàm tính toán giảm giá tự động 8% cho subtotal
def calculate_discount_8(base):
    if base <= 600000:
        return 0
    discount = base * 8 // 100
    if discount > 115000:
        return 115000
    return discount

def solve(x):
    # total=x['subtotal']+x['shipping']
    subtotal= x.get('subtotal')
    shipping = x.get('shipping')
    eligible = x.get('eligible')

    automatic_discount = 0
    voucher_discount = 0 

    #Kiểm tra dữ liệu 
    if not is_valid_amount(subtotal) or not is_valid_amount(shipping):
        return {'id': x.get('id'), 'error': 'INVALID_INPUT'}

    if not is_valid_eligible(eligible, subtotal):
        return {'id': x.get('id'), 'error': 'INVALID_INPUT'}

    #Giảm giá tự động 8% cho subtotal
    automatic_discount = calculate_discount_8(eligible)   #Dùng eigible thay cho subtotal

    #Đơn hàng >= 1,200,000 sẽ được miễn phí vận chuyển
    if subtotal >= 1200000:
        shipping = 0

    #Công thức tính tổng tiền
    total = subtotal - automatic_discount - voucher_discount + shipping

    return {'id':x.get('id'), 'automatic_discount': automatic_discount, 
            'voucher_discount': voucher_discount, 'shipping': shipping, 
            'total':total}

if __name__=='__main__':
    rows=json.load(open(sys.argv[1])) if len(sys.argv)>1 else json.load(sys.stdin)
    print(json.dumps([solve(x) for x in rows]))
