# Bài làm A05

## Cấu trúc file
- **Bài 1:** `A5_Solution_TuanLeHuynhAnh_Bai1.ipynb`, `clean.csv`, `excluded.csv`, `summary.json`
- **Bài 2:** `pay_v1.py`, `sample_v1.json`
- **Bài 3:** `pay_v2.py`, `sample_v2.json`
- **Kiểm thử:** `test_pay.py`

## Hướng dẫn chạy

### Bài 1 (Google Colab)
1. Mở [Google Colab](https://colab.research.google.com/), chọn **File → Upload notebook** và tải lên `A5_Solution_TuanLeHuynhAnh_Bai1.ipynb`.
2. Tải file dữ liệu `orders.csv` vào thư mục `/content/` (thanh **Files** bên trái).
3. Chọn **Runtime → Run all** (chạy trên CPU) để chạy toàn bộ notebook; kết quả xuất ra `/content/clean.csv`, `/content/excluded.csv`, `/content/summary.json` kèm phần giải thích báo cáo ngay trong notebook.

### Bài 2 & Bài 3 (Python 3)
```bash
# Phiên bản v1 (đọc từ file hoặc stdin)
python3 pay_v1.py sample_v1.json
cat sample_v1.json | python3 pay_v1.py

# Phiên bản v2 (đọc từ file hoặc stdin)
python3 pay_v2.py sample_v2.json
cat sample_v2.json | python3 pay_v2.py

# Chạy unit test cho cả v1 và v2
python3 -m unittest -v test_pay.py
```

## Kết quả chạy thực tế
`python3 pay_v1.py sample_v1.json`:
```json
[{"id": "S1", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 30000}, {"id": "S2", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 30001}, {"id": "S3", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 529999}]
```

`python3 pay_v2.py sample_v2.json`:
```json
[{"id": "S1", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 30000}, {"id": "S2", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 30001}, {"id": "S3", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 529999}]
```

`python3 -m unittest -v test_pay.py`: **5/5 tests OK**.

## Thay đổi ở v2 (kế thừa từ `pay_v1.py`, có chú thích `[v2]` trong `pay_v2.py`)
- Mở rộng `is_valid_amount(val, max_val=1_000_000_000)` để kiểm tra thêm `eligible` là số nguyên trong `[0, subtotal]`.
- Đọc thêm `eligible = x.get('eligible')` và trả về `INVALID_INPUT` nếu thiếu hoặc sai định dạng/miền giá trị.
- Điều kiện giảm giá (`> 500,000`) và mức giảm 8% làm tròn xuống (tối đa `90,000`) chuyển sang tính trên `eligible` thay cho `subtotal`.
- Giữ nguyên quy tắc miễn phí giao hàng (`subtotal >= 1,050,000`) và `total` tính trên `subtotal` đầy đủ.
- Đã chạy lại toàn bộ bộ test của `pay_v1` trên `pay_v2` (khi `eligible == subtotal`) để đảm bảo không làm hỏng hành vi cũ.

## Giả định, giới hạn & kiểm chứng
- **Bài 2 & 3:** Đầu vào là mảng JSON hợp lệ; các trường dư được bỏ qua; dùng phép tính số nguyên (`* 8 // 100`) để tránh sai số dấu phẩy động.
- **Đối chiếu kết quả:** Kiểm tra các mốc biên, dữ liệu sai định dạng/thiếu trường và chạy lại toàn bộ test v1 trên v2 bằng `test_pay.py`, kết hợp chạy trực tiếp với `sample_v1.json` và `sample_v2.json`.
- **Sử dụng AI:** Dùng AI để tra cứu nhanh hàm pandas (Bài 1) và kiến thức để nhận xét kết luận cuối cùng, viết `pay_v2.py`, bộ test `test_pay.py` và `README.md`. Sau đó đã tự rà soát lại toàn bộ mã nguồn và yêu cầu AI chỉnh sửa (bổ sung chú thích thay đổi ở `pay_v2.py`, chạy lại bộ test v1 trên v2, cập nhật `README.md`) để khớp đúng yêu cầu trong `DE_BAI.docx`, đồng thời tự chạy kiểm chứng cục bộ.
