import os
import time

# --- CẤU HÌNH ---
ten_file_can_tao = r"C:\Users\phuon\Downloads\file_sieu_lon.txt"
so_luong_dong = 300000  
# Lưu ý: 300.000 dòng tương đương khoảng 15MB - 20MB văn bản.
# Muốn file to hơn, hãy tăng số này lên (ví dụ: 1.000.000 dòng ~ 60MB).

# --- XỬ LÝ ---
print(f"Dang khoi tao file: {ten_file_can_tao}...")
print(f"Vui long doi trong giay lat...")

start_time = time.time() # Bấm giờ

# Mở file để ghi (mode 'w')
with open(ten_file_can_tao, "w", encoding="utf-8") as f:
    for i in range(so_luong_dong):
        # Ghi nội dung lặp đi lặp lại vào file
        f.write(f"Dong thu {i}: Day la dong du lieu mau dung de test hieu nang Notepad++ tren Windows 10.\n")

end_time = time.time() # Dừng giờ

# --- KẾT QUẢ ---
size_mb = os.path.getsize(ten_file_can_tao) / (1024 * 1024)
print("-" * 30)
print(f"HOAN TAT! Da tao xong file.")
print(f"Ten file: {ten_file_can_tao}")
print(f"Dung luong: {size_mb:.2f} MB")
print(f"Thoi gian chay: {end_time - start_time:.2f} giay")
print("-" * 30)