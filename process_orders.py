import json
import pandas as pd


df = pd.read_csv('orders.csv')
df["row"] = df.index + 2                                                    # header là dòng 1 


#Khai báo kiểm tra các trường hợp
RATE = 25000
duplicates_order_ids = df.duplicated(subset=['order_id'], keep="first")     #order_id trùng lặp
check_status = df['status'] != 'COMPLETED'                                  #trang thái không phải là COMPLETED
check_amount = pd.to_numeric(df['amount'], errors='coerce')                 #lấy amount và chuyển ô trống thành NaN
missing = check_amount.isna()                                               #amount bị thiếu
negative = check_amount < 0                                                 #amount bị âm
different_currency = ~df['currency'].isin(['VND', 'USD'])                   #amount khác VND và USD


# Uu tiên thứ tự: trùng > trạng thái > thiếu tiền > số âm > tiền tệ
reason = pd.Series('', index=df.index)
for name, mask in [('CURRENCY', different_currency), ('NEGATIVE_AMOUNT', negative),
                   ('MISSING_AMOUNT', missing), ('STATUS', check_status), ('DUPLICATE', duplicates_order_ids)]:
    reason[mask] = name                       # ghi đè dần, cái ưu tiên cao nhất ghi sau cùng

# số tiền phải là số nguyên
assert ((check_amount.dropna() % 1) == 0).all()


clean = df[reason == ''].copy()
clean['revenue_vnd'] = (check_amount[clean.index] * clean['currency'].map({'VND': 1, 'USD': RATE})).astype('int64')
clean[['order_id', 'customer_id', 'revenue_vnd']].to_csv('clean.csv', index=False)


excluded = df[reason != ''].copy(); excluded['reason'] = reason[reason != '']
excluded[['row', 'order_id', 'reason']].to_csv('excluded.csv', index=False)


by_customer = clean.groupby('customer_id')['revenue_vnd'].sum().sort_values(ascending=False)
json.dump({'valid_orders': int(len(clean)), 'revenue_vnd': int(clean['revenue_vnd'].sum()),
           'revenue_by_customer': {k: int(v) for k, v in by_customer.items()}},
          open('summary.json', 'w'), ensure_ascii=False, indent=2)

print(excluded[['row','order_id','reason']].to_string(index=False))
print(excluded['reason'].value_counts())
print(open('summary.json').read())
print('raw sum amount:', check_amount.sum(), 'rows:', len(df))

