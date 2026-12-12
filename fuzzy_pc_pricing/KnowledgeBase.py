"""
Module Cơ Sở Tri Thức & Bộ 45 Luật Mờ IF-THEN - NDQ Minh
Khảo sát thực tế thị trường linh kiện PC cũ tại Việt Nam (Chợ Tốt / VOZ F68).
"""

from MembershipFunction import TriangularMF, TrapezoidalMF
from FuzzyEngine import FuzzyVariable, FuzzyRule, MamdaniInferenceEngine


def build_knowledge_base() -> MamdaniInferenceEngine:
    """Khởi tạo Engine với 4 biến đầu vào, 1 biến đầu ra và 45 luật mờ."""
    engine = MamdaniInferenceEngine()

    # 1. Tuổi thọ sử dụng (0 - 5 năm)
    var_age = FuzzyVariable("age", 0.0, 5.0, unit="năm")
    var_age.add_term("new", TrapezoidalMF(0.0, 0.0, 0.5, 1.0))
    var_age.add_term("medium", TriangularMF(0.5, 1.8, 3.2))
    var_age.add_term("old", TrapezoidalMF(2.2, 3.5, 5.0, 5.0))
    engine.add_input_variable(var_age)

    # 2. Tình trạng ngoại quan (1 - 10 điểm)
    var_cond = FuzzyVariable("condition", 1.0, 10.0, unit="điểm")
    var_cond.add_term("worn", TrapezoidalMF(1.0, 1.0, 3.5, 5.5))
    var_cond.add_term("fair", TriangularMF(4.0, 6.5, 8.5))
    var_cond.add_term("like_new", TrapezoidalMF(7.5, 8.8, 10.0, 10.0))
    engine.add_input_variable(var_cond)

    # 3. Phân khúc hiệu năng (1 - 10 điểm)
    var_perf = FuzzyVariable("performance", 1.0, 10.0, unit="điểm")
    var_perf.add_term("low", TrapezoidalMF(1.0, 1.0, 3.5, 5.5))
    var_perf.add_term("mid", TriangularMF(3.5, 6.0, 8.0))
    var_perf.add_term("high", TrapezoidalMF(6.5, 8.2, 10.0, 10.0))
    engine.add_input_variable(var_perf)

    # 4. Bảo hành còn lại (0 - 36 tháng)
    var_war = FuzzyVariable("warranty", 0.0, 36.0, unit="tháng")
    var_war.add_term("none", TrapezoidalMF(0.0, 0.0, 1.0, 3.0))
    var_war.add_term("short", TriangularMF(1.0, 6.0, 15.0))
    var_war.add_term("long", TrapezoidalMF(12.0, 24.0, 36.0, 36.0))
    engine.add_input_variable(var_war)

    # Biến đầu ra: Tỷ lệ giữ giá (%)
    var_rate = FuzzyVariable("rate", 10.0, 100.0, unit="%")
    var_rate.add_term("very_cheap", TrapezoidalMF(10.0, 15.0, 20.0, 28.0))
    var_rate.add_term("cheap", TriangularMF(24.0, 37.0, 50.0))
    var_rate.add_term("medium", TriangularMF(45.0, 55.0, 68.0))
    var_rate.add_term("high", TriangularMF(60.0, 72.0, 85.0))
    var_rate.add_term("very_high", TrapezoidalMF(78.0, 88.0, 100.0, 100.0))
    engine.set_output_variable(var_rate)

    # Bộ 45 luật mờ IF-THEN
    rules_data = [
        # Hàng lướt / Like-new
        (1, {"age": "new", "condition": "like_new", "warranty": "long"}, "very_high", "Hàng lướt fullbox BH dài"),
        (2, {"age": "new", "condition": "like_new", "warranty": "short"}, "high", "Hàng lướt BH ngắn"),
        (3, {"age": "new", "condition": "fair", "warranty": "long"}, "high", "Mới mua hơi xước, BH dài"),
        (4, {"age": "new", "performance": "high", "condition": "like_new"}, "very_high", "Hàng khủng đời mới keng"),
        (5, {"age": "new", "performance": "mid", "condition": "like_new"}, "high", "Hàng phổ thông mới keng"),
        (6, {"age": "new", "condition": "like_new", "warranty": "none"}, "high", "Hàng xách tay vừa mua"),

        # Hàng trâu cày / Tã nát
        (7, {"condition": "worn", "warranty": "none", "performance": "low"}, "very_cheap", "Hàng tã nát yếu hết BH"),
        (8, {"age": "old", "condition": "worn"}, "very_cheap", "Hàng cổ tã nát"),
        (9, {"performance": "high", "condition": "worn"}, "cheap", "VGA khủng nát nghi cày coin thanh lý"),
        (10, {"condition": "worn", "warranty": "short"}, "cheap", "Hàng tã có shop bao test ngắn"),
        (11, {"age": "medium", "condition": "worn", "performance": "low"}, "very_cheap", "Máy cỏ dùng tã"),

        # Hàng quốc dân / Văn phòng
        (12, {"age": "medium", "condition": "fair", "performance": "mid"}, "medium", "Chuẩn văn phòng 2 năm"),
        (13, {"age": "medium", "condition": "like_new", "warranty": "short"}, "high", "Dùng 1.5 năm giữ gìn còn BH ít"),
        (14, {"age": "medium", "condition": "fair", "warranty": "short"}, "medium", "Hàng phổ thông gần hết BH"),
        (15, {"age": "medium", "performance": "high", "condition": "fair"}, "medium", "Linh kiện mạnh dùng 2 năm"),
        (16, {"age": "medium", "condition": "like_new", "performance": "high"}, "high", "Linh kiện mạnh giữ như mới"),
        (17, {"age": "medium", "performance": "low", "condition": "fair"}, "cheap", "Linh kiện yếu sau 2 năm"),

        # Hàng hết bảo hành
        (18, {"warranty": "none", "condition": "like_new", "age": "medium"}, "medium", "Hết BH đẹp nguyên tem"),
        (19, {"warranty": "none", "condition": "fair", "age": "medium"}, "cheap", "Hết BH xước xát"),
        (20, {"warranty": "none", "performance": "high", "age": "medium"}, "medium", "Khủng hết BH chạy tốt"),
        (21, {"warranty": "none", "performance": "low", "age": "medium"}, "very_cheap", "Hàng yếu hết BH"),

        # Hàng lâu năm / Đời sâu
        (22, {"age": "old", "performance": "low"}, "very_cheap", "Đồ cổ cấu hình yếu xuất hình"),
        (23, {"age": "old", "performance": "mid", "condition": "fair"}, "cheap", "Đồ 4 năm văn phòng chống cháy"),
        (24, {"age": "old", "performance": "high", "condition": "like_new"}, "medium", "Flagship cũ giữ gìn đẹp"),
        (25, {"age": "old", "performance": "high", "condition": "fair"}, "cheap", "Flagship cũ xước xát"),
        (26, {"age": "old", "warranty": "none", "performance": "mid"}, "cheap", "Đồ cũ hết BH thanh lý"),
        (27, {"age": "old", "warranty": "none", "condition": "worn"}, "very_cheap", "Đồ nát bán xác lấy linh kiện"),

        # Bảo hành dài ưu tiên
        (28, {"warranty": "long", "condition": "like_new"}, "very_high", "Hàng BH hãng > 2 năm"),
        (29, {"warranty": "long", "condition": "fair"}, "high", "BH dài dù có xước vỏ"),
        (30, {"warranty": "long", "performance": "high"}, "very_high", "Hàng cao cấp còn nguyên BH dài"),
        (31, {"warranty": "long", "performance": "mid"}, "high", "Hàng trung cấp còn BH dài"),
        (32, {"warranty": "long", "age": "medium"}, "high", "Linh kiện BH 5 năm dùng 2 năm"),

        # Các luật bảo vệ biên độ giá
        (33, {"performance": "low", "condition": "worn"}, "very_cheap", "Hiệu năng yếu lại còn tã"),
        (34, {"performance": "low", "condition": "like_new", "age": "new"}, "medium", "Cấu hình yếu đời mới"),
        (35, {"performance": "high", "age": "new", "warranty": "long"}, "very_high", "Flagship mới mua nguyên BH"),
        (36, {"performance": "mid", "age": "new", "warranty": "long"}, "high", "Mainboard/CPU quốc dân mới mua"),
        (37, {"age": "new", "condition": "worn"}, "cheap", "Mới mua nhưng rơi vỡ móp méo"),
        (38, {"age": "medium", "warranty": "long", "condition": "like_new"}, "high", "Hàng trưng bày lướt BH dài"),
        (39, {"performance": "mid", "condition": "worn", "warranty": "none"}, "very_cheap", "Máy cỏ tã nát"),
        (40, {"age": "old", "performance": "mid", "condition": "like_new"}, "cheap", "Máy cũ văn phòng đẹp không tì vết"),
        (41, {"performance": "high", "warranty": "short", "condition": "fair"}, "medium", "Đồ họa chiến game ổn áp"),
        (42, {"age": "medium", "performance": "low", "warranty": "none"}, "very_cheap", "Linh kiện cỏ trôi nổi"),
        (43, {"condition": "like_new", "age": "medium", "performance": "mid"}, "medium", "CPU/VGA đẹp đời cũ tầm trung"),
        (44, {"warranty": "none", "performance": "mid", "age": "medium", "condition": "like_new"}, "medium", "CPU i5 hết BH đẹp"),
        (45, {"age": "old", "performance": "low", "condition": "fair"}, "very_cheap", "Card chống cháy 4-5 năm"),
    ]

    for r_id, antes, cons, desc in rules_data:
        engine.add_rule(FuzzyRule(r_id, antes, cons, desc))

    return engine
