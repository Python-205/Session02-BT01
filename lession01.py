print("-- HỆ THỐNG BỆNH VIỆN")

heart_rate = int(input("Hãy Nhập Vào Nhịp tim của bệnh nhân:"))
if(heart_rate >120):
    print(" Nguy kịch, cấp cứu ngay")
elif(heart_rate >100):
    print("Bất thường, cần theo dõi sát")
elif(heart_rate <60):
    print("Nhịp tim chậm, cần kiểm tra thêm")
else:
    print("Ổn định, chờ theo thứ tự")