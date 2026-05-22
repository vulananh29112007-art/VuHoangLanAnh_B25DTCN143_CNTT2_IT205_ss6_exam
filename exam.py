# mức độ 1
price = float(input("Nhập đơn giá của sản phẩm: "))
quantity = int(input("Nhập số lượg mua: "))
total = price * quantity
if total >= 1000000:
    total = total * 0.9

print(f"Số tiền khách hàng cần thanh toán: {total}")

# mức độ 2
password = 12345
count = 0
while True:
    test = int(input("Nhập mật khẩu: "))
    
    if test != password:
        print("Mật khẩu sai, vui lòng nhập lại!")
        count += 1
        if count == 3:
            print("Tài khoản đã bị khóa!")
            break
        continue
    else:
        print("Đăng nhập thành công")
        break

# mức độ 3
total_product = 0
pass_container = 0

total_container = int(input("Nhập số lượng thùng hàng: "))
while True:
    if total_container <= 0:
        print("Số lượng thùng hàng không hợp lệ!")
        break
    else:
        for i in range(total_container):
            quantity_product_of_container = int(input(f"Nhập số lượng sản phẩm của thùng thứ {i+1}: "))
            if quantity_product_of_container < 0:
                print("Số lượng không hợp lệ, bỏ qua thùng này")
            elif quantity_product_of_container == 0:
                continue
            else:
                pass_container += 1
                total_product += quantity_product_of_container
    break

print(f"""
Tổng số thùng hàng hợp lệ đã đếm: {pass_container}
Tổng số lượng sản phẩm đã thu được: {total_product}
""")
    
