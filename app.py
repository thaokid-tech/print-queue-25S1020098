GIA_TRANG = 1800
TRANG_TOI_DA = 20
giay_con = 30
hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi

def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True

def xem_hang_doi():
    tong_trang = 0
    for idx, lenh in enumerate(hang_doi, 1):
        print(f"STT: {idx} | MSSV: {lenh['ma_sv']} | Số trang: {lenh['so_trang']}")
        tong_trang += lenh["so_trang"]
    return tong_trang

def in_tiep():
    global giay_con
    if not hang_doi or giay_con < hang_doi["so_trang"]:
        return -1
    lenh = hang_doi.pop(0)
    giay_con -= lenh["so_trang"]
    return lenh["so_trang"] * GIA_TRANG

if __name__ == "__main__":
    print("Hàng đợi in phòng máy")