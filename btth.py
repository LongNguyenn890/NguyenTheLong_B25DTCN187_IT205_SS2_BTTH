from datetime import datetime
patient_name = input('Nhập tên: ')
yob = int(input('Nhập năm sinh: '))
day_of_sick = int(input('Nhập số ngày bị bệnh: '))
body_temp = float(input('Nhập nhiệt độ cơ thể: '))
fee = float(input("Nhập chi phí khám: "))

if patient_name == '' or (yob < 1900 or yob > datetime.now().year) or day_of_sick < 0 or (body_temp < 30 or body_temp > 45) or fee < 0:
    print('Dữ liệu ko hợp lệ')
else:
    age = (datetime.now().year) - yob
    extra_fee = fee * 0.1
    total_fee = fee + extra_fee

    health_condition = ''

    if body_temp > 38 and day_of_sick > 3:
        health_condition = 'Nguy hiểm'
    elif body_temp > 38:
        health_condition = 'Sốt cao'
    elif body_temp > 37.5:
        health_condition = 'Sốt nhẹ'
    else:
        health_condition = 'Bình thường'

    priority_level = ''

    if health_condition == 'Nguy hiểm':
        if age > 60:
            priority_level = 'Cấp cứu'
        else:
            priority_level = 'Ưu tiên cao'
    else:
        priority_level = 'Bình thường'

    cost_level = 'Cao' if total_fee > 500_000 else 'Thấp'

    print('--- Kết quả ---')
    print(f'Tên: {patient_name}')
    print(f'Tuổi: {age}')
    print(f'Nhiệt độ: {body_temp}')
    print(f'Số ngày bệnh: {day_of_sick}')
    print('\n')
    print(f'Tình trạng: {health_condition}')
    print(f'Mức độ ưu tiên: {priority_level}')
    print('\n')
    print(f'Tổng chi phí: {total_fee}')
    print(f'Mức chi phí: {cost_level}')