import time

# n = 5
# print("--- 1. Tam giác vuông ---")
# for i in range(1, n + 1):
#     print("* " * i)

# n = 5
# print("\n--- 2. Tam giác vuông ngược ---")
# for i in range(n, 0, -1):
#     print("* " * i)

# n = 5
# print("\n--- 3. Kim tự tháp ---")
# for i in range(1, n + 1):
#     # In khoảng trắng trước, sau đó in dấu sao
#     print(" " * (n - i) + "* " * i)
    
# n = 5
# print("\n--- 4. Hình thoi ---")
# # Nửa trên (như kim tự tháp)
# for i in range(1, n + 1):
#     print(" " * (n - i) + "* " * i)

# # Nửa dưới (kim tự tháp ngược, bắt đầu từ n-1)
# for i in range(n - 1, 0, -1):
#     print(" " * (n - i) + "* " * i)
    
# n = 5
# print("\n--- 5. Hình vuông rỗng ruột ---")
# for i in range(n):
#     # Dòng đầu và dòng cuối in full sao
#     if i == 0 or i == n - 1:
#         print("* " * n)
#     # Các dòng ở giữa in sao ở 2 đầu, khoảng trắng ở giữa
#     else:
#         # "  " (2 dấu cách) tương ứng với độ rộng của "* "
#         print("* " + "  " * (n - 2) + "* ")

# while True:
#     '''
#         > 8: Sinh viên giỏi
#         > 5: Sinh viên khá
#         > 3: Sinh viên trung bình
#         < 3: Sinh viên yếu
#         0 - 10 => Yêu cầu nhập lại
#     '''
#     user_input = int(input("Nhập vào điểm: "))
    
#     if user_input < 0 or user_input > 10:
#         print("Yêu cầu nhập lại!!!")
#         continue

#     if user_input >= 8:
#         print("Sinh viên giỏi")
#         break
    
#     elif user_input >= 5:
#         print("Sinh viên khá")
#         break
        
#     elif user_input >= 3:
#         print("Sinh viên trung bình")
#         break
    
#     else:
#         print("Sinh viên yếu")
#         break

'''
    - if => Kiểm tra điều kiện, nếu đúng thì chạy, sai thì không chạy
    - else => Kiểm tra nếu if ở trên chạy, thì nó không chạy
'''

# for i in range(3):
#     print("-"*50)
#     for i in range(5):
#         print(i)
#         if i == 2:
#             break
        
#     print(i)

'''
     *
    **
   ***
  ****
 *****
'''

# Hình vuông bên phải
# for row in range(5):
#     print(" " * (5 - row - 1) + "*" * (row + 1))

# Kim tự tháp

'''
        *
       ***
      *****
     *******
'''
# print("    *    ")
# print("   * *   ")
# print("  * * *  ")
# print(" * * * * ")
# print("* * * * *")

height = 5

rect = ""

# for row in range(1, height + 1):
#     print(" " * (height - row) + "* " * row)
#     time.sleep(1)

# Ngôi sao 5 cánh

