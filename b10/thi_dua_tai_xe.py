"""Bảng thi đua tài xế FUTA: xếp nhiều tiêu chí bằng sorted, key và tính ổn định."""

import sys

RULES = ("thi đua", "danh bạ")


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def valid_drivers(drivers):
    """Trả (list tài xế hợp lệ, list thông báo bỏ qua); điểm phải từ 0 đến 5, số chuyến không âm."""
    valid = []
    skipped = []

    for driver in drivers:
        code, _, trips, score = driver
        if not 0 <= score <= 5:
            skipped.append(f"Bỏ qua {code}: điểm {score}")
        elif trips < 0:
            skipped.append(f"Bỏ qua {code}: số chuyến {trips}")
        else:
            valid.append(driver)

    return valid, skipped


def rank_drivers(drivers, rule):
    """List mã tài xế theo quy tắc; quy tắc sai trả thông báo "Quy tắc không hợp lệ: ..."."""
    normalized_rule = normalize(rule)
    if normalized_rule not in RULES:
        return f"Quy tắc không hợp lệ: {normalized_rule}"

    if normalized_rule == "thi đua":
        # Các số đổi dấu để điểm và số chuyến giảm dần, còn mã vẫn tăng dần.
        ordered = sorted(drivers, key=lambda driver: (-driver[3], -driver[2], driver[0]))
    else:
        # Sắp mã tăng dần trước; lượt tên giảm dần ổn định giữ mã ở thứ tự tăng khi trùng tên.
        by_code = sorted(drivers, key=lambda driver: driver[0])
        ordered = sorted(by_code, key=lambda driver: driver[1], reverse=True)

    return [driver[0] for driver in ordered]


def board(drivers, rule, k):
    """Bảng k dòng "1. TX098 Hưng 4.9 điểm, 61 chuyến" sau khi bỏ bản ghi lỗi, rồi các dòng "Bỏ qua ..."."""
    normalized_rule = normalize(rule)
    if normalized_rule not in RULES:
        return [f"Quy tắc không hợp lệ: {normalized_rule}"]

    valid, skipped = valid_drivers(drivers)
    ranked_codes = rank_drivers(valid, normalized_rule)
    drivers_by_code = {driver[0]: driver for driver in valid}
    ranked_drivers = [drivers_by_code[code] for code in ranked_codes]

    lines = []
    for position, (code, name, trips, score) in enumerate(ranked_drivers[:max(0, k)], start=1):
        lines.append(f"{position}. {code} {name} {score} điểm, {trips} chuyến")

    return lines + skipped


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    drivers = [("TX204", "Minh", 52, 4.8), ("TX117", "Khang", 61, 4.9), ("TX309", "Long", 48, 4.8),
               ("TX150", "Minh", 52, 4.8), ("TX221", "Tâm", 40, 4.6), ("TX098", "Hưng", 61, 4.9),
               ("TX999", "Phúc", 30, 5.5)]
    print("\n".join(board(drivers, "Thi đua", 4)))
    print("Danh bạ:", rank_drivers(valid_drivers(drivers)[0], " danh bạ "))
    print(board(drivers, "doanh thu", 3))
    print(len(board(drivers, "thi đua", 0)), len(board(drivers, "thi đua", 99)))
