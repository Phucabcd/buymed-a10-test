# A10 — Practical Engineering Challenge — Buymed

Bài làm gồm 3 phần:

| Bài | Nội dung | File chính |
|-----|----------|------------|
| 1 | Kiểm tra và sửa báo cáo doanh thu từ `orders.csv` | `process_orders.py` |
| 2 | Chương trình tính thanh toán v1 | `starter.py`, `test_case_bai2.py` |
| 3 | Chương trình tính thanh toán v2 (thêm trường `eligible`) | `starter_v2.py`, `test_case_bai3.py` |

## Cấu trúc thư mục

```text
.
├── orders.csv            # dữ liệu đầu vào Bài 1
├── report.txt            # báo cáo nháp cần kiểm tra
├── process_orders.py     # Bài 1
├── clean.csv             # kết quả Bài 1
├── excluded.csv          # kết quả Bài 1
├── summary.json          # kết quả Bài 1
├── starter.py            # Bài 2 (v1)
├── test_case_bai2.py     # kiểm thử (Bài 2)
├── starter_v2.py         # Bài 3 (v2)
├── test_case_bai3.py     # kiểm thử (Bài 3)
├── sample_v1.json        # ví dụ đầu vào v1 của đề
├── sample_v2.json        # ví dụ đầu vào v2 của đề
├── requirements.txt      
└── README.md
```

## 1. Cài đặt môi trường

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

- `pandas`: dùng cho Bài 1.
- `pytest`: chạy kiểm thử cho Bài 2 và Bài 3.

Bài 2 và Bài 3 chỉ dùng thư viện chuẩn của Python (`json`, `sys`).

---

## 2. Bài 1: Kiểm tra báo cáo từ `orders.csv`

### Cách chạy

```bash
python3 process_orders.py
```

Chương trình đọc `orders.csv` và ghi ra `clean.csv`, `excluded.csv`, `summary.json`.

### Quy tắc xử lý

- Đọc theo thứ tự dòng; số dòng tính theo CSV, dòng tiêu đề là dòng 1.
- Trùng `order_id` thì giữ dòng đầu tiên.
- Chỉ tính đơn `COMPLETED`.
- `amount` phải là số nguyên không âm; đơn 0 đồng vẫn được tính.
- Chỉ hỗ trợ VND và USD, với 1 USD = 25.000 VND.
- Không tự điền dữ liệu thiếu.
- Mỗi dòng bị loại chỉ mang một lý do, theo thứ tự ưu tiên:
  `DUPLICATE` > `STATUS` > `MISSING_AMOUNT` > `NEGATIVE_AMOUNT` > `CURRENCY`.

### Kết quả

| File | Nội dung |
|------|----------|
| `clean.csv` | 20 đơn hợp lệ (`order_id`, `customer_id`, `revenue_vnd`) |
| `excluded.csv` | 30 dòng bị loại (`row`, `order_id`, `reason`) |
| `summary.json` | `valid_orders` = 20, `revenue_vnd` = **11.010.000 VND**, `revenue_by_customer` |

**Số dòng bị loại theo lý do:**

| Lý do | Số dòng |
|-------|--------:|
| `STATUS` | 22 |
| `DUPLICATE` | 5 |
| `MISSING_AMOUNT` | 1 |
| `NEGATIVE_AMOUNT` | 1 |
| `CURRENCY` | 1 |
| **Tổng** | **30** |

**Doanh thu theo khách hàng:**

| Hạng | Khách hàng | Doanh thu (VND) |
|-----:|:----------:|----------------:|
| 1 | C07 | 2.140.000 |
| 2 | C01 | 2.130.000 |
| 3 | C03 | 1.930.000 |
| 4 | C02 | 1.670.000 |
| 5 | C06 | 1.350.000 |
| 6 | C05 | 1.330.000 |
| 7 | C04 | 460.000 |
| | **Tổng** | **11.010.000** |

### Các sai sót trong `report.txt`

Báo cáo nháp:

> số dòng = 50; doanh thu = 23,420,160 VND (cộng trực tiếp cột amount). Kết luận: khách hàng có doanh thu cao nhất là khách hàng có lợi nhuận cao nhất; nên cấp toàn bộ ngân sách ưu đãi cho khách hàng đó.

1. **Doanh thu 23.420.160 VND là sai.** Con số này là tổng thô cột `amount` của cả 50 dòng, nên đã tính cả:
   - 5 dòng trùng `order_id`;
   - 22 dòng không ở trạng thái `COMPLETED`;
   - 1 dòng có `amount` âm (−100, đơn O018);
   - 1 dòng tiền tệ EUR (đơn O024), là loại không được hỗ trợ, nhưng vẫn bị cộng như VND;
   - đơn O006 là 30 USD nhưng chỉ được cộng 30, thay vì quy đổi thành 750.000 VND.

   Doanh thu đúng là **11.010.000 VND** từ 20 đơn hợp lệ.
2. **"Số dòng = 50" không phải số đơn được tính doanh thu.** File có 50 dòng dữ liệu, nhưng chỉ 20 dòng đủ điều kiện.
3. **Kết luận về lợi nhuận không có cơ sở.** Dữ liệu chỉ có doanh thu, không có chi phí, nên không thể suy ra khách hàng doanh thu cao nhất cũng là khách hàng lợi nhuận cao nhất.
4. **Đề xuất dồn toàn bộ ngân sách ưu đãi cho một khách hàng là không có cơ sở**, vì dựa trên kết luận lợi nhuận ở trên. Ngay cả xét riêng doanh thu, C07 (2.140.000) chỉ hơn C01 (2.130.000) đúng 10.000 VND.

### Khách hàng có doanh thu cao nhất

**C07, với 2.140.000 VND.**

> Thứ hạng này phụ thuộc vào việc quy đổi đúng đơn O006 (30 USD = 750.000 VND). Nếu cộng thô 30 như báo cáo nháp, C07 sẽ rơi khỏi top 3.

### Có xác định được lợi nhuận và phân bổ ngân sách không?

**Không**, với dữ liệu hiện có. Để xác định lợi nhuận cần thêm ít nhất:

- giá vốn hoặc chi phí theo từng đơn hàng/sản phẩm;
- chi phí giao hàng thực tế;
- chi phí khuyến mãi đã áp dụng.

Khi có lợi nhuận theo từng khách hàng mới có căn cứ để bàn cách phân bổ ngân sách ưu đãi.

### Cách đối chiếu kết quả

- **Số dòng:** 20 hợp lệ + 30 bị loại = 50 dòng của file gốc, không dòng nào bị mất hoặc tính hai lần.
- **Doanh thu:** tổng `revenue_vnd` trong `clean.csv` = `revenue_vnd` trong `summary.json` = tổng doanh thu theo khách hàng = 11.010.000.
- **Tái hiện số sai của báo cáo nháp:** cộng thô cột `amount` của file gốc cho đúng 23.420.160 (ô trống không được cộng), nên xác định được nguồn gốc sai lệch.
- **Dữ liệu trùng:** cả 5 cặp `order_id` trùng đều giống hệt nhau, và dòng đầu của mỗi cặp đều là `COMPLETED`.

---

## 3. Bài 2: Chương trình thanh toán 

### Quy tắc

| Điều kiện | Quy tắc |
|-----------|---------|
| `subtotal` > 600.000 | Giảm tự động 8% của `subtotal`, làm tròn xuống, tối đa 115.000 VND. Không giảm trên phí giao hàng. |
| `subtotal` >= 1.200.000 | Miễn phí giao hàng, xét theo `subtotal` trước khi giảm. |
| Voucher | Không áp dụng; `voucher_discount` luôn bằng 0. |

Công thức tổng tiền (`shipping` là phí sau khi áp dụng miễn phí):

```text
total = subtotal − automatic_discount − voucher_discount + shipping
```

**Kiểm tra đầu vào:**

- `subtotal` và `shipping` bắt buộc là số nguyên từ 0 đến 1.000.000.000.
- Boolean, chuỗi, null và số thập phân bị loại với `error = INVALID_INPUT`.
- Trường dư được bỏ qua.
- Mỗi phần tử được xử lý độc lập: một đơn sai không làm dừng các đơn còn lại.

### Cách chạy

`starter.py` đọc một mảng JSON từ file hoặc từ stdin và in ra một mảng JSON:

```bash
python3 starter.py sample_v1.json
```

hoặc:

```bash
cat sample_v1.json | python3 starter.py
```

- Phần tử hợp lệ trả về: `id`, `automatic_discount`, `voucher_discount`, `shipping`, `total`.
- Phần tử không hợp lệ chỉ trả về: `id` và `error`.

### Ví dụ chạy thực tế

Đầu vào:

```json
[
  {"id": "S1", "subtotal": 0, "shipping": 30000},
  {"id": "S2", "subtotal": 1, "shipping": 30000},
  {"id": "S3", "subtotal": 599999, "shipping": 30000},
  {"id": "S4", "subtotal": 700000, "shipping": 30000},
  {"id": "S5", "subtotal": 1500000, "shipping": 30000},
  {"id": "S6", "subtotal": "700000", "shipping": 30000}
]
```

Kết quả:

| id | `automatic_discount` | `shipping` | `total` | Ghi chú |
|----|--------------------:|-----------:|--------:|---------|
| S1 | 0 | 30.000 | 30.000 | |
| S2 | 0 | 30.000 | 30.001 | |
| S3 | 0 | 30.000 | 629.999 | chưa vượt mốc 600.000 |
| S4 | 56.000 | 30.000 | 674.000 | 8% của 700.000 |
| S5 | 115.000 | 0 | 1.385.000 | chạm trần giảm, được miễn phí giao hàng |
| S6 | | | | `INVALID_INPUT` (subtotal là chuỗi) |

### Kiểm thử tự động

```bash
python3 -m pytest test_case_bai2.py -v
```

Kết quả: **16 passed.**

| Nhóm | Số test | Nội dung |
|------|:-------:|----------|
| Giảm giá | 5 | Đúng 600.000 không giảm; 600.001 giảm 48.000; giảm thường; làm tròn xuống; chạm trần 115.000 |
| Miễn phí giao hàng | 2 | 1.199.999 chưa miễn phí; 1.200.000 miễn phí |
| Dữ liệu sai | 8 | `subtotal` là chuỗi, boolean, số thập phân, null, số âm, vượt tối đa, thiếu trường; `shipping` là chuỗi |
| Trường dư | 1 | Trường `note` bị bỏ qua |

---

## 4. Bài 3: Chương trình thanh toán v2 (thêm `eligible`)

### Phần thay đổi so với v1

1. **Thêm trường bắt buộc `eligible`:** tổng giá trị sản phẩm được áp dụng ưu đãi, là số nguyên từ 0 đến `subtotal`.
2. **Điều kiện giảm giá và khoản giảm dùng `eligible` thay cho `subtotal`.** Hàm `calculate_discount_8` không đổi (mốc 600.000, tỉ lệ 8%, trần 115.000); chỉ đổi đối số truyền vào từ `subtotal` sang `eligible`.
3. **Miễn phí giao hàng và tổng thanh toán vẫn dựa trên `subtotal` đầy đủ**, giữ nguyên như v1.
4. **Kiểm tra hợp lệ cho `eligible`** (hàm `is_valid_eligible`): phải là số nguyên (không nhận boolean, chuỗi, null, số thập phân), nằm trong khoảng 0 đến `subtotal`; thiếu trường bị coi là không hợp lệ.

### Cách chạy

```bash
python3 starter_v2.py sample_v2.json
```

Giao diện giống v1, đầu vào mỗi phần tử có thêm `eligible`.

### Ví dụ chạy thực tế

Đầu vào:

```json
[
  {"id": "D0", "subtotal": 700000, "shipping": 30000, "eligible": 700000},
  {"id": "D1", "subtotal": 1500000, "shipping": 30000, "eligible": 500000},
  {"id": "D2", "subtotal": 700000, "shipping": 30000, "eligible": 650000},
  {"id": "D3", "subtotal": 700000, "shipping": 30000, "eligible": 700001}
]
```

Kết quả:

| id | `automatic_discount` | `shipping` | `total` | Ghi chú |
|----|--------------------:|-----------:|--------:|---------|
| D0 | 56.000 | 30.000 | 674.000 | `eligible = subtotal`, giống hệt v1 |
| D1 | 0 | 0 | 1.500.000 | `eligible` chưa vượt 600.000 nên không giảm; `subtotal` đủ điều kiện miễn phí giao hàng |
| D2 | 52.000 | 30.000 | 678.000 | giảm 8% của 650.000 |
| D3 | | | | `INVALID_INPUT` (`eligible` lớn hơn `subtotal`) |

**So sánh v1 và v2 với D1** (`subtotal` 1.500.000, `eligible` 500.000):

| | v1 (dùng `subtotal`) | v2 (dùng `eligible`) |
|---|---:|---:|
| `automatic_discount` | 115.000 | 0 |
| `shipping` | 0 | 0 |
| `total` | 1.385.000 | 1.500.000 |

### Kiểm thử tự động

```bash
python3 -m pytest test_case_bai3.py -v
```

Kết quả: **14 passed.**

| Nhóm | Số test | Nội dung |
|------|:-------:|----------|
| Hồi quy (`eligible = subtotal`) | 3 | Kết quả giống v1: mẫu 599.999, giảm thường, chạm trần kèm miễn phí giao hàng |
| `eligible` khác `subtotal` | 5 | D1, D2, `eligible` đúng 600.000 (không giảm), 600.001 (giảm), trần 115.000 tính trên `eligible` |
| `eligible` không hợp lệ | 6 | Lớn hơn `subtotal`, boolean, số thập phân, chuỗi, số âm, thiếu trường |

---

## 5. Giả định và giới hạn

- Theo đề, mỗi phần tử đầu vào có `id` là chuỗi duy nhất. Nếu thiếu `id`, kết quả lỗi trả về `id` là `null`.
- Các test có thể chưa phủ một số mốc: `subtotal` đúng 1.000.000.000, các lỗi của `shipping` ngoài trường hợp chuỗi, và điểm chạm trần đúng 1.437.500.
- Bài làm không dùng giao diện, cơ sở dữ liệu hay dịch vụ đám mây, theo yêu cầu của đề.

## 6. Cách kiểm tra kết quả

- **Bài 1:** đối chiếu theo các điểm ở mục 2 (tổng số dòng, tổng doanh thu giữa ba file kết quả, tái hiện con số 23.420.160, kiểm tra dữ liệu trùng).
- **Bài 2 và Bài 3:** chạy pytest như ở trên; chạy thêm file mẫu của đề và các ví dụ trong README, rồi đối chiếu với kết quả tính tay.
- **Hồi quy v1 → v2:** khi `eligible = subtotal`, v2 phải cho kết quả giống hệt v1 (3 test hồi quy và ví dụ D0).

## 7. Sử dụng AI
 
Tôi có sử dụng trợ lý AI (Muse và Claude) trong quá trình làm bài, ở các phần:
 
- phân tích yêu cầu của đề, cú pháp và thuật toán;
- gợi ý và viết các test, gồm cả các test mốc biên bổ sung;
- rà soát lỗi trong code và đối chiếu kết quả;
- tổng hợp và trình bày lại README này.
 
**Cách tôi làm việc với AI:**
 
- Tôi kiểm soát được những gì AI viết: tôi đọc, chạy lại và kiểm tra trước khi đưa vào bài, và hiểu hơn 80% nội dung AI viết.
- Với phần quá khó hiểu hoặc nằm ngoài khả năng hiện tại, tôi không vội đưa vào code. Đây là hạn chế của tôi, và tôi chọn cách đơn giản hơn mà tôi giải thích được.
- Tôi không đưa vào bài những gợi ý nằm ngoài yêu cầu của đề (ví dụ xử lý phần tử không phải object trong mảng đầu vào).
- Các kết quả trong README là kết quả chạy thật và đã được tôi kiểm tra lại trước khi nộp.
 
Tôi có thể giải thích toàn bộ bài làm trong buổi trao đổi tiếp theo.