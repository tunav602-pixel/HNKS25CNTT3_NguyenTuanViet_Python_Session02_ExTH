import sys
from datetime import datetime

try:
    surcharge_rate = 0.1
    health_status = ""
    priority_level = ""
    patient_name = input("Nhập tên bệnh nhân (Vui lòng không để trống): ").strip()
    if patient_name == "":
        print("Tên bệnh nhân không được để trống!")
        sys.exit()

    birth_year = int(input(
        "Nhập năm sinh (1900 đến năm hiện tại): "
    ))

    current_year = datetime.now().year

    if birth_year < 1900 or birth_year > current_year:
        print("Năm sinh không hợp lệ!")
        sys.exit()

    sick_days = int(input(
        "Nhập số ngày bị bệnh (Vui lòng nhập số >= 0): "
    ))
    if sick_days < 0:
        print("Số ngày bị bệnh không hợp lệ!")
        sys.exit()
    body_temperature = float(input(
        "Nhập nhiệt độ cơ thể (30°C - 45°C): "
    ))
    if body_temperature < 30 or body_temperature > 45:
        print("Nhiệt độ cơ thể không hợp lệ!")
        sys.exit()
    examination_cost = float(input(
        "Nhập chi phí khám (Vui lòng nhập số > 0): "
    ))
    if examination_cost <= 0:
        print("Chi phí khám phải lớn hơn 0!")
        sys.exit()
except ValueError:
    print("Dữ liệu nhập không đúng định dạng!")
    sys.exit()

patient_age = current_year - birth_year
surcharge_fee = examination_cost * surcharge_rate
total_cost = examination_cost + surcharge_fee

if body_temperature > 38 and sick_days > 3:
    health_status = "Nguy hiểm"
elif body_temperature > 38:
    health_status = "Sốt cao"
elif body_temperature > 37.5:
    health_status = "Sốt nhẹ"
else:
    health_status = "Bình thường"

if health_status == "Nguy hiểm":
    if patient_age > 60:
        priority_level = "Cấp cứu"
    else:
        priority_level = "Ưu tiên cao"
else:
    priority_level = "Bình thường"

cost_level = "Cao" if total_cost > 500000 else "Thấp"

print("--- KẾT QUẢ ---")
print(f"Tên: {patient_name}")
print(f"Tuổi: {patient_age}")
print(f"Nhiệt độ: {body_temperature} °C")
print(f"Số ngày bệnh: {sick_days}")
print(f"Tình trạng: {health_status}")
print(f"Mức độ ưu tiên: {priority_level}")
print(f"Tổng chi phí: {total_cost} VND")
print(f"Mức chi phí: {cost_level}")