# Phân tích lỗi
# 1
# delivery_orders.insert(0, "GE000")
# Danh sách:
# ['GE000', 'GE001', 'GE002', 'GE003-CANCEL', 'GE004']
# 2
# delivery_orders[1] = "GE002-UPDATED"
# Sai vì index 1 là "GE001", không phải "GE002"
# 3
# Sau khi chèn "GE000":
# "GE002" ở index 2
# 4
# delivery_orders.remove(3)
# Lỗi vì remove() xóa theo giá trị, trong danh sách không có giá trị 3
# 5
# remove() xóa theo:
# Giá trị
# 6
# Xóa "GE003-CANCEL":
# delivery_orders.remove("GE003-CANCEL")
# 7
# pop():
# Xóa phần tử
# Trả về phần tử vừa xóa
# 8
# Lỗi vì:
# transferred_order
# chưa được khai báo
# 9
# Lưu giá trị trả về của pop():
# transferred_order = delivery_orders.pop()

delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)