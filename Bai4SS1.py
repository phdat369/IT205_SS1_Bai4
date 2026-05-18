# Phân tích 
# Đầu tiên đầu vào chúng ta cần nhập vào 3 biến và ép chuỗi phù hợp với nó  
# Với biến mã bệnh nhân thì chúng ta vẫn để nguyên vì nó vẫn là chuỗi còn về nhiệt độ cơ thể thì chúng ta phải để là float, nhịp tim thì để là int 
# Để ép kiểu thì chúng ta đặt kiểu dữ liệu trước input 

# Viết code 

code_id = input("Nhập mã bệnh nhân: ")
nhiet_do = float(input("Nhập nhiệt độ cơ thể: "))
nhip_tim = int(input("Nhập nhịp tim: ")) 

print("--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---") 
print("Mã bệnh nhân: ",code_id)
print(f"Nhiệt độ cơ thể: {nhiet_do} độ C")
print(f"Nhịp tim: {nhip_tim} nhịp/phút")