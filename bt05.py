print("=" * 60)
print("   CHÀO MỪNG ĐẾN VỚI KIOSK TỰ PHỤC VỤ - SỨC KHỎE VÀNG")
print("=" * 60)

print("\n[Vui lòng nhập các thông tin dưới đây theo đúng ví dụ]")

patient_name = input("- Nhập Họ và Tên của bạn (VD: Nguyen Van A): ").strip().title()
patient_age_str = input("- Nhập Tuổi của bạn (VD: 45): ").strip()
spo2_level_str = input("- Nhập Nồng độ oxy trong máu SpO2 (%) (VD: 98.5): ").strip()
heart_rate_str = input("- Nhập Nhịp tim của bạn (nhịp/phút) (VD: 85): ").strip()
has_insurance = input("- Bạn có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ").strip().lower()

if not (patient_age_str.isdigit() and spo2_level_str.replace('.', '', 1).isdigit() and heart_rate_str.isdigit()):
    print("\n[LỖI] Dữ liệu nhập vào không hợp lệ! Vui lòng chỉ nhập số cho Tuổi, SpO2 và Nhịp tim.")
else:
    patient_age = int(patient_age_str)
    spo2_level = float(spo2_level_str)
    heart_rate = int(heart_rate_str)

    if spo2_level < 90 or heart_rate > 120:
        triage_status = "ĐỎ (Cấp cứu khẩn - Vui lòng di chuyển ngay vào phòng Cấp cứu!)"
    elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
        triage_status = "VÀNG (Theo dõi sát - Vui lòng ngồi chờ tại khu vực ưu tiên)"
    else:
        triage_status = "XANH (Khám thường - Chỉ số an toàn, vui lòng chờ gọi tên)"

    base_fee = 500000
    
    if patient_age < 6 or patient_age >= 80:
        final_fee = 0
        fee_note = "Miễn phí 100% (Theo chính sách độ tuổi)"
    elif has_insurance == 'yes':
        final_fee = int(base_fee * 0.5)
        fee_note = "Giảm 50% (Đã áp dụng thẻ BHYT)"
    else:
        final_fee = base_fee
        fee_note = "Thu 100% (Không có BHYT)"

    print("\n" + "=" * 60)
    print("                 PHIẾU KHÁM BỆNH ĐIỆN TỬ")
    print("=" * 60)
    print(f"Họ và tên bệnh nhân : {patient_name}")
    print(f"Tuổi                : {patient_age}")
    print(f"Chỉ số sinh hiệu    : SpO2 {spo2_level}% | Nhịp tim {heart_rate} bpm")
    print("-" * 60)
    print(f">> PHÂN LUỒNG       : {triage_status}")
    print(f">> TẠM ỨNG VIỆN PHÍ : {final_fee:,} VNĐ ({fee_note})")
    print("=" * 60)

    print("\n[SYSTEM LOG] Biến dữ liệu & Định dạng trong bộ nhớ:")
    print(f"- patient_name  : {type(patient_name)} = '{patient_name}'")
    print(f"- patient_age   : {type(patient_age)} = {patient_age}")
    print(f"- spo2_level    : {type(spo2_level)} = {spo2_level}")
    print(f"- heart_rate    : {type(heart_rate)} = {heart_rate}")
    print(f"- has_insurance : {type(has_insurance)} = '{has_insurance}'")
    print("-" * 60)