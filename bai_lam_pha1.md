# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Nguyễn Văn Thông 
- **Lớp:** HCM_CNTT5
- **Link repository:** https://github.com/nuyenthong12a2/HCM_K25_CNTT5_CTDL_GT_H08
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** 3.12.10

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_don_giat |0(n) | Mỗi lần vòng lặp duyệt xấu nhất là có trong danh sách cần phải duyệt  |
| loc_trung | 0 (n**2)|Cần phải duyệt qua toàn bộ danh sách để xác định là có mã trùng với ds_don_giat|
| goi_het | 0(n**2)|Mỗi lần vòng lòng duyệt qua giảm đi một nửa số lượng phần tử tìm kiếm  |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi


```

### b) Tên lỗi Python báo
IndexError :string index  out of range 

```

### b) Nguyên nhân
if len(ma) ==1 thì sẽ gây ra lỗi không so sánh được mã đối xứng theo đề bài yêu cầu 

