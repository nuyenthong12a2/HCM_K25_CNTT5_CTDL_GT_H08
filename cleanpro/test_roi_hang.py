"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def _lay_het(q):
    """Rút hết phần tử bằng dequeue để kiểm tra thứ tự còn lại."""
    kq = []
    while q._size > 0:
        kq.append(q.dequeue())
    return kq


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    for ma in ("A", "B", "C"):
        q.enqueue(ma)

    
    assert q.roi_hang("C") is True
    assert q._size == 2
    assert q.head.value == "A"
    assert q.tail.value == "B"          
    assert q.tail.next is None          

  
    q.enqueue("D")
    assert q._size == 3
    assert q.tail.value == "D"
    assert _lay_het(q) == ["A", "B", "D"]


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    for ma in ("A", "B", "C"):
        q.enqueue(ma)

  
    assert q.roi_hang("A") is True
    assert q._size == 2
    assert q.head.value == "B"          
    assert q.tail.value == "C"       

  
    assert q.dequeue() == "B"
    assert _lay_het(q) == ["C"]