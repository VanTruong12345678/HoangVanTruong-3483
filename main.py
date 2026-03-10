def tinh_tong_danh_sach(numbers_str):
    try:
        # Chuyển chuỗi nhập vào thành danh sách số thực (float)
        numbers = [float(x) for x in numbers_str.split()]
        
        if not numbers:
            return "Danh sách trống, không có gì để tính!"
            
        ket_qua = sum(numbers)
        return ket_qua
    except ValueError:
        return "Lỗi: Vui lòng chỉ nhập số, các số cách nhau bởi dấu cách."

# --- Chương trình chính ---
print("--- CHƯƠNG TRÌNH TÍNH TỔNG TỰ ĐỘNG ---")
input_data = input("Nhập các số bạn muốn cộng (ví dụ: 10 5.5 20): ")

tong = tinh_tong_danh_sach(input_data)

print(f"==> Kết quả cuối cùng: {tong}")