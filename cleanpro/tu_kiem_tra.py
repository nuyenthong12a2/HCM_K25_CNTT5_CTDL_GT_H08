"""Tự kiểm tra nhanh các trường hợp cơ bản. Chạy trong thư mục cleanpro: python tu_kiem_tra.py
Đạt hết ở đây CHƯA CHẮC được đủ điểm: bài được chấm thêm với nhiều dữ liệu và trường hợp biên khác.
Không sửa file này.
"""


def kiem(ten, viec):
    try:
        viec()
        print("ĐẠT       ", ten)
    except Exception as loi:
        print("CHƯA ĐẠT  ", ten, "->", type(loi).__name__, loi)


def bang(nhan, mong, kq):
    assert kq == mong, f"{nhan} phải là {mong!r}, nhận được {kq!r}"


def k42():
    from hang_doi import LinkedQueue
    q = LinkedQueue()
    q.enqueue("DG-111")
    q.enqueue("DG-222")
    bang("size() sau 2 lần enqueue", 2, q.size())
    bang("dequeue() lần 1", "DG-111", q.dequeue())
    bang("size() sau 1 lần dequeue", 1, q.size())
    bang("dequeue() lần 2", "DG-222", q.dequeue())


def k43_huy():
    from lich_nhan import LichNhan
    lich = LichNhan()
    lich.dat_nhan("DG-111")
    lich.dat_nhan("DG-222")
    bang("huy_nhan(\"DG-111\")", True, lich.huy_nhan("DG-111"))
    bang("ds_nhan sau khi huỷ", ["DG-222"], lich.ds_nhan)
    bang("hoan_tac()", "DG-111", lich.hoan_tac())
    bang("ds_nhan sau khi hoàn tác thao tác huỷ", ["DG-111", "DG-222"], lich.ds_nhan)


def k43_dat():
    from lich_nhan import LichNhan
    lich = LichNhan()
    lich.dat_nhan("DG-111")
    lich.dat_nhan("DG-222")
    bang("hoan_tac()", "DG-222", lich.hoan_tac())
    bang("ds_nhan sau khi hoàn tác thao tác đặt lịch", ["DG-111"], lich.ds_nhan)


def k45a():
    from de_quy import tong_kg
    bang("tong_kg([5, 3, 8])", 16, tong_kg([5, 3, 8]))
    bang("tong_kg([7])", 7, tong_kg([7]))


def k45b():
    from de_quy import la_doi_xung
    bang("la_doi_xung(\"CPC\")", True, la_doi_xung("CPC"))
    bang("la_doi_xung(\"CP\")", False, la_doi_xung("CP"))


def k44_lam_lai():
    from lich_nhan import LichNhan
    lich = LichNhan()
    lich.dat_nhan("X1")
    lich.dat_nhan("X2")
    bang("hoan_tac()", "X2", lich.hoan_tac())
    bang("lam_lai() sau khi hoàn tác thao tác đặt lịch", "X2", lich.lam_lai())
    bang("ds_nhan sau khi làm lại", ["X1", "X2"], lich.ds_nhan)
    bang("hoan_tac() ngay sau khi làm lại", "X2", lich.hoan_tac())
    bang("ds_nhan sau khi hoàn tác lần nữa", ["X1"], lich.ds_nhan)
    lich.dat_nhan("X3")
    bang("lam_lai() sau thao tác mới dat_nhan(\"X3\")", None, lich.lam_lai())
    bang("ds_nhan cuối ví dụ", ["X1", "X3"], lich.ds_nhan)


def k44_xen_ke():
    from lich_nhan import LichNhan
    lich = LichNhan()
    for bs in ["X1", "X2", "X3"]:
        lich.dat_nhan(bs)
    lich.huy_nhan("X1")
    lich.hoan_tac()
    lich.hoan_tac()
    bang("ds_nhan sau 2 lần hoàn tác", ["X1", "X2"], lich.ds_nhan)
    bang("lam_lai() lần 1", "X3", lich.lam_lai())
    bang("lam_lai() lần 2 (làm lại thao tác huỷ)", "X1", lich.lam_lai())
    bang("ds_nhan sau 2 lần làm lại", ["X2", "X3"], lich.ds_nhan)
    bang("hoan_tac() sau khi làm lại", "X1", lich.hoan_tac())
    bang("ds_nhan cuối cùng", ["X1", "X2", "X3"], lich.ds_nhan)


def k46():
    from hang_doi import LinkedQueue
    q = LinkedQueue()
    for bs in ["DG-111", "DG-222", "DG-333"]:
        q.enqueue(bs)
    bang("roi_hang(\"DG-222\")", True, q.roi_hang("DG-222"))
    bang("to_list() sau khi đơn giặt giữa rời hàng", ["DG-111", "DG-333"], q.to_list())


print("--- PHA 1 ---")
kiem("4.2 LinkedQueue: enqueue, dequeue, size", k42)
kiem("4.3 LichNhan: huy_nhan rồi hoan_tac", k43_huy)
kiem("4.3 LichNhan: dat_nhan rồi hoan_tac", k43_dat)
kiem("4.4 LichNhan: ví dụ trong đề (làm lại, hoàn tác sau khi làm lại, thao tác mới)", k44_lam_lai)
kiem("4.4 LichNhan: hoàn tác, làm lại xen kẽ với thao tác huỷ", k44_xen_ke)
kiem("4.5.a tong_kg", k45a)
kiem("4.5.b la_doi_xung với 2 mã ví dụ (chưa thử mã độ dài chẵn: tự thử theo đề)", k45b)
print("--- PHA 2 ---")
kiem("4.6 roi_hang: đơn giặt ở giữa hàng (các trường hợp biên: chạy kiem_chung.py)", k46)
