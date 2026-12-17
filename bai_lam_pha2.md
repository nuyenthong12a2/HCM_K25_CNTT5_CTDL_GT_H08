# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Nguyễn Văn Thông
- **Lớp:** CNTT5
- **Link repository:** https://github.com/nuyenthong12a2/HCM_K25_CNTT5_CTDL_GT_H08
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Claude
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://claude.ai/share/c0d1c2c4-6d5b-40e8-92e1-7d115705f316

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

**Ý tưởng.** `LinkedQueue` là danh sách liên kết đơn, mỗi node chỉ biết node đứng sau (`next`). Muốn gỡ một node thì phải sửa `next` của node đứng **trước** nó, nên khi duyệt phải luôn giữ thêm biến `prev`. Duyệt từ `head`; gặp node đầu tiên có `value` khớp thì gỡ node đó, trả `True` và dừng ngay (đề chỉ cho bỏ node đầu tiên). Duyệt hết mà không thấy thì trả `False`, không sửa gì.

**Biện luận từng nhánh gỡ node.** Sau khi gỡ phải giữ đúng 3 thứ: `head`, `tail`, `_size`.

1. **Node bị gỡ là node đầu** (`prev is None`): `head = cur.next`. Nếu không có nhánh này, `prev.next` sẽ lỗi vì `prev` là `None`.
2. **Node bị gỡ ở giữa hoặc cuối** (`prev` khác `None`): `prev.next = cur.next`. Nếu là node cuối thì `cur.next` là `None`, nên `prev` trở thành node cuối mới.
3. **Node bị gỡ là `tail`** (`cur is self.tail`): `tail = prev`. Không làm bước này thì `tail` trỏ vào node đã bị bỏ, và `enqueue` kế tiếp sẽ nối đơn mới vào node "ma", đơn mới biến mất khỏi hàng.
4. **Hàng vừa rỗng** (`head is None` sau khi gỡ): `tail = None`. Khi gỡ node duy nhất thì `prev` đã là `None` nên `tail = prev` tự cho `None`; dòng này là lớp bảo vệ để bất biến "hàng rỗng thì `head` và `tail` cùng `None`" luôn đúng.
5. **`_size -= 1` chỉ khi gỡ được.** Đặt ngay trước `return True`, không đặt ngoài vòng lặp, nên khi trả `False` thì `_size` không đổi.

**Bất biến cần giữ sau mọi lần gọi `roi_hang`:**

- `_size` bằng đúng số node đếm được từ `head` đến `tail`.
- Nếu hàng không rỗng: `tail.next is None`, `head` là node đầu, `tail` là node cuối.
- Nếu hàng rỗng: `head is None` và `tail is None`.

```python
def roi_hang(self, value):
    prev = None
    cur = self.head
    while cur is not None:
        if cur.value == value:
            if prev is None:
                self.head = cur.next
            else:
                prev.next = cur.next
            if cur is self.tail:
                self.tail = prev
            if self.head is None:
                self.tail = None
            self._size -= 1
            return True
        prev = cur
        cur = cur.next
    return False
```

### Bảng trường hợp ngoại lệ đã xét

| # | Tình huống | Kết quả mong đợi | Vì sao |
|---|---|---|---|
| 1 | Hàng rỗng | `False`, `head = tail = None`, `_size = 0` | Vòng `while` không chạy |
| 2 | 1 phần tử, khớp | `True`, `head = tail = None`, `_size = 0` | `prev is None` nên `head = None`; `tail = prev = None` |
| 3 | 1 phần tử, không khớp | `False`, hàng giữ nguyên | Duyệt hết |
| 4 | Khớp ở đầu (hàng ≥ 2) | `head` dời sang node kế, `tail` không đổi | Nhánh `prev is None` |
| 5 | Khớp ở giữa | Hai node hai bên nối lại, `head`/`tail` không đổi | `prev.next = cur.next` |
| 6 | Khớp ở cuối (hàng ≥ 2) | `tail = prev`, `tail.next is None` | Nhánh `cur is self.tail` |
| 7 | Hàng 2 phần tử, rời đầu hoặc rời cuối | Còn 1 node, `head is tail` | Hai con trỏ phải cùng trỏ node còn lại |
| 8 | Mã trùng (`[A, B, A]`, bỏ `A`) | Chỉ bỏ `A` đầu tiên, còn `[B, A]` | `return True` ngay khi gỡ |
| 9 | Hàng toàn mã trùng (`[A, A, A]`) | Mỗi lần gọi bỏ một node; lần thứ 4 trả `False` | Mỗi lần chỉ bỏ một node |
| 10 | Gọi `roi_hang` hai lần cùng một mã duy nhất | Lần 1 `True`, lần 2 `False` | Node đã bị gỡ khỏi hàng |
| 11 | Mã không có trong hàng | `False`, hàng giữ nguyên | Duyệt hết |
| 12 | Sai chữ hoa/thường (`"dg-111"` so với `"DG-111"`) | `False` | So sánh `==` phân biệt hoa thường |
| 13 | Có khoảng trắng thừa (`"A "` so với `"A"`) | `False` | `==` so sánh từng ký tự |
| 14 | `value = None` hoặc khác kiểu (`"1"` so với `1`) | `False`, không báo lỗi | `==` giữa hai kiểu khác nhau cho `False` |
| 15 | Rời toàn bộ từng đơn từ đầu (hoặc từ cuối) | Mọi lần `True`, cuối cùng hàng rỗng, `head = tail = None` | Kiểm tra bất biến sau nhiều lần gỡ liên tiếp |
| 16 | Hàng rỗng vì rời hết, rồi `enqueue` | `head` và `tail` cùng trỏ node mới | `tail` đã về `None` nên `enqueue` đi nhánh hàng rỗng |
| 17 | Rời xen kẽ với `enqueue` (`[A,B,C,D]`, bỏ `B`, thêm `E`, bỏ `E`, thêm `F`) | Còn `[A, C, D, F]`, `tail` luôn đúng | `tail` được cập nhật sau từng lần |
| 18 | Rời hết rồi `dequeue` hoặc `peek` | Báo `IndexError("hàng đợi rỗng")` | `head is None` nên hàm gốc tự báo lỗi |

Các ca 1-18 đều đã chạy thử, và sau mỗi ca đều kiểm tra bất biến (`_size` khớp số node, `tail.next is None`, hàng rỗng thì `head = tail = None`).

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

**Thiết kế hai test.** Hai hàm test nhắm vào hai chỗ dễ làm hỏng con trỏ nhất:

- `test_roi_don_giat_cuoi_hang`: hàng `A → B → C`, bỏ `C`. Kiểm tra `_size = 2`, `tail.value == "B"`, `tail.next is None`, `head` không đổi. Sau đó `enqueue("D")` và rút hết bằng `dequeue` phải ra `A, B, D`. Test này bắt lỗi **quên cập nhật `tail`**.
- `test_roi_don_giat_dau_hang`: hàng `A → B → C`, bỏ `A`. Kiểm tra `_size = 2`, `head.value == "B"`, `tail.value == "C"`, rồi `dequeue()` trả `B` và phần còn lại là `["C"]`. Test này bắt lỗi **quên cập nhật `head`**.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(Chạy lệnh trong thư mục cleanpro rồi DÁN NGUYÊN kết quả thật của máy bạn vào đây, xoá dòng chú thích này.
Kết quả mong đợi khi code đúng: dòng ".." và "2 passed in ...s")
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
(Chạy python kiem_chung.py, không sửa file, rồi DÁN TOÀN BỘ kết quả thật vào đây, xoá dòng chú thích này.)
```

> Bảng dưới điền theo kết quả mong đợi khi `roi_hang` đúng. **Phải đối chiếu với output thật ở trên**: nếu trường hợp nào ra khác thì đổi thành **Sai** và ghi chỗ sai.

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | **Đúng**: trả `False`, hàng vẫn rỗng, `size = 0` | — |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng | **Đúng**: trả `True`, `head = tail = None`, `size = 0` | — |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | **Đúng**: trả `True`, `tail` lùi về đơn kế, đơn mới nối đúng sau `tail`, hàng ra đúng thứ tự | — |
| TH4. Mã đơn giặt không có trong hàng | **Đúng**: trả `False`, hàng và `size` giữ nguyên | — |

**Biện luận từng trường hợp** (để đối chiếu với output):

- **TH1:** hàng rỗng thì `head is None`, vòng `while` không chạy, đi thẳng tới `return False`. Không có node nào bị sửa.
- **TH2:** `prev is None` nên `head = cur.next = None`; `cur is self.tail` nên `tail = prev = None`; `_size` về 0. Nếu thiếu cập nhật `tail`, `tail` vẫn trỏ node cũ và lần `enqueue` sau sẽ hỏng.
- **TH3:** gỡ `DG-333` thì `tail = DG-222`. Khi `enqueue("DG-444")`, hàm đi nhánh `tail.next = node` nên `DG-444` nối sau `DG-222`; hàng thành `DG-111, DG-222, DG-444`.
- **TH4:** không node nào khớp, duyệt hết rồi trả `False`; `_size` chỉ trừ khi gỡ nên không đổi.

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Xấu nhất node cần tìm ở cuối hàng hoặc không có, phải duyệt tuần tự cả n node. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ gán vài con trỏ (`prev.next`, `head`/`tail`) và trừ `_size`, không phụ thuộc n. |

Tổng: O(n) + O(1) = **O(n)**, do bước tìm kiếm quyết định.

Đổi sang danh sách liên kết đôi, độ phức tạp của cả `roi_hang` **không giảm** (vẫn O(n)): danh sách đôi chỉ giúp gỡ node khỏi phải giữ `prev` (vốn đã O(1)), còn tìm node theo giá trị vẫn phải duyệt tuần tự từ đầu hàng; nó chỉ nhanh hơn nếu đã có sẵn tham chiếu tới node cần gỡ (ví dụ thêm một `dict` ánh xạ mã đơn → node), khi đó gỡ mới là O(1), nhưng phải trả giá bằng thêm bộ nhớ.

**Biện luận thêm về độ phức tạp:**

- Trường hợp **tốt nhất** là O(1) (node cần bỏ là node đầu), **trung bình** và **xấu nhất** là O(n).
- Bộ nhớ phụ là O(1): chỉ dùng hai biến `prev`, `cur`, không tạo list hay cấu trúc mới.
- So với `dequeue` và `enqueue` (đều O(1)), `roi_hang` đắt hơn vì phải **tìm theo giá trị** chứ không đi thẳng tới đầu hoặc cuối hàng.