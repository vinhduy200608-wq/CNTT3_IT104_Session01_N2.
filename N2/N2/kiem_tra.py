"""Bài N2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "N2")
k.bo_khung(tieu_de="Góc đồ cũ sinh viên")
k.dong_the()
k.long_nhau()
k.khong_dung()
k.dan_y([(1, "Bán xe đạp cũ")])
k.anh("images/xe-dap.png", "Ảnh xe", goc=(400, 300), rong=320)
k.chu_rieng("XD-07", "b", "Mã tin XD-07 được làm cho dễ thấy (không mang nghĩa quan trọng)")
k.chu_rieng("Chỉ nhận tiền mặt", "strong", "Cụm \"Chỉ nhận tiền mặt\" được đánh dấu là nội dung quan trọng")
k.noi_dung("Xe đạp phổ thông màu xanh lá, đã đi hai năm, vừa thay lốp.", "p", "Câu mô tả xe nằm trong một đoạn văn")
k.noi_dung("Xe nhẹ, phanh ăn, đi học rất ổn.", "blockquote", "Lời nhận xét của người mua trước được đánh dấu là trích dẫn")
k.lien_ket("Xem bản đồ điểm hẹn", "Liên kết bản đồ: đúng địa chỉ, mở ở tab mới",
           href="https://example.com/ban-do/ky-tuc-xa-khu-b", tab_moi=True)
k.lien_ket("Xem các tin khác của góc đồ cũ", "Liên kết tin khác: đúng địa chỉ, mở ngay tab hiện tại",
           href="https://example.com/goc-do-cu", tab_moi=False)
k.moi_anh_va_lien_ket()
k.ket_luan()
