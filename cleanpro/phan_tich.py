"""Mục 4.1: các hàm có sẵn của hệ thống tiệm CleanPro. Không sửa file này.

Mỗi đơn giặt là một dict, ví dụ {"ma_don_giat": "DG-305", "loai": "Chăn", "kg": 5}.
n là số đơn giặt trong danh sách.
"""


def tim_don_giat(ds_don_giat, ma_don_giat):
    """Trả về chỉ số của đơn giặt có mã đơn giặt ma_don_giat, không có thì trả None."""
    for i in range(len(ds_don_giat)):
        if ds_don_giat[i]["ma_don_giat"] == ma_don_giat:
            return i
    return None


def loc_trung(ds_don_giat):
    """Trả về list mã đơn giặt, bỏ các mã đơn giặt bị ghi trùng, giữ thứ tự lần xuất hiện đầu tiên."""
    ket_qua = []
    for don_giat in ds_don_giat:
        if don_giat["ma_don_giat"] not in ket_qua:
            ket_qua.append(don_giat["ma_don_giat"])
    return ket_qua


def goi_het(ds_cho):
    """Gọi lần lượt từng đơn giặt ở đầu danh sách chờ vào máy giặt cho đến khi hết đơn giặt."""
    da_goi = []
    while len(ds_cho) > 0:
        don_giat = ds_cho.pop(0)
        da_goi.append(don_giat["ma_don_giat"])
    return da_goi
