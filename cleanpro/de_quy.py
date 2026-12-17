"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_kg(ds_kg):
    """Tổng số kg đồ trong list ds_kg, tính bằng đệ quy.
    Ví dụ: tong_kg([5, 3, 8]) trả 16; tong_kg([]) trả 0."""
    # HOAN_THIEN
    if len(ds_kg) == 0 : 
        return 0 
    return ds_kg[0] + tong_kg(ds_kg[1:])



def la_doi_xung(ma):
    """Mã giảm giá đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("CPC") trả True; la_doi_xung("CP") trả False."""
    # SUA_LOI
    if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
