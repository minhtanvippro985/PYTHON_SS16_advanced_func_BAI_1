patient_diagnoses = ["Sốt Xuất Huyết"]
def add_diagnosis(raw_diagnosis, current_list):
    # phần chuẩn hóa dữ liệu bị sai , chưa đặt lại , khiến cho chưa được chuẩn hóa
    raw_diagnosis = raw_diagnosis.strip().title()
    # Extend chỉ là dùng list này chèn vào list kia 

    current_list.append(raw_diagnosis)
    # nên dùng append
    return current_list

new_diagnosis = "  viEm phE QUan  "

updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)