blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]
def display_inventory(inventory):
    print("--- DANH SÁCH KHO MÁU ---")
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return
    print(f"{'Mã Túi':<6} | {'Người Hiến':<20} | {'Nhóm Máu':<10} | {'Thể Tích':<10} | {'Ngày Hết Hạn':<10}")
    total_volume = 0
    for index in inventory:
        temp, blood_V, blood_date = index.rsplit("-", 2)
        blood_id, blood_name, blood_type = temp.split("-", 2)
        print(f"{blood_id:<6} | {blood_name:<20} | {blood_type:<10} | {blood_V:<10} | {blood_date:<10}")
        total_volume += int(blood_V)
    print("-" * 70)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")
def add_blood_bag(inventory):
    print("--- NHẬP TÚI MÁU MỚI ---")
    while True:
        add_blood_id = input("Nhập mã túi máu mới: ").strip().upper()
        is_duplicate = False
        for index in inventory:
            blood_id = index.split("-",1)[0]
            if blood_id == add_blood_id:
                is_duplicate = True
                break
        if is_duplicate:
            print(f"Lỗi: Mã túi máu {add_blood_id} đã tồn tại! Vui lòng nhập mã khác.")
            continue
        else:
            break
    while True:
        add_name = input("Nhập tên người hiến: ").strip().title()
        if not add_name:
            print("Lỗi: Tên người hiến không được để trống!")
            continue
        break
    while True:
        add_blood_type = input("Nhập nhóm máu: ").strip().upper()
        if not add_blood_type:
            print("Nhóm máu ko đc rỗng")
            continue
        break
    while True:
        add_blood_V = input("Nhập thễ tích túi máu: ")
        if not add_blood_V:
            print("Thể tích ko được rỗng")
            continue
        if not add_blood_V.isdigit() or int(add_blood_V) <= 0:
            print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
            continue
        break
    while True:
        add_blood_date = input("Nhập ngày hết hạn: ")
        if not add_blood_date:
            print("Ngày hết hạn ko được rỗng!")
            continue
        break
    new_bag = "-".join([add_blood_id,add_name,add_blood_type,add_blood_V,add_blood_date])
    inventory.append(new_bag)
    print(f"Thành công: Đã nhập túi máu {add_blood_id} vào kho!")
def update_expiry(inventory):
    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    blood_id_change = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    for i, blood_bag in enumerate(inventory):
        blood_id = blood_bag.split("-", 1)[0]
        if blood_id == blood_id_change:
            while True:
                new_expiry = input("Nhập ngày hết hạn mới (DD/MM/YYYY): ").strip()
                if not new_expiry:
                    print("Ngày hết hạn không được để trống!")
                    continue
                break
            temp_list = blood_bag.split("-")
            temp_list[4] = new_expiry
            inventory[i] = "-".join(temp_list)
            print(f"Thành công: Đã cập nhật ngày hết hạn của {blood_id_change}.")
            return
    print(f"Lỗi: Không tìm thấy túi máu có mã {blood_id_change}!")
def remove_blood_bag(inventory):
    print("--- XUẤT / HỦY TÚI MÁU ---")
    blood_id_remove = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    for i, blood_bag in enumerate(inventory):
        blood_id = blood_bag.split("-", 1)[0]
        if blood_id == blood_id_remove:
            inventory.pop(i)
            print(f"Thành công: Đã xuất/hủy túi máu {blood_id_remove}.")
            return
    print(f"Lỗi: Không tìm thấy túi máu có mã {blood_id_remove}!")
def main():
    while True:
        print("""=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình 
======================================== """)
        choice = input("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                display_inventory(blood_inventory)
            case "2":
                add_blood_bag(blood_inventory)
            case "3":
                update_expiry(blood_inventory)
            case "4":
                remove_blood_bag(blood_inventory)
            case "5":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
main()