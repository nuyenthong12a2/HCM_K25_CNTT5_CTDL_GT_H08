"""Mục 4.3 và 4.4: danh sách lịch nhận đồ trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichNhan:
    def __init__(self):
        self.ds_nhan = []              # mã đơn giặt theo thứ tự đặt trong lịch nhận đồ
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_nhan(self, ma_don_giat):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã đơn giặt vào cuối danh sách, ghi ("dat", ma_don_giat).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        self.ds_nhan.append(ma_don_giat)
        self._lich_su.push(("dat", ma_don_giat))
        # HOAN_THIEN (Mục 4.4)

    def huy_nhan(self, ma_don_giat):
        """Huỷ lần xuất hiện đầu tiên của ma_don_giat, ghi ("huy", ma_don_giat, vi_tri), trả True.
        Không có thì trả False, không ghi gì.
        Mục 4.4: huỷ thành công thì xoá hết các thao tác đang chờ làm lại."""
        # HOAN_THIEN
        if ma_don_giat not in self.ds_nhan:
            return False 
        else: 
            vi_tri = self.ds_nhan.index[ma_don_giat]
            del self.ds_nhan[vi_tri].pop()
            self._lich_su.push(("huy",ma_don_giat,vi_tri))
            return True

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trạng thái trước thao tác đó, trả về mã đơn giặt.
        Không có thao tác nào thì trả None.
        Mục 4.4: đẩy bộ thao tác vừa bỏ vào _lam_lai."""
        # HOAN_THIEN
        if self._lich_su.is_empty():
            return None 
        thao_tac = self._lich_su.pop()
        
        if thao_tac[0] == "dat":
            ma_don_giat = thao_tac[1]
            self.ds_nhan.pop()
        else: 
            ma_don_giat = thao_tac[1]
            vi_tri = thao_tac[2]
            self.ds_nhan.insert(vi_tri,ma_don_giat)
            self._lam_lai.push(thao_tac)
            
            

    def lam_lai(self):
        """Mục 4.4. Làm lại thao tác ở đỉnh _lam_lai trực tiếp trên ds_nhan (không gọi dat_nhan, huy_nhan),
        đẩy chính bộ đó vào _lich_su một lần, trả về mã đơn giặt. _lam_lai rỗng thì trả None."""
        # HOAN_THIEN
        if self._lam_lai.is_empty():
            return None 
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "dat":
            ds_nhan = thao_tac[1]
            self.ds_nhan.append(ds_nhan)
        else:
            ds_nhan = thao_tac[1]
            vi_tri = thao_tac[2]
        self._lich_su.push(thao_tac)
        
