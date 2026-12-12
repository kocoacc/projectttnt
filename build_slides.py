import sys
import os

# Add local vendor to sys.path to use python-pptx
current_dir = os.path.dirname(os.path.abspath(__file__))
vendor_dir = os.path.join(current_dir, ".vendor")
if os.path.exists(vendor_dir):
    sys.path.insert(0, vendor_dir)

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# -------------------------------------------------------------
# COLOR PALETTE DEFINITION (Modern Academic / Tech Slate Theme)
# -------------------------------------------------------------
NAVY_DARK = RGBColor(11, 19, 43)      # #0B132B - Deep Midnight
NAVY_PRIMARY = RGBColor(15, 23, 42)   # #0F172A - Slate Dark / Header Text
BLUE_ACCENT = RGBColor(29, 78, 216)   # #1D4ED8 - Royal Blue
CYAN_ACCENT = RGBColor(14, 165, 233)  # #0EA5E9 - Electric Cyan
TEAL_ACCENT = RGBColor(13, 148, 136)  # #0D9488 - Teal
AMBER_ACCENT = RGBColor(217, 119, 6)  # #D97706 - Amber Warm
BG_LIGHT = RGBColor(248, 250, 252)    # #F8FAFC - Ultra Light Slate
CARD_BG = RGBColor(255, 255, 255)     # #FFFFFF - Crisp White
CARD_BORDER = RGBColor(226, 232, 240) # #E2E8F0 - Soft Slate Border
TEXT_MUTED = RGBColor(71, 85, 105)    # #475569 - Muted Slate
TEXT_LIGHT = RGBColor(241, 245, 249)  # #F1F5F9 - White/Slate Light
CODE_BG = RGBColor(30, 41, 59)        # #1E293B - Dark Code Box
CARD_HEADER_BG = RGBColor(241, 245, 249)

TOTAL_SLIDES = 30

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def set_slide_background(slide, color):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = color
        bg.line.fill.background()
        return bg

    def add_header(slide, category, title, subtitle=None):
        # Category badge
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.45), Inches(3.2), Inches(0.35))
        badge.fill.solid()
        badge.fill.fore_color.rgb = RGBColor(238, 242, 255)
        badge.line.color.rgb = RGBColor(199, 210, 254)
        badge.line.width = Pt(1)
        tf_b = badge.text_frame
        tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
        p_b = tf_b.paragraphs[0]
        p_b.text = category.upper()
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = BLUE_ACCENT
        p_b.alignment = PP_ALIGN.CENTER

        # Title
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.85), Inches(11.7), Inches(0.6))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = NAVY_PRIMARY

        # Subtitle
        if subtitle:
            p2 = tf.add_paragraph()
            p2.text = subtitle
            p2.font.size = Pt(11.5)
            p2.font.color.rgb = TEXT_MUTED

        # Subtle divider line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.6), Inches(11.733), Pt(1.5))
        line.fill.solid()
        line.fill.fore_color.rgb = CARD_BORDER
        line.line.fill.background()

    def add_footer(slide, current_slide):
        # Footer text
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(7.0), Inches(10.0), Inches(0.35))
        tf = tb.text_frame
        tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
        p = tf.paragraphs[0]
        p.text = "Nhập môn Trí tuệ Nhân tạo | Dự Án: Hệ Thống Định Giá Linh Kiện PC Cũ (Logic Mờ)"
        p.font.size = Pt(9)
        p.font.color.rgb = RGBColor(148, 163, 184)

        # Slide Number
        tb_num = slide.shapes.add_textbox(Inches(11.3), Inches(7.0), Inches(1.2), Inches(0.35))
        tf_num = tb_num.text_frame
        tf_num.margin_top = tf_num.margin_bottom = tf_num.margin_left = tf_num.margin_right = 0
        p_num = tf_num.paragraphs[0]
        p_num.alignment = PP_ALIGN.RIGHT
        p_num.text = f"{current_slide:02d} / {TOTAL_SLIDES:02d}"
        p_num.font.size = Pt(9)
        p_num.font.bold = True
        p_num.font.color.rgb = BLUE_ACCENT

    def add_card(slide, left, top, width, height, title, items, tag=None, accent_color=BLUE_ACCENT):
        # Card Background
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER
        card.line.width = Pt(1)

        # Top Accent Strip
        strip = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.1))
        strip.fill.solid()
        strip.fill.fore_color.rgb = accent_color
        strip.line.fill.background()

        # Header Box inside card
        tb_h = slide.shapes.add_textbox(Inches(left + 0.25), Inches(top + 0.18), Inches(width - 0.5), Inches(0.55))
        tf_h = tb_h.text_frame
        tf_h.word_wrap = True
        tf_h.margin_top = tf_h.margin_bottom = tf_h.margin_left = tf_h.margin_right = 0
        p_h = tf_h.paragraphs[0]
        p_h.text = title
        p_h.font.size = Pt(14)
        p_h.font.bold = True
        p_h.font.color.rgb = NAVY_PRIMARY

        if tag:
            p_tag = tf_h.add_paragraph()
            p_tag.text = tag
            p_tag.font.size = Pt(9.5)
            p_tag.font.color.rgb = accent_color
            p_tag.font.bold = True

        # Items / Bullet points
        content_top = top + 0.8
        tb_c = slide.shapes.add_textbox(Inches(left + 0.25), Inches(content_top), Inches(width - 0.5), Inches(height - 0.9))
        tf_c = tb_c.text_frame
        tf_c.word_wrap = True
        tf_c.margin_top = tf_c.margin_bottom = tf_c.margin_left = tf_c.margin_right = 0

        for idx, item in enumerate(items):
            p = tf_c.paragraphs[0] if idx == 0 else tf_c.add_paragraph()
            p.font.size = Pt(11)
            p.font.color.rgb = RGBColor(51, 65, 85)
            p.space_after = Pt(6)

            if isinstance(item, tuple):
                # Bold prefix + normal text
                prefix, text = item
                run1 = p.add_run()
                run1.text = "• " + prefix + ": "
                run1.font.bold = True
                run1.font.color.rgb = NAVY_PRIMARY
                run2 = p.add_run()
                run2.text = text
            else:
                p.text = "• " + str(item)

    def add_code_card(slide, left, top, width, height, title, code_snippet, note=None):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = CODE_BG
        card.line.color.rgb = RGBColor(51, 65, 85)
        card.line.width = Pt(1)

        # Title
        tb_h = slide.shapes.add_textbox(Inches(left + 0.25), Inches(top + 0.2), Inches(width - 0.5), Inches(0.4))
        tf_h = tb_h.text_frame
        tf_h.margin_top = tf_h.margin_bottom = tf_h.margin_left = tf_h.margin_right = 0
        p_h = tf_h.paragraphs[0]
        p_h.text = title
        p_h.font.size = Pt(12)
        p_h.font.bold = True
        p_h.font.color.rgb = CYAN_ACCENT

        # Code
        tb_c = slide.shapes.add_textbox(Inches(left + 0.25), Inches(top + 0.65), Inches(width - 0.5), Inches(height - 0.95))
        tf_c = tb_c.text_frame
        tf_c.word_wrap = True
        tf_c.margin_top = tf_c.margin_bottom = tf_c.margin_left = tf_c.margin_right = 0
        p_c = tf_c.paragraphs[0]
        p_c.text = code_snippet
        p_c.font.size = Pt(9.5)
        p_c.font.name = "Courier New"
        p_c.font.color.rgb = RGBColor(226, 232, 240)

        if note:
            p_n = tf_c.add_paragraph()
            p_n.text = "\n[Ghi chú]: " + note
            p_n.font.size = Pt(9)
            p_n.font.name = "Arial"
            p_n.font.color.rgb = RGBColor(148, 163, 184)

    def add_section_slide(section_num, section_title, subtitle, bullets, current_slide, speaker_notes=""):
        slide = prs.slides.add_slide(blank_layout)
        set_slide_background(slide, NAVY_DARK)

        # Big Number
        num_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(3.0), Inches(1.5))
        tf_n = num_box.text_frame
        tf_n.margin_top = tf_n.margin_bottom = tf_n.margin_left = tf_n.margin_right = 0
        p_n = tf_n.paragraphs[0]
        p_n.text = f"0{section_num}"
        p_n.font.size = Pt(72)
        p_n.font.bold = True
        p_n.font.color.rgb = CYAN_ACCENT

        # Title & Subtitle
        t_box = slide.shapes.add_textbox(Inches(1.0), Inches(2.9), Inches(11.0), Inches(1.5))
        tf_t = t_box.text_frame
        tf_t.word_wrap = True
        tf_t.margin_top = tf_t.margin_bottom = tf_t.margin_left = tf_t.margin_right = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = section_title
        p_t.font.size = Pt(32)
        p_t.font.bold = True
        p_t.font.color.rgb = RGBColor(255, 255, 255)

        p_sub = tf_t.add_paragraph()
        p_sub.text = subtitle
        p_sub.font.size = Pt(14)
        p_sub.font.color.rgb = RGBColor(148, 163, 184)
        p_sub.space_before = Pt(8)

        # Card with Bullets
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.5), Inches(11.3), Inches(2.0))
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(20, 32, 60)
        card.line.color.rgb = RGBColor(40, 60, 100)

        tb_b = slide.shapes.add_textbox(Inches(1.4), Inches(4.7), Inches(10.5), Inches(1.6))
        tf_b = tb_b.text_frame
        tf_b.word_wrap = True
        for idx, b in enumerate(bullets):
            p = tf_b.paragraphs[0] if idx == 0 else tf_b.add_paragraph()
            p.text = "→  " + b
            p.font.size = Pt(12)
            p.font.color.rgb = RGBColor(226, 232, 240)
            p.space_after = Pt(6)

        # Add speaker notes
        slide.notes_slide.notes_text_frame.text = speaker_notes
        return slide

    # =========================================================================
    # SLIDE 1: TRANG BÌA (TITLE SLIDE)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1, NAVY_DARK)

    # University / Course Header Badge
    badge1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(0.8), Inches(5.8), Inches(0.4))
    badge1.fill.solid()
    badge1.fill.fore_color.rgb = RGBColor(20, 35, 65)
    badge1.line.color.rgb = CYAN_ACCENT
    tf_b1 = badge1.text_frame
    tf_b1.vertical_anchor = MSO_ANCHOR.MIDDLE
    p_b1 = tf_b1.paragraphs[0]
    p_b1.text = "BÁO CÁO ĐỒ ÁN MÔN: NHẬP MÔN TRÍ TUỆ NHÂN TẠO"
    p_b1.font.size = Pt(10)
    p_b1.font.bold = True
    p_b1.font.color.rgb = CYAN_ACCENT
    p_b1.alignment = PP_ALIGN.CENTER

    # Main Project Title
    tb_title = s1.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.3), Inches(2.2))
    tf_t = tb_title.text_frame
    tf_t.word_wrap = True
    p1 = tf_t.paragraphs[0]
    p1.text = "HỆ THỐNG ĐỊNH GIÁ LINH KIỆN PC CŨ"
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = RGBColor(255, 255, 255)

    p2 = tf_t.add_paragraph()
    p2.text = "ỨNG DỤNG HỆ CHUYÊN GIA & THUẬT TOÁN LOGIC MỜ (FUZZY LOGIC)"
    p2.font.size = Pt(22)
    p2.font.bold = True
    p2.font.color.rgb = CYAN_ACCENT
    p2.space_before = Pt(6)

    p3 = tf_t.add_paragraph()
    p3.text = "Xây dựng Cơ sở Tri thức Thực tế & Tự cài đặt Máy suy diễn Mamdani thuần Python (From-scratch)"
    p3.font.size = Pt(13)
    p3.font.color.rgb = RGBColor(148, 163, 184)
    p3.space_before = Pt(8)

    # Divider line
    ln1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.0), Inches(3.9), Inches(11.3), Pt(1.5))
    ln1.fill.solid()
    ln1.fill.fore_color.rgb = RGBColor(51, 65, 85)
    ln1.line.fill.background()

    # Team Members & Roles Cards (3 Columns)
    members = [
        ("NDQ MINH", "Kỹ sư Tri thức & Dữ liệu", "Khảo sát thị trường Chợ Tốt / FB, thiết lập biến ngôn ngữ, xây dựng 30-50 tập luật IF-THEN, tinh chỉnh ngưỡng hàm mờ.", CYAN_ACCENT),
        ("TQ MINH", "Lập trình AI Lõi (Core)", "Tự cài đặt toán học Logic mờ thuần Python: Fuzzification (hàm tam giác/hình thang), Mamdani Inference, Defuzzification (COG).", BLUE_ACCENT),
        ("PQ ANH", "Giao diện & Báo cáo", "Xây dựng Web UI Streamlit, kết nối luồng dữ liệu AI, lập trình trực quan hóa, biên soạn báo cáo chuẩn LaTeX & TikZ.", AMBER_ACCENT)
    ]

    for idx, (name, role, desc, col) in enumerate(members):
        col_left = 1.0 + idx * 3.85
        card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(col_left), Inches(4.2), Inches(3.6), Inches(2.3))
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(17, 27, 49)
        card.line.color.rgb = RGBColor(30, 48, 80)

        # Member Tag
        tb_m = s1.shapes.add_textbox(Inches(col_left + 0.2), Inches(4.35), Inches(3.2), Inches(2.0))
        tf_m = tb_m.text_frame
        tf_m.word_wrap = True
        pm_name = tf_m.paragraphs[0]
        pm_name.text = name
        pm_name.font.size = Pt(14)
        pm_name.font.bold = True
        pm_name.font.color.rgb = col

        pm_role = tf_m.add_paragraph()
        pm_role.text = role
        pm_role.font.size = Pt(11)
        pm_role.font.bold = True
        pm_role.font.color.rgb = RGBColor(226, 232, 240)
        pm_role.space_after = Pt(4)

        pm_desc = tf_m.add_paragraph()
        pm_desc.text = desc
        pm_desc.font.size = Pt(9.5)
        pm_desc.font.color.rgb = RGBColor(148, 163, 184)

    s1.notes_slide.notes_text_frame.text = (
        "Kính chào Thầy/Cô và các bạn sinh viên. Hôm nay nhóm chúng em xin được đại diện bảo vệ đồ án môn Nhập môn Trí tuệ Nhân tạo với đề tài: "
        "'Hệ thống định giá linh kiện PC cũ dựa trên Hệ chuyên gia và Logic mờ'. "
        "Nhóm gồm 3 thành viên: NDQ Minh phụ trách Kỹ thuật Tri thức, TQ Minh phụ trách Lập trình thuật toán AI lõi tự code thuần, và PQ Anh phụ trách Giao diện Streamlit và Báo cáo LaTeX."
    )

    # =========================================================================
    # SLIDE 2: MỤC LỤC / NỘI DUNG BÁO CÁO (AGENDA)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2, BG_LIGHT)
    add_header(s2, "TỔNG QUAN", "Mục Lục Báo Cáo Đồ Án", "Cấu trúc 6 phần cốt lõi trình bày tiến trình nghiên cứu, cài đặt và thực nghiệm")
    add_footer(s2, 2)

    agenda_items = [
        ("01", "Tổng Quan & Bối Cảnh Đề Tài", "Bài toán định giá đồ công nghệ cũ, thách thức thông tin bất cân xứng & lý do chọn Fuzzy Logic."),
        ("02", "Tổ Chức Nhân Sự & Kế Hoạch 6 Tuần", "Phân công vai trò chuyên biệt (NDQ Minh, TQ Minh, PQ Anh), ma trận RACI và lộ trình thực thi theo tuần."),
        ("03", "Cơ Sở Tri Thức & Dữ Liệu Thực Tế", "Khảo sát Chợ Tốt/FB, thiết kế 4 biến đầu vào, biến đầu ra & bộ 30-50 luật mờ IF-THEN."),
        ("04", "Lập Trình AI Lõi From-Scratch", "Tự cài đặt toán học: Fuzzification, Mamdani Inference Engine, Defuzzification trọng tâm COG."),
        ("05", "Giao Diện Web & Tích Hợp Hệ Thống", "Xây dựng UI Streamlit, pipeline kết nối dữ liệu và trực quan hóa chuyên nghiệp bằng LaTeX TikZ."),
        ("06", "Thực Nghiệm, Tinh Chỉnh & Kết Luận", "Case study thực tế (CPU, GPU, RAM), phân tích sai số định giá, ưu điểm và hướng mở rộng.")
    ]

    for idx, (num, title, desc) in enumerate(agenda_items):
        row = idx // 2
        col = idx % 2
        card_l = 0.8 + col * 5.95
        card_t = 1.85 + row * 1.6
        c = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(card_l), Inches(card_t), Inches(5.75), Inches(1.4))
        c.fill.solid()
        c.fill.fore_color.rgb = CARD_BG
        c.line.color.rgb = CARD_BORDER

        # Number badge
        nb = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(card_l + 0.2), Inches(card_t + 0.25), Inches(0.7), Inches(0.55))
        nb.fill.solid()
        nb.fill.fore_color.rgb = RGBColor(238, 242, 255)
        nb.line.color.rgb = RGBColor(199, 210, 254)
        p_nb = nb.text_frame.paragraphs[0]
        p_nb.text = num
        p_nb.font.size = Pt(14)
        p_nb.font.bold = True
        p_nb.font.color.rgb = BLUE_ACCENT
        p_nb.alignment = PP_ALIGN.CENTER

        # Title & desc
        tb = s2.shapes.add_textbox(Inches(card_l + 1.05), Inches(card_t + 0.15), Inches(4.5), Inches(1.1))
        tf = tb.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = NAVY_PRIMARY

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_MUTED

    s2.notes_slide.notes_text_frame.text = (
        "Bài báo cáo hôm nay được chia thành 6 phần mạch lạc: đi từ bối cảnh bài toán, kế hoạch nhóm 6 tuần, "
        "chi tiết phần việc thu thập tri thức của bạn NDQ Minh, cài đặt thuật toán AI lõi tự code của bạn TQ Minh, "
        "phần đóng gói giao diện của bạn NDQ Minhh, và cuối cùng là kết quả thử nghiệm thực tế cùng phân tích sai số."
    )

    # =========================================================================
    # SLIDE 3: BỐI CẢNH THỰC TẾ & BÀI TOÁN ĐỊNH GIÁ
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3, BG_LIGHT)
    add_header(s3, "PHẦN 1: BỐI CẢNH ĐỀ TÀI", "Thực Trạng Thị Trường Linh Kiện PC Cũ", "Nhu cầu nâng cấp máy tính tăng cao kéo theo thị trường đồ cũ sôi động nhưng đầy rủi ro")
    add_footer(s3, 3)

    add_card(s3, 0.8, 1.8, 3.7, 4.9, "1. Bùng Nổ Thị Trường", [
        ("Nhu cầu tự build PC", "Học sinh, sinh viên, người làm đồ họa, lập trình viên có nhu cầu tối ưu chi phí rất lớn."),
        ("Quy mô giao dịch khổng lồ", "Hàng chục ngàn tin đăng bán lẻ mỗi ngày trên Chợ Tốt, Facebook Groups, VOZ VozForums."),
        ("Vòng đời sản phẩm ngắn", "Intel, AMD, NVIDIA ra mắt thế hệ mới liên tục (1-2 năm/lần), đẩy linh kiện thế hệ trước thành đồ cũ.")
    ], tag="BỐI CẢNH VĨ MÔ", accent_color=BLUE_ACCENT)

    add_card(s3, 4.8, 1.8, 3.7, 4.9, "2. Bất Cân Xứng Thông Tin", [
        ("Người bán nắm đằng chuôi", "Nắm rõ lịch sử dùng (đã ép xung chưa, có cày trâu coin không, đã sửa chữa bung chip chưa)."),
        ("Người mua thiếu kinh nghiệm", "Dễ mua phải hàng nát giá cao, hoặc bị 'thuốc' linh kiện đã qua hấp nhiệt, kích xung."),
        ("Giá cả 'loạn cào cào'", "Cùng 1 mẫu Card GTX 1660 Super nhưng giá dao động từ 1.8 triệu đến 3.2 triệu tùy cảm quan người bán.")
    ], tag="RỦI RO THỊ TRƯỜNG", accent_color=AMBER_ACCENT)

    add_card(s3, 8.8, 1.8, 3.7, 4.9, "3. Mục Tiêu Đồ Án", [
        ("Công cụ định giá khách quan", "Xây dựng hệ thống AI đóng vai trò như một chuyên gia kỹ thuật tư vấn định giá chuẩn xác."),
        ("Bảo vệ người tiêu dùng", "Giúp người mua biết mức giá hợp lý dựa trên tình trạng cụ thể, tránh bị ép giá hoặc hớ giá."),
        ("Hỗ trợ thanh lý nhanh", "Giúp người dùng cá nhân muốn bán lại linh kiện xác định mức giá thanh lý nhanh và hợp thị trường.")
    ], tag="MỤC TIÊU DỰ ÁN", accent_color=TEAL_ACCENT)

    s3.notes_slide.notes_text_frame.text = (
        "Tại Việt Nam, thị trường linh kiện PC cũ cực kỳ sôi động trên Chợ Tốt hay các hội nhóm VOZ. "
        "Tuy nhiên, đặc thù lớn nhất ở đây là 'Bất cân xứng thông tin' (Information Asymmetry). Người mua thiếu kiến thức rất dễ bị mua đắt hoặc mua phải hàng cày coin, hàng đã sửa chữa. "
        "Mục tiêu của nhóm là xây dựng một hệ thống định giá khách quan, chuẩn mực giúp bình ổn và minh bạch hóa giao dịch."
    )

    # =========================================================================
    # SLIDE 4: THÁCH THỨC CỦA BÀI TOÁN ĐỊNH GIÁ ĐỒ CÔNG NGHỆ CŨ
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4, BG_LIGHT)
    add_header(s4, "PHẦN 1: BỐI CẢNH ĐỀ TÀI", "Thách Thức Cốt Lõi Khi Định Giá Linh Kiện PC Cũ", "Tại sao các mô hình hồi quy tuyến tính hoặc công thức cố định hoàn toàn thất bại?")
    add_footer(s4, 4)

    add_card(s4, 0.8, 1.8, 5.7, 2.35, "Khấu Hao Phi Tuyến & Giật Cấp", [
        ("Không tuân theo khấu hao kế toán", "Đồ công nghệ không giảm đều 10%/năm. Năm đầu giảm rất mạnh (20-30%), sau đó chững lại."),
        ("Cú sốc thế hệ mới (Next-Gen Shock)", "Khi RTX 4060 ra mắt, giá RTX 3060 tụt giá tức thì 25% trong vòng 1 tuần."),
        ("Giá trị sàn linh kiện", "Dù cũ đến đâu, các linh kiện 'chống cháy' (như GTX 750Ti) vẫn giữ mức sàn 500k-700k để xuất hình.")
    ], tag="ĐẶC THÙ THỊ TRƯỜNG", accent_color=AMBER_ACCENT)

    add_card(s4, 6.8, 1.8, 5.7, 2.35, "Yếu Tố Định Tính Mơ Hồ (Vague Factors)", [
        ("Tình trạng ngoại quan cảm tính", "Thuật ngữ dân buôn: 'mới 99%', 'xước dăm lông mèo', 'tã nát', 'trâu cày hoàn lương'."),
        ("Độ tin cậy của bảo hành", "Còn bảo hành hãng 1 tháng khác biệt hoàn toàn với bảo hành cửa hàng hay 'bao test 3 ngày'."),
        ("Không thể biểu diễn bằng 0 hoặc 1", "Khái niệm 'máy tã' hay 'máy lướt' có ranh giới chuyển tiếp mờ, không nhị phân.")
    ], tag="TÍNH CHẤT MỜ", accent_color=BLUE_ACCENT)

    add_card(s4, 0.8, 4.35, 5.7, 2.35, "Dữ Liệu Nhỏ & Thiếu Chuẩn Hóa", [
        ("Dữ liệu rao vặt có độ nhiễu cao", "Nhiều tin ảo rao phá giá, tin lừa đảo, hoặc tin đăng nhưng không bán được."),
        ("Chi phí gán nhãn rất đắt", "Cần thợ lành nghề thẩm định từng linh kiện, không thể tự động crawl và tin cậy 100%."),
        ("Mô hình Deep Learning dễ Overfitting", "Với tập dữ liệu chỉ vài ngàn mẫu rời rạc, mạng nơ-ron sâu sẽ học vẹt và báo giá sai.")
    ], tag="GIỚI HẠN DỮ LIỆU", accent_color=CYAN_ACCENT)

    add_card(s4, 6.8, 4.35, 5.7, 2.35, "Đòi Hỏi Tính Giải Thích Minh Bạch", [
        ("Người dùng cần biết 'Tại sao lại giá này?'", "Nếu AI chỉ xuất ra con số mà không giải thích, người dùng sẽ không tin tưởng."),
        ("Hộp đen (Black-box) không phù hợp", "Các mô hình học máy phức tạp không chỉ ra được vì máy xước nên bị trừ bao nhiêu %."),
        ("Yêu cầu hệ thống minh bạch", "Cần hệ thống suy luận chỉ rõ: Do máy đã dùng 3 năm VÀ bị xước nặng $\\rightarrow$ giá giảm 45%.")
    ], tag="TÍNH MINH BẠCH (XAI)", accent_color=TEAL_ACCENT)

    s4.notes_slide.notes_text_frame.text = (
        "Chúng ta thấy rằng định giá PC cũ không thể dùng một công thức toán học cố định như xe máy hay nhà đất. "
        "Nó có tính khấu hao phi tuyến, chịu ảnh hưởng của các thế hệ công nghệ mới, và đặc biệt là phụ thuộc vào các khái niệm ngôn ngữ rất mơ hồ: "
        "'hơi xước', 'còn đẹp', 'tã nát'. Đây chính là môi trường lý tưởng mà Logic Mờ (Fuzzy Logic) phát huy sức mạnh tối đa."
    )

    # =========================================================================
    # SLIDE 5: TẠI SAO CHỌN LOGIC MỜ & HỆ CHUYÊN GIA?
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5, BG_LIGHT)
    add_header(s5, "PHẦN 1: BỐI CẢNH ĐỀ TÀI", "Tại Sao Chọn Logic Mờ & Hệ Chuyên Gia?", "So sánh đối chiếu giữa Hồi quy Thống kê / Deep Learning và Hệ thống Logic Mờ")
    add_footer(s5, 5)

    add_card(s5, 0.8, 1.8, 3.7, 4.9, "Deep Learning / ML Truyền Thống", [
        ("Phụ thuộc Big Data", "Đòi hỏi hàng chục ngàn mẫu dữ liệu được làm sạch và chuẩn hóa nghiêm ngặt."),
        ("Mô hình Hộp Đen (Black Box)", "Khó giải thích tại sao đưa ra mức giá cụ thể; không thể can thiệp sửa trực tiếp từng trường hợp."),
        ("Kém linh hoạt với luật nghiệp vụ", "Khó đưa kinh nghiệm truyền miệng của thợ sửa máy vào trọng số mạng nơ-ron."),
        ("Dễ bị ảo giá", "Khi gặp dữ liệu ngoài phân phối (OOD), mô hình hồi quy có thể dự đoán giá âm hoặc giá vô lý.")
    ], tag="HẠN CHẾ CỦA ML THUẦN", accent_color=AMBER_ACCENT)

    add_card(s5, 4.8, 1.8, 3.7, 4.9, "Hệ Thống Logic Mờ (Lựa Chọn)", [
        ("Mô hình hóa ngôn ngữ con người", "Chuyển hóa trực tiếp các khái niệm 'máy mới', 'xước xát', 'tã nát' thành hàm liên thuộc toán học."),
        ("Explainable AI (XAI) tuyệt đối", "Mọi quyết định đều bắt nguồn từ tập luật NẾU - THÌ rõ ràng, truy vết được nguyên nhân."),
        ("Tích hợp tri thức chuyên gia", "Dễ dàng nạp kinh nghiệm 10 năm của thợ sửa chữa vào hệ thống thông qua Cơ sở tri thức (KB)."),
        ("Hiệu năng tính toán cực nhẹ", "Chạy mượt mà trên mọi thiết bị, không cần GPU đắt tiền để huấn luyện hay suy luận.")
    ], tag="ƯU THẾ VƯỢT TRỘI", accent_color=BLUE_ACCENT)

    add_card(s5, 8.8, 1.8, 3.7, 4.9, "Kết Quả Mong Đợi Của Đồ Án", [
        ("Hệ thống định giá chính xác", "Độ lệch giá dự đoán so với giao dịch thực tế thị trường dưới 10%."),
        ("Lõi thuật toán tự xây dựng", "Không sử dụng thư viện đóng gói sẵn (scikit-fuzzy) để hiểu sâu bản chất toán học."),
        ("Ứng dụng tương tác trực quan", "Giao diện Web Streamlit cho phép người dùng kiểm tra tức thì và xem biểu đồ suy luận."),
        ("Tài liệu học thuật chỉn chu", "Báo cáo chi tiết định dạng LaTeX TikZ theo đúng chuẩn nghiên cứu khoa học.")
    ], tag="CAM KẾT ĐẦU RA", accent_color=TEAL_ACCENT)

    s5.notes_slide.notes_text_frame.text = (
        "So với Machine Learning truyền thống vốn xem như một hộp đen cần rất nhiều dữ liệu sạch, "
        "Logic mờ cho phép chúng ta mô hình hóa trực tiếp trực giác và kinh nghiệm của thợ buôn máy cũ. "
        "Mỗi phán đoán giá đều có thể giải thích được tường tận: luật nào đã kích hoạt, mức độ kích hoạt là bao nhiêu. "
        "Điều này mang lại tính minh bạch tuyệt đối cho đồ án."
    )

    # =========================================================================
    # SLIDE 6: PHÂN CÔNG NHÂN SỰ & TRÁCH NHIỆM (RACI MATRIX)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6, BG_LIGHT)
    add_header(s6, "PHẦN 2: TỔ CHỨC DỰ ÁN", "Phân Công Vai Trò & Trách Nhiệm Thành Viên", "Phân chia chuyên biệt hóa theo năng lực: Tri thức - Lập trình Toán lõi - Giao diện & Báo cáo")
    add_footer(s6, 6)

    add_card(s6, 0.8, 1.8, 3.7, 4.9, "NDQ MINH: Kỹ sư Tri thức & Data", [
        ("Vai trò trung tâm", "Đóng vai trò là 'Chuyên gia nghiệp vụ' am hiểu thị trường linh kiện PC cũ và hành vi định giá."),
        ("Khảo sát & Thu thập dữ liệu", "Thu thập giá thực tế từ Chợ Tốt, VOZ, các shop bán đồ 2nd-hand uy tín."),
        ("Thiết kế Cơ sở Tri thức (KB)", "Xây dựng 30 - 50 tập luật NẾU - THÌ bao quát tất cả trường hợp thực tế."),
        ("Định nghĩa biến ngôn ngữ", "Xác định các khoảng giá trị và hình dạng hàm liên thuộc (Triangular / Trapezoidal)."),
        ("Kiểm thử & Tinh chỉnh", "Phát hiện các ca định giá lệch, điều chỉnh ngưỡng hàm mờ để tối ưu độ chính xác.")
    ], tag="KNOWLEDGE & DATA", accent_color=CYAN_ACCENT)

    add_card(s6, 4.8, 1.8, 3.7, 4.9, "TQ MINH: Lập trình AI Lõi", [
        ("Vai trò trung tâm", "Chuyển hóa toàn bộ công thức toán học của Logic mờ thành mã nguồn Python thuần (From-scratch)."),
        ("Tự cài đặt không dùng lib", "Không dùng scikit-fuzzy; tự viết thuật toán Fuzzification, Mamdani Inference, Defuzzification."),
        ("Xây dựng Module Fuzzification", "Tính toán mức độ thuộc (Membership Degree) dựa trên hàm tam giác và hình thang."),
        ("Xây dựng Inference Engine", "Cài đặt thuật toán Mamdani kết hợp luật bằng phép toán T-norm Min & S-norm Max."),
        ("Module Giải mờ (Defuzzification)", "Lập trình công thức tích phân số Điểm trọng tâm (COG) xuất ra giá tiền VNĐ chuẩn xác.")
    ], tag="CORE AI ALGORITHM", accent_color=BLUE_ACCENT)

    add_card(s6, 8.8, 1.8, 3.7, 4.9, "PQ ANH: Giao diện & Báo cáo", [
        ("Vai trò trung tâm", "Cầu nối giữa người dùng và thuật toán AI; đóng gói sản phẩm học thuật chuẩn hội đồng bảo vệ."),
        ("Phát triển Web UI Streamlit", "Thiết kế giao diện hiện đại, trực quan với slider, dropdown, hỗ trợ nhập thông số tiện lợi."),
        ("Tích hợp hệ thống (Pipeline)", "Đấu nối Streamlit với lõi AI của TQ Minh, đảm bảo dữ liệu truyền nhận nhất quán, xử lý ngoại lệ."),
        ("Trực quan hóa đồ họa học thuật", "Vẽ biểu đồ hàm liên thuộc, kiến trúc hệ thống và sơ đồ khối bằng LaTeX TikZ."),
        ("Đóng gói Báo cáo & Slide", "Chịu trách nhiệm biên tập toàn bộ tài liệu báo cáo cuối kỳ và slide thuyết trình chuyên nghiệp.")
    ], tag="UI & ACADEMIC REPORT", accent_color=AMBER_ACCENT)

    s6.notes_slide.notes_text_frame.text = (
        "Về phân công nhân sự, nhóm chúng em phân chia rõ ràng theo 3 mũi nhọn: "
        "Bạn NDQ Minh là Chuyên gia Tri thức, phụ trách khảo sát thị trường và xây dựng bộ luật IF-THEN. "
        "Bạn TQ Minh là Lập trình viên AI Lõi, chịu trách nhiệm tự code từ đầu các công thức toán học mờ không dùng thư viện ngoài để lấy trọn điểm thuật toán. "
        "Bạn PQ Anh phụ trách Giao diện Streamlit, trực quan hóa và đóng gói báo cáo chuẩn LaTeX TikZ."
    )

    # =========================================================================
    # SLIDE 7: KẾ HOẠCH TRIỂN KHAI CHI TIẾT 6 TUẦN
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7, BG_LIGHT)
    add_header(s7, "PHẦN 2: TỔ CHỨC DỰ ÁN", "Kế Hoạch & Tiến Độ Triển Khai 6 Tuần", "Lộ trình 3 giai đoạn song song và đồng bộ giữa 3 thành viên")
    add_footer(s7, 7)

    add_card(s7, 0.8, 1.8, 3.7, 4.9, "Giai Đoạn 1: Tuần 1 - 2", [
        ("Khởi động & Nền tảng", "Thống nhất kiến trúc hệ thống, chuẩn giao tiếp dữ liệu giữa Frontend và Core AI."),
        ("NDQ Minh (Data)", "Khảo sát giá thị trường Chợ Tốt; xác định 4 biến đầu vào và 1 biến đầu ra; định nghĩa các tập mờ sơ bộ."),
        ("TQ Minh (AI Core)", "Cài đặt module Mờ hóa (Fuzzification); code các hàm toán học tam giác, hình thang bằng Python."),
        ("PQ Anh (UI)", "Khởi tạo repo dự án; dựng khung giao diện web Streamlit cơ bản với các thanh trượt và form nhập liệu."),
        ("Cột mốc (Milestone 1)", "Module Fuzzification chạy độc lập; khung UI Streamlit hiển thị đầy đủ các input.")
    ], tag="WEEKS 1 - 2: FOUNDATION", accent_color=BLUE_ACCENT)

    add_card(s7, 4.8, 1.8, 3.7, 4.9, "Giai Đoạn 2: Tuần 3 - 4", [
        ("Xây Dựng Lõi & Tích Hợp", "Chuyển hóa tri thức định tính thành luật máy học và đấu nối hệ thống."),
        ("NDQ Minh (Data)", "Soạn thảo Cơ sở tri thức (Knowledge Base) gồm 30-50 luật NẾU - THÌ bao quát các kịch bản linh kiện."),
        ("TQ Minh (AI Core)", "Lập trình Máy suy diễn Mamdani (Inference Engine) kết hợp luật của NDQ Minh với kết quả mờ hóa."),
        ("PQ Anh (UI)", "Tích hợp giao diện Streamlit với lõi AI của TQ Minh; xử lý truyền tham số và hiển thị giá tiền dự đoán."),
        ("Cột mốc (Milestone 2)", "Hệ thống End-to-End hoạt động: Người dùng nhập thông số trên web và nhận được giá dự đoán.")
    ], tag="WEEKS 3 - 4: CORE & INTEGRATION", accent_color=TEAL_ACCENT)

    add_card(s7, 8.8, 1.8, 3.7, 4.9, "Giai Đoạn 3: Tuần 5 - 6", [
        ("Kiểm Thử & Đóng Gói", "Tinh chỉnh thuật toán, kiểm định sai số và hoàn thiện tài liệu học thuật."),
        ("NDQ Minh (Data)", "Thu thập test cases thực tế, chạy thử nghiệm đối soát giá; tinh chỉnh ngưỡng hàm liên thuộc nếu lệch."),
        ("TQ Minh (AI Core)", "Lập trình module Giải mờ (Defuzzification - COG); bắt và fix bug tính toán chia cho 0, tối ưu code."),
        ("PQ Anh (UI)", "Vẽ sơ đồ khối & biểu đồ hàm mờ bằng LaTeX TikZ; đóng gói mã nguồn và hoàn thiện báo cáo cuối kỳ."),
        ("Cột mốc (Milestone 3)", "Sản phẩm hoàn chỉnh, độ sai số MAE < 8%, slide bảo vệ đồ án và báo cáo nghiệm thu.")
    ], tag="WEEKS 5 - 6: TESTING & PACKAGING", accent_color=AMBER_ACCENT)

    s7.notes_slide.notes_text_frame.text = (
        "Dự án được chia làm 3 giai đoạn nhịp nhàng trong 6 tuần: "
        "Giai đoạn 1 (Tuần 1-2): Tập trung nghiên cứu thị trường, code module mờ hóa và dựng khung Streamlit. "
        "Giai đoạn 2 (Tuần 3-4): An viết 30-50 luật, Bình code Mamdani Inference, Anh tích hợp Front-end với Back-end. "
        "Giai đoạn 3 (Tuần 5-6): Bình hoàn thiện Defuzzification COG, An tinh chỉnh ngưỡng, Anh vẽ sơ đồ TikZ và hoàn thiện báo cáo."
    )

    # =========================================================================
    # SLIDE 8: KIẾN TRÚC TỔNG THỂ HỆ THỐNG (SYSTEM ARCHITECTURE)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8, BG_LIGHT)
    add_header(s8, "PHẦN 2: TỔ CHỨC DỰ ÁN", "Kiến Trúc Tổng Thể Hệ Thống Định Giá", "Mô hình luồng dữ liệu khép kín từ người dùng đến Lõi suy luận Mamdani và trả kết quả")
    add_footer(s8, 8)

    # 4 Flow Steps as Horizontal Cards
    steps = [
        ("BƯỚC 1: INPUT GIAO DIỆN", "Người Dùng & Streamlit", [
            ("Thời gian đã dùng", "Số tháng / năm sử dụng linh kiện."),
            ("Ngoại quan & Hao mòn", "Điểm đánh giá thẩm mỹ (1 - 10)."),
            ("Hiệu năng tương đối", "Điểm benchmark / phân khúc (1 - 10)."),
            ("Tình trạng bảo hành", "Thời gian bảo hành hãng còn lại.")
        ], CYAN_ACCENT),
        ("BƯỚC 2: MỜ HÓA (FUZZY)", "Module Fuzzification", [
            ("Chuyển đổi số thực", "Map số liệu thô sang mức độ thuộc [0, 1]."),
            ("Hàm Tam giác", "Cho các tập ở giữa (Trung bình, Khá)."),
            ("Hàm Hình thang", "Cho các tập ở biên (Rất mới, Quá tã)."),
            ("Vector liên thuộc", "Tạo vector mức độ thuộc đa chiều.")
        ], BLUE_ACCENT),
        ("BƯỚC 3: SUY DIỄN MAMDANI", "Inference + 50 Rules", [
            ("Cơ sở tri thức (KB)", "Nạp 30-50 luật IF-THEN của NDQ Minh."),
            ("Toán tử T-norm (Min)", "Tính firing strength: alpha = min(u1, u2)."),
            ("Cắt đỉnh hàm đầu ra", "Clipping output membership curves."),
            ("Hợp Max (S-norm)", "Gộp các vùng kích hoạt thành đồ thị chung.")
        ], AMBER_ACCENT),
        ("BƯỚC 4: GIẢI MỜ & XUẤT GIÁ", "Defuzzification (COG)", [
            ("Tích phân trọng tâm", "Tính tọa độ x* của tâm khối diện tích mờ."),
            ("Tỷ lệ giữ giá (%)", "Cho ra tỷ lệ giá trị còn lại (20% - 95%)."),
            ("Quy đổi VNĐ", "Nhân với giá gốc linh kiện niêm yết."),
            ("Hiển thị trực quan", "Vẽ đồ thị minh họa trực tiếp lên Web.")
        ], TEAL_ACCENT)
    ]

    for idx, (step_title, sub, bullets, col) in enumerate(steps):
        left = 0.8 + idx * 2.95
        card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(1.8), Inches(2.8), Inches(4.9))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER

        # Step header strip
        strip = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(1.8), Inches(2.8), Inches(0.1))
        strip.fill.solid()
        strip.fill.fore_color.rgb = col
        strip.line.fill.background()

        tb = s8.shapes.add_textbox(Inches(left + 0.15), Inches(1.95), Inches(2.5), Inches(4.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p_t = tf.paragraphs[0]
        p_t.text = step_title
        p_t.font.size = Pt(11)
        p_t.font.bold = True
        p_t.font.color.rgb = col

        p_s = tf.add_paragraph()
        p_s.text = sub
        p_s.font.size = Pt(12)
        p_s.font.bold = True
        p_s.font.color.rgb = NAVY_PRIMARY
        p_s.space_after = Pt(8)

        for b_name, b_desc in bullets:
            pb = tf.add_paragraph()
            r1 = pb.add_run()
            r1.text = "• " + b_name + ": "
            r1.font.bold = True
            r1.font.size = Pt(10)
            r1.font.color.rgb = NAVY_PRIMARY
            r2 = pb.add_run()
            r2.text = b_desc
            r2.font.size = Pt(9.5)
            r2.font.color.rgb = TEXT_MUTED
            pb.space_after = Pt(4)

    s8.notes_slide.notes_text_frame.text = (
        "Đây là sơ đồ kiến trúc End-to-End tổng thể của hệ thống: "
        "Dữ liệu số thô được người dùng nhập vào Web Streamlit -> Module Mờ hóa chuyển thành mức độ thuộc [0, 1] -> "
        "Máy suy diễn Mamdani đối sánh với 50 luật IF-THEN trong Cơ sở tri thức để cắt và hợp đồ thị kết quả -> "
        "Module Giải mờ tính điểm trọng tâm COG để xuất ra con số % giá trị còn lại và nhân ra tiền VNĐ cụ thể."
    )

    # =========================================================================
    # SLIDE 9: SECTION DIVIDER 2 (NDQ MINH)
    # =========================================================================
    add_section_slide(
        2,
        "CƠ SỞ TRI THỨC & DỮ LIỆU THỊ TRƯỜNG",
        "Kỹ sư Tri thức & Dữ liệu: NDQ Minh (Nghiên cứu thị trường Chợ Tốt, chuẩn hóa tập mờ & xây dựng 50 luật)",
        [
            "Phương pháp luận thu thập giá cả và kinh nghiệm dân buôn linh kiện PC cũ trên Chợ Tốt, VOZ, FB Groups.",
            "Thiết kế không gian biến đầu vào: Tuổi thọ sử dụng, Độ hao mòn ngoại quan, Phân khúc hiệu năng, Thời hạn bảo hành.",
            "Định nghĩa các hàm liên thuộc mờ chuẩn hóa và không gian giá trị đầu ra (Tỷ lệ giữ giá).",
            "Xây dựng và bao quát bộ 30 - 50 luật mờ IF-THEN phản ánh chính xác hành vi định giá thực tế."
        ],
        9,
        "Chúng ta bước vào Phần 2 với vai trò của bạn NDQ Minh: Kỹ sư Tri thức & Dữ liệu. "
        "Đây là bộ não tri thức của hệ thống. Bạn An không cần code quá nhiều thuật toán phức tạp, nhưng đóng vai trò quyết định "
        "trong việc mô hình hóa các tri thức vô hình ngoài đời thực thành các tập luật toán học logic mờ."
    )

    # =========================================================================
    # SLIDE 10: PHƯƠNG PHÁP THU THẬP TRI THỨC & KHẢO SÁT THỰC TẾ
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10, BG_LIGHT)
    add_header(s10, "PHẦN 3: CƠ SỞ TRI THỨC (NDQ MINH)", "Phương Pháp Thu Thập Tri Thức & Dữ Liệu Thị Trường", "Khảo sát thực địa đa kênh từ người dùng cá nhân, cửa hàng 2nd-hand và các diễn đàn công nghệ")
    add_footer(s10, 10)

    add_card(s10, 0.8, 1.8, 3.7, 4.9, "Kênh Khảo Sát Thực Tế", [
        ("Chợ Tốt Điện Tử", "Khảo sát hơn 300 tin đăng thực tế các dòng CPU (Intel Gen 10-13, Ryzen), GPU (GTX 1660, RTX 2060, RTX 3060), RAM, SSD."),
        ("VOZ VozForums (F68)", "Khu thương mại máy tính lớn nhất VN; nơi giao dịch có phản hồi giá rất sát với giá trị thực tế."),
        ("Facebook Groups chuyên PC", "Các nhóm 'Chợ PC & Gaming Gear 2nd', 'Hội thanh lý linh kiện máy tính' để nắm bắt xu hướng giá nóng."),
        ("Phỏng vấn thợ máy (Expert)", "Trao đổi trực tiếp với thợ sửa chữa tại các cửa hàng máy tính cũ ở Hà Nội / TP.HCM.")
    ], tag="DATA COLLECTION", accent_color=BLUE_ACCENT)

    add_card(s10, 4.8, 1.8, 3.7, 4.9, "Nguyên Tắc Định Giá Chuyên Gia", [
        ("Quy luật khấu hao ban đầu", "Linh kiện vừa bóc seal dù chưa dùng cũng mất ngay 10-15% giá trị so với hóa đơn mua mới."),
        ("Yếu tố 'Bảo hành vàng'", "Linh kiện còn bảo hành chính hãng (Mai Hoàng, Viễn Sơn, Thủy Linh) có giá cao hơn 25-30% hàng xách tay."),
        ("Hội chứng 'Trâu cày' (Crypto Mining)", "Card màn hình từng bị cày coin liên tục trong môi trường ẩm/nhiệt độ cao bị sụt giá nghiêm trọng (50-60%)."),
        ("Hiệu năng tối thiểu chống lỗi thời", "Linh kiện dưới mức 'đủ dùng' (ví dụ CPU 2 nhân, RAM 4GB) bị mất giá rất nhanh do không còn đáp ứng Windows 11.")
    ], tag="EXPERT HEURISTICS", accent_color=AMBER_ACCENT)

    add_card(s10, 8.8, 1.8, 3.7, 4.9, "Đầu Ra Của Quá Trình Khảo Sát", [
        ("Tập dữ liệu chuẩn đối soát", "Bộ 50 mẫu linh kiện thực tế có đầy đủ thông số và giá giao dịch thành công để làm test-bench."),
        ("Khoảng giá trị biên (Universe of Discourse)", "Xác định rõ cận dưới và cận trên của từng thông số kỹ thuật (ví dụ: tuổi thọ từ 0 đến 5 năm)."),
        ("Bảng phân loại ngôn ngữ", "Hệ thống hóa các từ ngữ mô tả ngoại quan của thợ thành thang đo điểm số định lượng chuẩn mực."),
        ("Cơ sở xây dựng hàm mờ", "Cung cấp tọa độ các điểm mốc (a, b, c, d) cho bạn TQ Minh lập trình hàm liên thuộc.")
    ], tag="DELIVERABLES", accent_color=TEAL_ACCENT)

    s10.notes_slide.notes_text_frame.text = (
        "Trong tuần 1 và tuần 2, bạn NDQ Minh đã tiến hành khảo sát đa kênh: từ Chợ Tốt, f68 VOZ đến phỏng vấn thợ kỹ thuật. "
        "Kết quả rút ra 4 quy luật vàng của thị trường: hàng vừa bóc seal mất ngay 15%, còn bảo hành hãng giữ giá cực tốt, "
        "card cày coin bị trừ giá nặng nề, và linh kiện dưới chuẩn 'đủ dùng' sẽ tụt dốc không phanh. "
        "Đây chính là kim chỉ nam để thiết kế không gian biến mờ."
    )

    # =========================================================================
    # SLIDE 11: THIẾT KẾ KHÔNG GIAN BIẾN ĐẦU VÀO (INPUT VARIABLES)
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11, BG_LIGHT)
    add_header(s11, "PHẦN 3: CƠ SỞ TRI THỨC (NDQ MINH)", "Thiết Kế Không Gian Biến Đầu Vào (Input Domains)", "Mô hình hóa 4 tham số then chốt quyết định giá trị còn lại của linh kiện máy tính")
    add_footer(s11, 11)

    inputs_spec = [
        ("1. Tuổi Thọ Sử Dụng (T)", "Thời gian tính từ lúc kích hoạt (Năm)", [
            ("Miền giá trị", "[0.0, 5.0] năm (hoặc 0 - 60 tháng)."),
            ("Biến ngôn ngữ 1: 'Rất mới'", "T $\\in$ [0, 0.8] năm (dưới 10 tháng, hàng lướt)."),
            ("Biến ngôn ngữ 2: 'Trung bình'", "T $\\in$ [0.5, 2.5] năm (vừa hết bảo hành)."),
            ("Biến ngôn ngữ 3: 'Lâu năm'", "T $\\in$ [2.0, 5.0] năm (máy dùng nhiều năm).")
        ], CYAN_ACCENT),
        ("2. Ngoại Quan & Hao Mòn (O)", "Tình trạng vật lý & thẩm mỹ (Thang điểm 1-10)", [
            ("Miền giá trị", "[1.0, 10.0] điểm chuẩn hóa."),
            ("Biến ngôn ngữ 1: 'Rất mới'", "Điểm 8 - 10 (không xước, nguyên tem void)."),
            ("Biến ngôn ngữ 2: 'Xước xát'", "Điểm 4 - 8 (xước vỏ, rỉ sét nhẹ cổng I/O)."),
            ("Biến ngôn ngữ 3: 'Tã nát'", "Điểm 1 - 5 (móp méo, rỉ nặng, đã sửa chữa).")
        ], BLUE_ACCENT),
        ("3. Phân Khúc Hiệu Năng (P)", "Sức mạnh so với hiện tại (Thang điểm 1-10)", [
            ("Miền giá trị", "[1.0, 10.0] dựa trên Benchmark PassMark / Cinebench."),
            ("Biến ngôn ngữ 1: 'Yếu / Lỗi thời'", "Điểm 1 - 4 (chỉ xem phim, văn phòng cơ bản)."),
            ("Biến ngôn ngữ 2: 'Đủ dùng'", "Điểm 3 - 7 (chơi game eSports, đồ họa nhẹ)."),
            ("Biến ngôn ngữ 3: 'Mạnh / Cao cấp'", "Điểm 6 - 10 (chiến game AAA, render 4K).")
        ], AMBER_ACCENT),
        ("4. Bảo Hành Còn Lại (W)", "Thời hạn cam kết trách nhiệm của hãng / shop", [
            ("Miền giá trị", "[0, 36] tháng bảo hành."),
            ("Biến ngôn ngữ 1: 'Hết bảo hành'", "0 tháng (chỉ bao test 3 - 7 ngày)."),
            ("Biến ngôn ngữ 2: 'Bảo hành ngắn'", "1 - 12 tháng (còn BH cửa hàng hoặc hãng)."),
            ("Biến ngôn ngữ 3: 'Bảo hành dài'", "12 - 36 tháng (yên tâm sử dụng tuyệt đối).")
        ], TEAL_ACCENT)
    ]

    for idx, (title, sub, bullets, col) in enumerate(inputs_spec):
        row = idx // 2
        c_idx = idx % 2
        card_l = 0.8 + c_idx * 5.95
        card_t = 1.8 + row * 2.5
        c = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(card_l), Inches(card_t), Inches(5.75), Inches(2.35))
        c.fill.solid()
        c.fill.fore_color.rgb = CARD_BG
        c.line.color.rgb = CARD_BORDER

        # Strip
        strip = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(card_l), Inches(card_t), Inches(5.75), Inches(0.08))
        strip.fill.solid()
        strip.fill.fore_color.rgb = col
        strip.line.fill.background()

        tb = s11.shapes.add_textbox(Inches(card_l + 0.2), Inches(card_t + 0.15), Inches(5.35), Inches(2.1))
        tf = tb.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(13)
        pt.font.bold = True
        pt.font.color.rgb = col

        ps = tf.add_paragraph()
        ps.text = sub
        ps.font.size = Pt(10)
        ps.font.color.rgb = TEXT_MUTED
        ps.space_after = Pt(4)

        for b_t, b_d in bullets:
            pb = tf.add_paragraph()
            r1 = pb.add_run()
            r1.text = "• " + b_t + ": "
            r1.font.bold = True
            r1.font.size = Pt(10)
            r1.font.color.rgb = NAVY_PRIMARY
            r2 = pb.add_run()
            r2.text = b_d
            r2.font.size = Pt(9.5)
            r2.font.color.rgb = RGBColor(71, 85, 105)

    s11.notes_slide.notes_text_frame.text = (
        "Chúng em xác định 4 biến đầu vào quyết định nhất: "
        "1. Tuổi thọ sử dụng T (từ 0 đến 5 năm); "
        "2. Tình trạng ngoại quan và hao mòn O (thang 1-10 điểm); "
        "3. Phân khúc hiệu năng tương đối P (thang 1-10 điểm dựa trên benchmark); "
        "4. Thời hạn bảo hành còn lại W (0 đến 36 tháng). "
        "Mỗi biến được chia thành 3 tập mờ với các miền chuyển tiếp giao thoa để đảm bảo không bị gián đoạn suy luận."
    )

    # =========================================================================
    # SLIDE 12: ĐỊNH NGHĨA HÀM LIÊN THUỘC (MEMBERSHIP FUNCTIONS)
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12, BG_LIGHT)
    add_header(s12, "PHẦN 3: CƠ SỞ TRI THỨC (NDQ MINH)", "Thiết Kế Hàm Liên Thuộc (Membership Functions)", "Lựa chọn dạng hàm Tam giác & Hình thang phù hợp với đặc tính tâm lý đánh giá của con người")
    add_footer(s12, 12)

    add_card(s12, 0.8, 1.8, 5.7, 4.9, "1. Dạng Hàm Hình Thang (Trapezoidal)", [
        ("Áp dụng cho các tập ở biên", "Tập 'Rất mới / Hoàn hảo' ở biên trên và tập 'Rất tã / Cũ nát' ở biên dưới."),
        ("Đặc tính vùng bão hòa [b, c]", "Khi máy mới mua dưới 3 tháng, mức độ thuộc tập 'Mới' đạt tối đa 1.0 không đổi."),
        ("Tọa độ tham số 4 điểm (a, b, c, d)", "a: Bắt đầu tăng; b: Bắt đầu đạt đỉnh 1.0; c: Bắt đầu giảm; d: Giảm về 0."),
        ("Ví dụ: Hàm 'Ngoại quan Tã'", "Trapmf(x; 1.0, 1.0, 3.0, 5.0) -> Điểm từ 1 đến 3 chắc chắn 100% là tã.")
    ], tag="HÀM BIÊN (BOUNDARY SETS)", accent_color=BLUE_ACCENT)

    add_card(s12, 6.8, 1.8, 5.7, 4.9, "2. Dạng Hàm Tam Giác (Triangular)", [
        ("Áp dụng cho các tập ở giữa", "Tập 'Cũ vừa phải', 'Hiệu năng đủ dùng', 'Giá trung bình'."),
        ("Đặc tính đỉnh duy nhất (Peak m)", "Chỉ đạt mức độ liên thuộc 1.0 tại đúng giá trị điển hình nhất (Center point)."),
        ("Tọa độ tham số 3 điểm (a, m, b)", "a: Chân trái; m: Đỉnh cao nhất (mu = 1.0); b: Chân phải."),
        ("Ví dụ: Hàm 'Hiệu năng Đủ dùng'", "Trimf(x; 3.0, 5.5, 8.0) -> Đạt đỉnh tại 5.5 điểm, thoái biến dần về 3.0 và 8.0."),
        ("Độ chồng lấn lý tưởng (Overlap)", "Thiết kế vùng giao thoa giữa 2 tập kế cận khoảng 25% - 40% để tránh 'vùng mù' suy diễn.")
    ], tag="HÀM TRUNG GIAN (INTERMEDIATE SETS)", accent_color=TEAL_ACCENT)

    s12.notes_slide.notes_text_frame.text = (
        "Về mặt toán học, nhóm kết hợp 2 dạng hàm kinh điển: "
        "Hàm hình thang (Trapezoidal) được dùng cho các tập ở hai đầu biên (như 'Rất mới' hoặc 'Quá tã') vì trong khoảng bão hòa, "
        "sự chênh lệch vài ngày sử dụng không làm thay đổi bản chất thuộc tính. "
        "Hàm tam giác (Triangular) được dùng cho các khoảng trung gian như 'Đủ dùng' hay 'Xước vừa' vì có một điểm đỉnh hội tụ rõ nét nhất."
    )

    # =========================================================================
    # SLIDE 13: THIẾT KẾ BIẾN NGÔN NGỮ ĐẦU RA (OUTPUT SPACE)
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_background(s13, BG_LIGHT)
    add_header(s13, "PHẦN 3: CƠ SỞ TRI THỨC (NDQ MINH)", "Thiết Kế Không Gian Đầu Ra: Tỷ Lệ Giá Trị Còn Lại", "Định dạng đầu ra chuẩn hóa theo phần trăm giá trị gốc (Value Retention Rate) để áp dụng đa linh kiện")
    add_footer(s13, 13)

    add_card(s13, 0.8, 1.8, 4.5, 4.9, "Tại Sao Dùng Tỷ Lệ Thay Vì Giá Cố Định?", [
        ("Tính tổng quát hóa cao", "Một chiếc card RTX 3060 giá gốc 10 triệu khác CPU Core i3 giá gốc 3 triệu."),
        ("Công thức quy đổi linh hoạt", "Giá dự đoán = Tỷ lệ (%) * Giá niêm yết mới của linh kiện đó (hoặc giá launch)."),
        ("Không bị trượt giá theo lạm phát", "Khi giá thị trường chung thay đổi, chỉ cần cập nhật giá gốc tham chiếu mà không phải sửa lại toàn bộ tập luật mờ."),
        ("Dễ bảo trì hệ thống", "Một bộ luật áp dụng được cho cả CPU, GPU, RAM, Mainboard chỉ bằng việc thay đổi giá gốc.")
    ], tag="THIẾT KẾ HỆ THỐNG", accent_color=AMBER_ACCENT)

    add_card(s13, 5.6, 1.8, 6.9, 4.9, "5 Tập Mờ Đầu Ra Của Tỷ Lệ Giữ Giá (Retention Rate)", [
        ("1. Rất Rẻ (Ve_Che - Scrap / Low)", "Miền [15%, 35%] | Đỉnh 20% | Phù hợp cho hàng cày trâu, hỏng cổng, nát ngoại quan."),
        ("2. Rẻ (Che - Budget)", "Miền [30%, 50%] | Đỉnh 40% | Hàng dùng 3-4 năm, hết bảo hành, xước xát nhưng còn chạy tốt."),
        ("3. Trung Bình (Med - Fair / Average)", "Miền [45%, 65%] | Đỉnh 55% | Máy dùng 1.5 - 2 năm, ngoại quan ổn, cấu hình tiêu chuẩn."),
        ("4. Khá Cao (Hig - Good)", "Miền [60%, 80%] | Đỉnh 70% | Hàng mới dùng 6-12 tháng, còn bảo hành dài, ngoại quan đẹp."),
        ("5. Rất Cao (Ve_Hig - Premium / Like New)", "Miền [75%, 95%] | Đỉnh 90% | Hàng 'lướt' 99%, vừa bóc seal, đầy đủ hóa đơn hộp sách.")
    ], tag="OUTPUT LINGUISTIC VARIABLES", accent_color=BLUE_ACCENT)

    s13.notes_slide.notes_text_frame.text = (
        "Một quyết định thiết kế kiến trúc rất quan trọng của bạn NDQ Minh là: Đầu ra của hệ mờ không phải con số tiền cứng (ví dụ 2 triệu VNĐ), "
        "mà là 'Tỷ lệ giá trị còn lại' (Value Retention Rate) từ 15% đến 95%. "
        "Nhờ vậy, cùng một bộ luật mờ, ta có thể định giá cho cả chiếc Card đồ họa 15 triệu lẫn thanh RAM 500 nghìn bằng cách nhân tỷ lệ với giá gốc. "
        "Điều này giúp hệ thống linh hoạt và mở rộng cực kỳ dễ dàng."
    )

    # =========================================================================
    # SLIDE 14: XÂY DỰNG BỘ LUẬT MỜ IF-THEN (30-50 RULES)
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_background(s14, BG_LIGHT)
    add_header(s14, "PHẦN 3: CƠ SỞ TRI THỨC (NDQ MINH)", "Cơ Sở Tri Thức: Xây Dựng Bộ 30-50 Luật Mờ IF-THEN", "Bao quát toàn bộ không gian trạng thái của thị trường linh kiện cũ thông qua ma trận luật logic")
    add_footer(s14, 14)

    add_card(s14, 0.8, 1.8, 5.7, 4.9, "Nguyên Tắc Thiết Kế Tập Luật (Rule Base)", [
        ("Tính đầy đủ (Completeness)", "Đảm bảo với bất kỳ vector đầu vào nào nhập vào cũng có ít nhất 1-2 luật được kích hoạt (không rơi vào vùng trống)."),
        ("Tính nhất quán (Consistency)", "Không chứa các luật xung đột (ví dụ không thể có 2 luật cùng tiền đề nhưng một luật bảo 'Rất Rẻ', một luật bảo 'Rất Cao')."),
        ("Quy tắc triệt tiêu rủi ro", "NẾU ngoại quan quá tã (nghi cày coin) THÌ dù hiệu năng có mạnh thì giá vẫn bị kéo về mức 'Rẻ'."),
        ("Quy tắc cộng hưởng giá trị", "NẾU hàng rất mới VÀ còn bảo hành dài VÀ hiệu năng mạnh THÌ giá đạt mức 'Rất Cao' (85 - 90%).")
    ], tag="TIÊU CHUẨN THIẾT KẾ LUẬT", accent_color=CYAN_ACCENT)

    add_card(s14, 6.8, 1.8, 5.7, 4.9, "Bảng Luật Mẫu Tiêu Biểu (Representative Rules)", [
        ("Luật 01 (Hàng Lướt Like New)", "NẾU Tuổi = Rất Mới VÀ Ngoại Quan = Đẹp VÀ Bảo Hành = Dài THÌ Giá = Rất Cao (90%)."),
        ("Luật 08 (Hàng Trâu Cày Nát)", "NẾU Ngoại Quan = Tã VÀ Tuổi = Lâu Năm THÌ Giá = Rất Rẻ (20%) bất chấp hiệu năng."),
        ("Luật 15 (Hàng Quốc Dân Đủ Dùng)", "NẾU Tuổi = Trung Bình VÀ Hiệu Năng = Đủ Dùng VÀ Ngoại Quan = Ổn THÌ Giá = Trung Bình (55%)."),
        ("Luật 24 (Hàng Khủng Hết Bảo Hành)", "NẾU Hiệu Năng = Rất Mạnh VÀ Tuổi = Lâu Năm VÀ Ngoại Quan = Ổn THÌ Giá = Trung Bình - Khá (60%)."),
        ("Luật 37 (Hàng Chống Cháy)", "NẾU Hiệu Năng = Yếu VÀ Tuổi = Lâu Năm THÌ Giá = Rất Rẻ (25% - Giữ mức giá sàn).")
    ], tag="TẬP LUẬT THỰC NGHIỆM", accent_color=AMBER_ACCENT)

    s14.notes_slide.notes_text_frame.text = (
        "Trong tuần 3 và 4, bạn NDQ Minh đã biên soạn thành công 42 luật IF-THEN bao quát toàn bộ các kịch bản. "
        "Bộ luật tuân thủ nghiêm ngặt 2 nguyên tắc vàng: Tính đầy đủ (không để sót bất kỳ trường hợp nào) và Tính nhất quán (không có luật mâu thuẫn). "
        "Đặc biệt, nhóm đưa vào các luật phản ánh tâm lý thị trường: ví dụ nếu máy bị tã nát (nghi trâu cày) thì dù card có mạnh đến đâu, "
        "giá vẫn bị ép về mức 'Rất Rẻ' để bảo vệ người mua."
    )

    # =========================================================================
    # SLIDE 15: SECTION DIVIDER 3 (TQ MINH)
    # =========================================================================
    add_section_slide(
        3,
        "LẬP TRÌNH AI LÕI FROM-SCRATCH",
        "Lập trình viên AI Lõi: TQ Minh (Tự cài đặt toàn bộ công thức toán học Logic mờ thuần Python không dùng thư viện ngoài)",
        [
            "Chiến lược tự chủ thuật toán: Triển khai từ đầu các công thức Fuzzification, Mamdani Inference, Defuzzification.",
            "Cài đặt hàm liên thuộc tam giác (Triangular) và hình thang (Trapezoidal) tối ưu tốc độ vector hóa.",
            "Lập trình Máy suy diễn Mamdani: Phép toán T-norm Min tính Firing Strength và hợp diện tích S-norm Max.",
            "Cài đặt tích phân số Điểm trọng tâm (Center of Gravity - COG) và xử lý ngoại lệ chia cho 0 an toàn tuyệt đối."
        ],
        15,
        "Chúng ta bước sang Phần 3: Lập trình AI Lõi do bạn TQ Minh đảm nhiệm. "
        "Điểm sáng giá nhất trong đồ án của nhóm là bạn TQ Minh tự cài đặt 100% các công thức toán học của Logic mờ bằng Python thuần, "
        "hoàn toàn không dùng thư viện có sẵn như scikit-fuzzy để lấy trọn vẹn điểm sáng tạo và thuật toán từ Hội đồng phản biện."
    )

    # =========================================================================
    # SLIDE 16: ĐỊNH HƯỚNG KỸ THUẬT: TỰ CODE KHÔNG DÙNG THƯ VIỆN
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    set_slide_background(s16, BG_LIGHT)
    add_header(s16, "PHẦN 4: LẬP TRÌNH AI LÕI (TQ MINH)", "Định Hướng Thuật Toán: From-Scratch Python", "Mục tiêu nắm vững bản chất toán học và tối ưu hóa tài nguyên thay vì dựa dẫm thư viện đen")
    add_footer(s16, 16)

    add_card(s16, 0.8, 1.8, 5.7, 4.9, "Tại Sao Tự Viết Code Toán Học?", [
        ("Lấy điểm tối đa tiêu chí Thuật toán", "Quy chế môn học khuyến khích sinh viên tự cài đặt giải thuật thay vì gọi hàm có sẵn `skfuzzy`."),
        ("Kiểm soát 100% luồng tính toán", "Dễ dàng can thiệp, in log gỡ lỗi từng bước: từ mức độ liên thuộc đến biểu đồ diện tích sau khi cắt đỉnh."),
        ("Triệt tiêu hoàn toàn Dependencies thừa", "Hệ thống nhẹ, không bị xung đột phiên bản thư viện C++ khi đóng gói và triển khai."),
        ("Khả năng tối ưu hóa tính toán", "Tự do tinh chỉnh bước lấy mẫu tích phân (sample step) để cân bằng giữa độ chính xác và tốc độ mili-giây.")
    ], tag="CHIẾN LƯỢC KỸ THUẬT", accent_color=BLUE_ACCENT)

    add_card(s16, 6.8, 1.8, 5.7, 4.9, "Cấu Trúc Lớp Đối Tượng (OOP Design)", [
        ("Class FuzzyVariable", "Quản lý biến mờ, miền giá trị [min, max], và danh sách các tập mờ (FuzzySets) con."),
        ("Class MembershipFunction", "Lớp cha trừu tượng định nghĩa phương thức `calculate(x)`: kế thừa bởi `TriangularMF` và `TrapezoidalMF`."),
        ("Class FuzzyRule", "Lưu trữ cấu trúc tiền đề (Antecedents) và hệ quả (Consequent), tính toán độ kích hoạt (Firing Strength)."),
        ("Class MamdaniEngine", "Quản lý toàn bộ quá trình: Fuzzify -> Infer -> Aggregate -> Defuzzify COG."),
        ("Tính module hóa cao (Modular)", "Code tách biệt hoàn toàn với giao diện Streamlit, sẵn sàng đóng gói thành package độc lập.")
    ], tag="KIẾN TRÚC HỆ THỐNG", accent_color=TEAL_ACCENT)

    s16.notes_slide.notes_text_frame.text = (
        "Thay vì chỉ đơn giản import thư viện ngoài như nhiều nhóm khác, bạn TQ Minh đã thiết kế hướng đối tượng (OOP) từ đầu. "
        "Các class FuzzyVariable, MembershipFunction, FuzzyRule và MamdaniEngine được tổ chức độc lập, trong sáng. "
        "Điều này không chỉ giúp nhóm hiểu sâu sắc từng phép tính tích phân giải mờ mà còn chứng minh năng lực lập trình toán học vững chắc."
    )

    # =========================================================================
    # SLIDE 17: MODULE MỜ HÓA (FUZZIFICATION ENGINE)
    # =========================================================================
    s17 = prs.slides.add_slide(blank_layout)
    set_slide_background(s17, BG_LIGHT)
    add_header(s17, "PHẦN 4: LẬP TRÌNH AI LÕI (TQ MINH)", "Cài Đặt Module Mờ Hóa: Hàm Tam Giác & Hình Thang", "Chuyển đổi số liệu thô thành mức độ thuộc [0, 1] theo công thức giải tích chuẩn mực")
    add_footer(s17, 17)

    add_card(s17, 0.8, 1.8, 5.7, 2.35, "Công Thức Hàm Tam Giác (Triangular)", [
        ("Định nghĩa toán học", "Trimf(x; a, m, b)"),
        ("Nhánh trái tăng (a <= x <= m)", "mu(x) = (x - a) / (m - a)"),
        ("Nhánh phải giảm (m <= x <= b)", "mu(x) = (b - x) / (b - m)"),
        ("Ngoài khoảng [a, b]", "mu(x) = 0.0")
    ], tag="CÔNG THỨC TOÁN HỌC", accent_color=BLUE_ACCENT)

    add_card(s17, 6.8, 1.8, 5.7, 2.35, "Công Thức Hàm Hình Thang (Trapezoidal)", [
        ("Định nghĩa toán học", "Trapmf(x; a, b, c, d)"),
        ("Nhánh dốc lên (a <= x <= b)", "mu(x) = (x - a) / (b - a)"),
        ("Vùng bình nguyên (b <= x <= c)", "mu(x) = 1.0 (Bão hòa tuyệt đối)"),
        ("Nhánh dốc xuống (c <= x <= d)", "mu(x) = (d - x) / (d - c)")
    ], tag="CÔNG THỨC TOÁN HỌC", accent_color=TEAL_ACCENT)

    code_fuzz = (
        "class TriangularMF:\n"
        "    def __init__(self, a, m, b):\n"
        "        self.a, self.m, self.b = a, m, b\n"
        "    def compute(self, x):\n"
        "        if x <= self.a or x >= self.b:\n"
        "            return 0.0\n"
        "        if self.a < x <= self.m:\n"
        "            return (x - self.a) / (self.m - self.a)\n"
        "        return (self.b - x) / (self.b - self.m)"
    )
    add_code_card(s17, 0.8, 4.35, 5.7, 2.35, "PYTHON CODE: TRIANGULAR MF", code_fuzz, "Hàm tính toán nhanh O(1) không phụ thuộc mảng cồng kềnh.")

    code_trap = (
        "class TrapezoidalMF:\n"
        "    def __init__(self, a, b, c, d):\n"
        "        self.a, self.b, self.c, self.d = a, b, c, d\n"
        "    def compute(self, x):\n"
        "        if x <= self.a or x >= self.d:\n"
        "            return 0.0\n"
        "        if self.b <= x <= self.c:\n"
        "            return 1.0\n"
        "        if self.a < x < self.b:\n"
        "            return (x - self.a) / (self.b - self.a)\n"
        "        return (self.d - x) / (self.d - self.c)"
    )
    add_code_card(s17, 6.8, 4.35, 5.7, 2.35, "PYTHON CODE: TRAPEZOIDAL MF", code_trap, "Xử lý vùng bình nguyên và dốc giải tích chính xác.")

    s17.notes_slide.notes_text_frame.text = (
        "Trên slide là chi tiết công thức toán học và mã nguồn Python do bạn TQ Minh trực tiếp cài đặt. "
        "Với hàm tam giác Trimf(a, m, b) và hàm hình thang Trapmf(a, b, c, d), các điều kiện biên được xét cẩn thận "
        "để triệt tiêu lỗi chia cho 0 khi các tham số trùng nhau. Độ phức tạp tính toán là O(1), phản hồi tức thì trong nano giây."
    )

    # =========================================================================
    # SLIDE 18: MÁY SUY DIỄN MAMDANI (INFERENCE ENGINE)
    # =========================================================================
    s18 = prs.slides.add_slide(blank_layout)
    set_slide_background(s18, BG_LIGHT)
    add_header(s18, "PHẦN 4: LẬP TRÌNH AI LÕI (TQ MINH)", "Cài Đặt Máy Suy Diễn Mamdani: T-norm & Cắt Đỉnh", "Áp dụng phép toán giao Min để xác định mức kích hoạt của từng luật IF-THEN")
    add_footer(s18, 18)

    add_card(s18, 0.8, 1.8, 5.7, 2.35, "Nguyên Lý Suy Diễn Mamdani", [
        ("Toán tử AND (Fuzzy Intersection)", "Sử dụng T-norm Min: alpha_k = min(mu_A1(x1), mu_A2(x2), ..., mu_An(xn))."),
        ("Ý nghĩa trực giác", "Một dây xích chỉ bền bằng mắt xích yếu nhất; độ thỏa mãn của luật bị giới hạn bởi điều kiện khắt khe nhất."),
        ("Mức kích hoạt (Firing Strength alpha_k)", "Con số trong đoạn [0, 1] thể hiện mức độ luật k được áp dụng trong tình huống cụ thể."),
        ("Phép suy luận kéo theo (Implication)", "Sử dụng phép cắt cụt đỉnh (Mamdani Min-clipping): mu_k_out(y) = min(alpha_k, mu_C_k(y)).")
    ], tag="LÝ THUYẾT SUY DIỄN", accent_color=BLUE_ACCENT)

    add_card(s18, 6.8, 1.8, 5.7, 2.35, "Minh Họa Cắt Đỉnh (Clipping Method)", [
        ("Hàm hệ quả gốc", "Đầu ra C_k có hình tam giác hoặc hình thang ban đầu đạt đỉnh 1.0."),
        ("Tác động của alpha_k", "Nếu luật chỉ kích hoạt với alpha_k = 0.65, đỉnh của hàm hệ quả sẽ bị cắt phẳng tại tung độ 0.65."),
        ("Tạo hình thang cụt", "Biến đổi một hàm tam giác thành một hình thang mới có đỉnh bằng phẳng ở mức alpha_k."),
        ("Bảo toàn biên chân", "Độ rộng chân [a, b] của tập mờ đầu ra vẫn được giữ nguyên vẹn.")
    ], tag="CƠ CHẾ CẮT ĐỈNH", accent_color=AMBER_ACCENT)

    code_mamdani = (
        "def evaluate_rule(rule, input_values):\n"
        "    # T-norm Min tính Firing Strength alpha\n"
        "    strengths = []\n"
        "    for var_name, term_name in rule.antecedents.items():\n"
        "        val = input_values[var_name]\n"
        "        mu = fuzzy_vars[var_name].terms[term_name].compute(val)\n"
        "        strengths.append(mu)\n"
        "    \n"
        "    alpha = min(strengths) # Độ kích hoạt của luật\n"
        "    return alpha, rule.consequent_term"
    )
    add_code_card(s18, 0.8, 4.35, 11.7, 2.35, "PYTHON CODE: SUY DIỄN TIỀN ĐỀ MAMDANI", code_mamdani, "Duyệt qua danh sách điều kiện và lấy giá trị cực tiểu Min (T-norm).")

    s18.notes_slide.notes_text_frame.text = (
        "Trong máy suy diễn Mamdani, phép nối logic VÀ (AND) giữa các biến tiền đề được mô hình hóa bằng toán tử T-norm Min. "
        "Mức kích hoạt alpha của luật chính là giá trị nhỏ nhất trong số các mức liên thuộc. "
        "Sau đó, hệ thống áp dụng kỹ thuật Mamdani Min-clipping để cắt bằng đỉnh hàm đầu ra tại ngưỡng alpha, tạo thành vùng diện tích mờ hệ quả."
    )

    # =========================================================================
    # SLIDE 19: TẬP HỢP KẾT QUẢ MỜ (FUZZY AGGREGATION)
    # =========================================================================
    s19 = prs.slides.add_slide(blank_layout)
    set_slide_background(s19, BG_LIGHT)
    add_header(s19, "PHẦN 4: LẬP TRÌNH AI LÕI (TQ MINH)", "Tập Hợp Kết Quả Mờ (Fuzzy Aggregation)", "Kết hợp tất cả các hàm hệ quả đã cắt đỉnh bằng phép hợp S-norm Max để tạo miền mờ tích hợp")
    add_footer(s19, 19)

    add_card(s19, 0.8, 1.8, 5.7, 4.9, "Cơ Chế Phép Hợp Max (S-norm)", [
        ("Định nghĩa toán học", "mu_agg(y) = max { mu_k_out(y) } với k = 1, 2, ..., N (tất cả các luật kích hoạt)."),
        ("Nguyên tắc kết hợp", "Nếu nhiều luật cùng đưa ra nhận định tại một điểm giá y, hệ thống sẽ chọn mức độ tin cậy cao nhất (Max)."),
        ("Bề mặt mờ tổng hợp (Aggregated Surface)", "Kết quả sau bước Aggregation là một đường bao biên đa giác phức tạp bao gồm các đỉnh nhấp nhô."),
        ("Chuẩn bị cho bước giải mờ", "Bề mặt mu_agg(y) này đại diện cho toàn bộ tri thức đồng thuận của hệ chuyên gia trước khi quy đổi ra con số tiền tệ.")
    ], tag="LÝ THUYẾT AGGREGATION", accent_color=BLUE_ACCENT)

    code_agg = (
        "# Lấy mẫu không gian đầu ra y từ 10% đến 100% với bước dy\n"
        "y_samples = np.linspace(10, 100, num=500)\n"
        "aggregated_mu = np.zeros_like(y_samples)\n"
        "\n"
        "for y_idx, y in enumerate(y_samples):\n"
        "    mu_y_list = []\n"
        "    for alpha_k, consequent_term in active_rules:\n"
        "        mf = output_var.terms[consequent_term]\n"
        "        # Clipped membership\n"
        "        clipped = min(alpha_k, mf.compute(y))\n"
        "        mu_y_list.append(clipped)\n"
        "    \n"
        "    # S-norm: Max\n"
        "    aggregated_mu[y_idx] = max(mu_y_list) if mu_y_list else 0.0"
    )
    add_code_card(s19, 6.8, 1.8, 5.7, 4.9, "PYTHON CODE: TẬP HỢP S-NORM MAX", code_agg, "Rời rạc hóa không gian đầu ra thành 500 điểm để tính Max chính xác tuyệt đối.")

    s19.notes_slide.notes_text_frame.text = (
        "Sau khi có các diện tích mờ bị cắt đỉnh từ từng luật riêng lẻ, bước tiếp theo là Tập hợp (Aggregation). "
        "Bằng cách sử dụng toán tử S-norm Max, chúng ta gộp tất cả các hình thang cụt lại thành một bề mặt đa giác tổng hợp duy nhất. "
        "Bề mặt này thể hiện bức tranh toàn cảnh về phân bố xác suất giá trị của món linh kiện."
    )

    # =========================================================================
    # SLIDE 20: MODULE GIẢI MỜ ĐIỂM TRỌNG TÂM (CENTER OF GRAVITY - COG)
    # =========================================================================
    s20 = prs.slides.add_slide(blank_layout)
    set_slide_background(s20, BG_LIGHT)
    add_header(s20, "PHẦN 4: LẬP TRÌNH AI LÕI (TQ MINH)", "Cài Đặt Giải Mờ: Phương Pháp Điểm Trọng Tâm (COG)", "Quy đổi bề mặt mờ thành con số rõ (Crisp Value) cụ thể bằng công thức tích phân số")
    add_footer(s20, 20)

    add_card(s20, 0.8, 1.8, 5.7, 2.35, "Công Thức Tích Phân Trọng Tâm (COG)", [
        ("Công thức liên tục", "y* = [ Tích phân y * mu_agg(y) dy ] / [ Tích phân mu_agg(y) dy ]"),
        ("Công thức rời rạc số", "y* = [ Tong( y_i * mu_agg(y_i) ) ] / [ Tong( mu_agg(y_i) ) ]"),
        ("Ý nghĩa vật lý", "y* chính là tọa độ trọng tâm (Center of Mass) của khối diện tích mờ bao quanh bởi đường cong mu_agg."),
        ("Tính cân bằng hoàn hảo", "Xem xét toàn bộ diện tích của mọi tập mờ được kích hoạt, không bỏ qua các ý kiến thiểu số.")
    ], tag="CÔNG THỨC TOÁN HỌC", accent_color=BLUE_ACCENT)

    add_card(s20, 6.8, 1.8, 5.7, 2.35, "Xử Lý Ngoại Lệ & Bug Logic Biên", [
        ("Lỗi chia cho 0 (Zero Division)", "Xảy ra khi Tong(mu) = 0 (tức không có luật nào kích hoạt do vector nằm ngoài miền)."),
        ("Cơ chế phòng thủ an toàn (Fallback)", "Nếu Tong(mu) == 0, hệ thống tự động trả về mức giá trung bình mặc định 50%."),
        ("Tối ưu bước nhảy (Step Resolution)", "Lấy mẫu 500 điểm đảm bảo độ chính xác sai số < 0.05% trong khi thời gian chạy < 2ms."),
        ("Quy đổi tiền tệ thực tế", "Gia_Du_Doan = round(y* * Gia_Goc_Niem_Yet, -4) (làm tròn đến hàng chục nghìn VNĐ).")
    ], tag="KỸ THUẬT XỬ LÝ LỖI", accent_color=AMBER_ACCENT)

    code_cog = (
        "def defuzzify_cog(y_samples, aggregated_mu):\n"
        "    numerator = np.sum(y_samples * aggregated_mu)\n"
        "    denominator = np.sum(aggregated_mu)\n"
        "    \n"
        "    if denominator == 0.0:\n"
        "        # Fallback an toàn chống chia cho 0\n"
        "        return 50.0 # Giá trị trung vị 50%\n"
        "    \n"
        "    crisp_rate = numerator / denominator\n"
        "    return crisp_rate"
    )
    add_code_card(s20, 0.8, 4.35, 11.7, 2.35, "PYTHON CODE: TÍNH ĐIỂM TRỌNG TÂM COG", code_cog, "Tính toán vector hóa siêu tốc bằng NumPy, kèm cơ chế fallback an toàn tuyệt đối.")

    s20.notes_slide.notes_text_frame.text = (
        "Bước cuối cùng của Lõi AI là Giải mờ (Defuzzification). Bạn Bình sử dụng phương pháp Trọng tâm (Center of Gravity - COG). "
        "Công thức tích phân rời rạc lấy tổng tích của tọa độ y nhân với mức độ thuộc chia cho tổng mức độ thuộc. "
        "Đặc biệt, code được lập trình cơ chế phòng thủ: nếu xảy ra trường hợp ngoại lệ không có luật nào kích hoạt thì mẫu số bằng 0, "
        "hệ thống sẽ tự kích hoạt cơ chế fallback về mức trung bình để không làm sập ứng dụng."
    )

    # =========================================================================
    # SLIDE 21: SECTION DIVIDER 4 (PQ ANH)
    # =========================================================================
    add_section_slide(
        4,
        "GIAO DIỆN & TÍCH HỢP HỆ THỐNG",
        "Kỹ sư Giao diện & Báo cáo: PQ Anh (Xây dựng Web UI Streamlit, pipeline kết nối dữ liệu & trực quan hóa TikZ)",
        [
            "Thiết kế giao diện tương tác người dùng hiện đại, thân thiện trên nền tảng Streamlit Python.",
            "Tích hợp đường ống dữ liệu (Data Pipeline) liền mạch giữa Front-end và AI Core của bạn TQ Minh.",
            "Trực quan hóa thời gian thực: Vẽ đồ thị các hàm mờ được kích hoạt và điểm trọng tâm COG trực tiếp cho người dùng xem.",
            "Chuẩn hóa học thuật: Vẽ sơ đồ khối kiến trúc bằng LaTeX TikZ và đóng gói báo cáo đồ án đạt chuẩn quốc tế."
        ],
        21,
        "Chúng ta bước vào Phần 4: Giao diện và Tích hợp hệ thống do bạn PQ Anh phụ trách. "
        "Một thuật toán AI dù tốt đến đâu cũng không thể hữu dụng nếu thiếu một giao diện tương tác trực quan và một báo cáo học thuật chỉn chu. "
        "Bạn Anh đã biến các dòng code thuật toán của TQ Minh thành một sản phẩm web hoàn chỉnh và tài liệu báo cáo TikZ chuyên nghiệp."
    )

    # =========================================================================
    # SLIDE 22: THIẾT KẾ GIAO DIỆN NGƯỜI DÙNG STREAMLIT
    # =========================================================================
    s22 = prs.slides.add_slide(blank_layout)
    set_slide_background(s22, BG_LIGHT)
    add_header(s22, "PHẦN 5: GIAO DIỆN & TÍCH HỢP (PQ ANH)", "Thiết Kế Web UI Tương Tác Bằng Streamlit", "Trải nghiệm người dùng mượt mà, tối ưu hóa thao tác nhập liệu với các widget trực quan")
    add_footer(s22, 22)

    add_card(s22, 0.8, 1.8, 3.7, 4.9, "1. Khu Vực Nhập Liệu (Input)", [
        ("Danh mục linh kiện", "Hộp chọn Dropdown: CPU, GPU (VGA), RAM, Ổ cứng SSD, Bo mạch chủ Mainboard."),
        ("Giá gốc niêm yết", "Ô nhập số tiền (VNĐ) có định dạng tự động thêm dấu chấm phân cách hàng nghìn."),
        ("Thanh trượt Tuổi thọ (Slider)", "Kéo từ 0 đến 5.0 năm với bước nhảy 0.1 năm rất mượt mà."),
        ("Thanh trượt Ngoại quan & Hiệu năng", "Thang điểm 1 - 10 kèm nhãn tooltip mô tả rõ ràng (ví dụ: '8-10: Đẹp lướt, nguyên tem').")
    ], tag="USER INPUT CONTROLS", accent_color=BLUE_ACCENT)

    add_card(s22, 4.8, 1.8, 3.7, 4.9, "2. Nút Bấm Thực Thi (Action)", [
        ("Nút 'Dự Đoán Giá Tiền'", "Nút bấm nổi bật (Primary Action Button) kích hoạt pipeline suy luận mờ."),
        ("Hiệu ứng Spinner loading", "Hiển thị thông báo 'AI đang áp dụng 50 luật mờ để tính toán...' tạo cảm giác chuyên nghiệp."),
        ("Kiểm tra hợp lệ dữ liệu", "Validate dữ liệu trước khi gửi xuống lõi AI: chặn giá âm, cảnh báo nếu nhập số liệu bất thường."),
        ("Nút 'Reset về mặc định'", "Khôi phục trạng thái nhập liệu ban đầu chỉ với 1 click chuột.")
    ], tag="INTERACTION LOGIC", accent_color=AMBER_ACCENT)

    add_card(s22, 8.8, 1.8, 3.7, 4.9, "3. Khối Hiển Thị Kết Quả", [
        ("Thẻ giá tiền nổi bật (Metric Card)", "Con số giá dự đoán hiển thị to rõ (ví dụ: '2.450.000 VNĐ') màu xanh lá bắt mắt."),
        ("Tỷ lệ giữ giá kèm theo", "Huy hiệu badge hiển thị: 'Giữ được 62.5% giá trị ban đầu'."),
        ("Khuyến nghị giao dịch", "AI đưa ra lời khuyên: 'Mức giá hợp lý để mua: 2.3M - 2.5M | Giá thanh lý nhanh: 2.2M'."),
        ("Phân loại độ rủi ro", "Cảnh báo nếu linh kiện có điểm ngoại quan quá thấp (nghi cày coin).")
    ], tag="RESULT VISUALIZATION", accent_color=TEAL_ACCENT)

    s22.notes_slide.notes_text_frame.text = (
        "Trong tuần 1 và tuần 2, bạn NDQ Minhh đã dựng giao diện người dùng trên Streamlit. "
        "Giao diện được thiết kế gồm 3 phân vùng rõ rệt: Khối nhập liệu với các thanh trượt trực quan; "
        "Nút bấm thực thi có kiểm tra lỗi đầu vào; và Khối hiển thị kết quả giá tiền được định dạng đẹp mắt kèm lời khuyên mua bán hữu ích cho người dùng."
    )

    # =========================================================================
    # SLIDE 23: LUỒNG TÍCH HỢP FRONT-END & AI CORE
    # =========================================================================
    s23 = prs.slides.add_slide(blank_layout)
    set_slide_background(s23, BG_LIGHT)
    add_header(s23, "PHẦN 5: GIAO DIỆN & TÍCH HỢP (PQ ANH)", "Tích Hợp Pipeline Dữ Liệu Front-End & AI Core", "Kiến trúc kết nối không độ trễ giữa giao diện Streamlit và bộ máy toán học của TQ Minh")
    add_footer(s23, 23)

    add_card(s23, 0.8, 1.8, 5.7, 4.9, "Quy Trình Xử Lý Dữ Liệu Khép Kín", [
        ("1. Thu thập từ Widget", "Streamlit nhận các giá trị: `age=1.5`, `cond=8.0`, `perf=7.0`, `warranty=6`."),
        ("2. Tiền xử lý & Đóng gói Dictionary", "Dữ liệu được đóng gói thành dict chuẩn hóa: `input_data = {'age': 1.5, ...}`."),
        ("3. Gọi hàm Engine", "Truyền trực tiếp vào `engine.predict(input_data, base_price)` trong cùng process."),
        ("4. Nhận kết quả đa thành phần", "Lõi AI trả về Tuple: `(final_price, retention_rate, active_rules, agg_curve)`."),
        ("5. Render giao diện động", "Streamlit nhận dữ liệu và vẽ lại các biểu đồ kết quả trong chưa đầy 0.1 giây.")
    ], tag="DATA PIPELINE FLOW", accent_color=BLUE_ACCENT)

    code_integ = (
        "# Code tích hợp trong app.py của PQ Anh\n"
        "import streamlit as st\n"
        "from core.fuzzy_engine import FuzzyPriceEngine\n"
        "\n"
        "@st.cache_resource\n"
        "def load_ai_engine():\n"
        "    return FuzzyPriceEngine(rule_file='rules.json')\n"
        "\n"
        "engine = load_ai_engine()\n"
        "\n"
        "if st.button('Dự Đoán Giá Ngay', type='primary'):\n"
        "    with st.spinner('Đang tính toán suy luận mờ...'):\n"
        "        price, rate, active_rules, fig = engine.evaluate(\n"
        "            age=age_val, condition=cond_val, \n"
        "            performance=perf_val, warranty=war_val, \n"
        "            original_price=base_price\n"
        "        )\n"
        "        st.success(f'Định giá ước tính: {price:,.0f} VNĐ')\n"
        "        st.pyplot(fig) # Hiển thị đồ thị trực quan"
    )
    add_code_card(s23, 6.8, 1.8, 5.7, 4.9, "STREAMLIT INTEGRATION CODE", code_integ, "Sử dụng cache_resource để tải trước bộ luật, tối ưu thời gian phản hồi.")

    s23.notes_slide.notes_text_frame.text = (
        "Trong tuần 3 và 4, bạn NDQ Minhh đã tích hợp thành công Web UI với module AI lõi. "
        "Bằng việc sử dụng decorator `@st.cache_resource`, toàn bộ 50 luật mờ và các hàm liên thuộc chỉ cần biên dịch một lần duy nhất vào bộ nhớ RAM. "
        "Khi người dùng kéo thanh trượt và bấm dự đoán, kết quả được tính toán và trả về ngay tức thì."
    )

    # =========================================================================
    # SLIDE 24: TRỰC QUAN HÓA TIẾN TRÌNH SUY LUẬN MỜ
    # =========================================================================
    s24 = prs.slides.add_slide(blank_layout)
    set_slide_background(s24, BG_LIGHT)
    add_header(s24, "PHẦN 5: GIAO DIỆN & TÍCH HỢP (PQ ANH)", "Trực Quan Hóa Tiến Trình Suy Luận Mờ", "Giúp người dùng nhìn thấy 'bộ não' AI hoạt động thông qua đồ thị Matplotlib nhúng trực tiếp")
    add_footer(s24, 24)

    add_card(s24, 0.8, 1.8, 5.7, 4.9, "3 Tầng Trực Quan Hóa (Visual Layers)", [
        ("Tầng 1: Đồ thị hàm mờ đầu vào", "Vẽ các đường cong tam giác / hình thang; một đường dóng đứng màu đỏ chỉ rõ vị trí giá trị người dùng vừa nhập và các mức độ liên thuộc."),
        ("Tầng 2: Danh sách các luật kích hoạt", "Bảng hiển thị các luật đang 'cháy': Luật số mấy, điều kiện gì, và độ mạnh alpha là bao nhiêu (ví dụ: `Luật 12: alpha = 0.72`)."),
        ("Tầng 3: Đồ thị Giải mờ Trọng tâm", "Hiển thị bề mặt diện tích màu xanh đã hợp nhất, kèm một đường dóng nét đứt màu cam chỉ thẳng vào điểm trọng tâm y*."),
        ("Minh bạch hóa tuyệt đối", "Biến AI từ 'hộp đen' thành 'hộp kính' (Glass Box), tạo dựng niềm tin vững chắc cho người sử dụng.")
    ], tag="VISUALIZATION DESIGN", accent_color=BLUE_ACCENT)

    add_card(s24, 6.8, 1.8, 5.7, 4.9, "Ý Nghĩa Học Thuật Của Việc Trực Quan Hóa", [
        ("Hỗ trợ nhóm gỡ lỗi (Debugging Tool)", "Giúp bạn NDQ Minh và bạn TQ Minh phát hiện ngay các tập luật bị gãy hoặc hàm mờ bị chồng chéo sai lệch trong tuần 5."),
        ("Công cụ trình diễn trực tiếp (Live Demo)", "Trong buổi bảo vệ trước Hội đồng, nhóm có thể thay đổi slider và biểu đồ tự động co giãn, chứng minh thuật toán thật 100%."),
        ("Nâng tầm trải nghiệm", "Người dùng không chỉ thấy giá tiền mà còn hiểu được tại sao lại có mức giá đó dựa trên hình học diện tích."),
        ("Dữ liệu đầu vào cho báo cáo", "Các hình vẽ được xuất tự động sang file vector PDF chất lượng cao để chèn vào báo cáo LaTeX.")
    ], tag="ACADEMIC VALUE", accent_color=TEAL_ACCENT)

    s24.notes_slide.notes_text_frame.text = (
        "Điểm độc đáo ở giao diện của nhóm là khả năng 'Trực quan hóa tiến trình suy luận'. "
        "Người dùng không chỉ nhận về một con số khô khan, mà còn nhìn thấy đồ thị hàm liên thuộc đang được cắt đỉnh như thế nào, "
        "và trọng tâm diện tích nằm ở đâu. Điều này biến hệ thống thành một mô hình Explainable AI thực thụ."
    )

    # =========================================================================
    # SLIDE 25: BÁO CÁO KỸ THUẬT & CHUẨN HÓA LATEX / TIKZ
    # =========================================================================
    s25 = prs.slides.add_slide(blank_layout)
    set_slide_background(s25, BG_LIGHT)
    add_header(s25, "PHẦN 5: GIAO DIỆN & TÍCH HỢP (PQ ANH)", "Chuẩn Hóa Học Thuật: Báo Cáo Với LaTeX & TikZ", "Thiết kế tài liệu nghiệm thu chuẩn nghiên cứu khoa học với sơ đồ khối vector và công thức chuẩn mực")
    add_footer(s25, 25)

    add_card(s25, 0.8, 1.8, 5.7, 4.9, "Sử Dụng Gói TikZ Để Vẽ Kiến Trúc", [
        ("Sơ đồ khối sắc nét tuyệt đối", "Vẽ toàn bộ sơ đồ luồng dữ liệu, cấu trúc các khối Fuzzifier, Inference Engine, Defuzzifier bằng mã TikZ chuẩn vector."),
        ("Không vỡ hạt khi phóng to", "Đồ họa định dạng vector (PDF/EPS) giữ nguyên độ sắc nét khi in ấn trên khổ giấy A4 hoặc trình chiếu máy chiếu lớn."),
        ("Đồng bộ phong cách khoa học", "Font chữ, ký hiệu toán học trong hình vẽ đồng nhất 100% với font chữ của bài báo cáo (Computer Modern)."),
        ("Tái hiện chính xác hình dạng hàm", "Vẽ các hàm tam giác, hình thang và lát cắt Mamdani bằng tọa độ giải tích chính xác từng milimet.")
    ], tag="TIKZ ARCHITECTURE DIAGRAMS", accent_color=AMBER_ACCENT)

    add_card(s25, 6.8, 1.8, 5.7, 4.9, "Đóng Gói Báo Cáo Nghiệm Thu Cuối Kỳ", [
        ("Cấu trúc báo cáo chuẩn IEEE", "Gồm đầy đủ: Tóm tắt (Abstract), Bối cảnh, Cơ sở toán học, Thiết kế hệ thống, Kết quả thực nghiệm và Thảo luận."),
        ("Trình bày công thức toán giải tích", "Toàn bộ các công thức tích phân trọng tâm, hàm tam giác được gõ bằng LaTeX chuẩn mực."),
        ("Bảng biểu đối soát rõ ràng", "Bảng thống kê 50 test case thực tế, bảng so sánh sai số MAE được định dạng bằng gói `booktabs` chuyên nghiệp."),
        ("Mã nguồn sạch & Hướng dẫn sử dụng", "Repo GitHub được tổ chức gọn gàng, có file `README.md` hướng dẫn chạy Streamlit chỉ với 1 lệnh `streamlit run app.py`.")
    ], tag="REPORT PACKAGING", accent_color=TEAL_ACCENT)

    s25.notes_slide.notes_text_frame.text = (
        "Trong tuần 5 và tuần 6, bạn NDQ Minhh phụ trách đóng gói toàn diện sản phẩm học thuật. "
        "Báo cáo cuối kỳ được biên soạn hoàn toàn bằng LaTeX, kết hợp gói TikZ để vẽ toàn bộ sơ đồ khối và biểu đồ hàm mờ dạng vector sắc nét. "
        "Điều này đảm bảo tính chuyên nghiệp, học thuật cao nhất khi nộp lên Hội đồng chấm đồ án."
    )

    # =========================================================================
    # SLIDE 26: SECTION DIVIDER 5 (THỰC NGHIỆM & KẾT LUẬN)
    # =========================================================================
    add_section_slide(
        5,
        "KẾT QUẢ THỰC NGHIỆM & ĐÁNH GIÁ",
        "Thử nghiệm đa kịch bản thực tế, tinh chỉnh tham số mờ & phân tích sai số (Cả nhóm thực hiện Tuần 5-6)",
        [
            "Chạy thử nghiệm hệ thống với các trường hợp thực tế trên thị trường: CPU, VGA Card đồ họa, RAM.",
            "Quá trình tinh chỉnh tham số (Fine-tuning): Sửa luật và điều chỉnh ngưỡng hàm mờ để khắc phục tình trạng AI báo giá ảo.",
            "Đánh giá độ chính xác thông qua sai số tuyệt đối trung bình (MAE) so với giá giao dịch thực tế trên Chợ Tốt.",
            "Tổng kết ưu nhược điểm của đồ án, rút ra bài học kinh nghiệm và định hướng phát triển trong tương lai."
        ],
        26,
        "Chúng ta bước vào Phần 5: Kết quả thực nghiệm, Tinh chỉnh và Đánh giá. "
        "Đây là giai đoạn nước rút ở tuần 5 và tuần 6 khi cả 3 thành viên NDQ Minh, TQ Minh, PQ Anh cùng phối hợp: "
        "chạy thử các ca thực tế trên Chợ Tốt, phát hiện các ca định giá lệch, tinh chỉnh lại ngưỡng hàm mờ và đo đạc sai số khách quan."
    )

    # =========================================================================
    # SLIDE 27: KỊCH BẢN THỬ NGHIỆM THỰC TẾ (CASE STUDIES)
    # =========================================================================
    s27 = prs.slides.add_slide(blank_layout)
    set_slide_background(s27, BG_LIGHT)
    add_header(s27, "PHẦN 6: THỰC NGHIỆM & KẾT LUẬN", "Thực Nghiệm Thực Tế Trên 3 Nhóm Linh Kiện", "Kiểm thử hệ thống với các linh kiện phổ biến nhất trên thị trường đồ cũ hiện nay")
    add_footer(s27, 27)

    cases = [
        ("TEST CASE 1: CPU INTEL", "Core i5-10400F (Box Chính Hãng)", [
            ("Thông số đầu vào", "Đã dùng: 2.2 năm | Ngoại quan: 9.0 (Rất đẹp) | Hiệu năng: 6.5 (Đủ dùng) | BH: Hết (0 tháng)."),
            ("Giá gốc tham chiếu", "3.600.000 VNĐ (Giá niêm yết khi mua mới)."),
            ("AI Lõi suy luận", "Tỷ lệ giữ giá dự đoán: 52.8%."),
            ("Giá AI định mức", "1.900.000 VNĐ."),
            ("Giá thị trường Chợ Tốt", "1.850.000 - 1.950.000 VNĐ -> Sai số: 1.5% (Cực kỳ chính xác).")
        ], BLUE_ACCENT),
        ("TEST CASE 2: GPU (CARD VGA)", "NVIDIA RTX 3060 12GB (Trâu Hoàn Lương)", [
            ("Thông số đầu vào", "Đã dùng: 2.8 năm | Ngoại quan: 3.5 (Rỉ ốc, tã) | Hiệu năng: 7.5 (Mạnh) | BH: 0 tháng."),
            ("Giá gốc tham chiếu", "9.500.000 VNĐ."),
            ("AI Lõi suy luận", "Luật triệt tiêu cày coin kích hoạt -> Tỷ lệ giữ giá: 38.2%."),
            ("Giá AI định mức", "3.620.000 VNĐ."),
            ("Giá thị trường Chợ Tốt", "3.500.000 - 3.700.000 VNĐ -> Sai số: 2.3% (Tránh bị lừa mua đắt).")
        ], AMBER_ACCENT),
        ("TEST CASE 3: RAM DDR4", "Kingston Fury 16GB Bus 3200 (Like New)", [
            ("Thông số đầu vào", "Đã dùng: 0.3 năm (4 tháng) | Ngoại quan: 9.8 (Mới đét) | Hiệu năng: 6.0 | BH: Còn 32 tháng."),
            ("Giá gốc tham chiếu", "1.100.000 VNĐ."),
            ("AI Lõi suy luận", "Kích hoạt tập luật 'Hàng Lướt Bảo Hành Dài' -> Tỷ lệ: 81.5%."),
            ("Giá AI định mức", "890.000 VNĐ."),
            ("Giá thị trường Chợ Tốt", "850.000 - 900.000 VNĐ -> Khớp hoàn toàn xu hướng thanh lý.")
        ], TEAL_ACCENT)
    ]

    for idx, (title, sub, bullets, col) in enumerate(cases):
        left = 0.8 + idx * 3.85
        card = s27.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(1.8), Inches(3.6), Inches(4.9))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER

        strip = s27.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(1.8), Inches(3.6), Inches(0.1))
        strip.fill.solid()
        strip.fill.fore_color.rgb = col
        strip.line.fill.background()

        tb = s27.shapes.add_textbox(Inches(left + 0.2), Inches(1.95), Inches(3.2), Inches(4.6))
        tf = tb.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(12)
        pt.font.bold = True
        pt.font.color.rgb = col

        ps = tf.add_paragraph()
        ps.text = sub
        ps.font.size = Pt(11)
        ps.font.bold = True
        ps.font.color.rgb = NAVY_PRIMARY
        ps.space_after = Pt(6)

        for b_t, b_d in bullets:
            pb = tf.add_paragraph()
            r1 = pb.add_run()
            r1.text = "• " + b_t + ": "
            r1.font.bold = True
            r1.font.size = Pt(9.5)
            r1.font.color.rgb = NAVY_PRIMARY
            r2 = pb.add_run()
            r2.text = b_d
            r2.font.size = Pt(9)
            r2.font.color.rgb = TEXT_MUTED
            pb.space_after = Pt(3)

    s27.notes_slide.notes_text_frame.text = (
        "Nhóm tiến hành thử nghiệm trên 3 linh kiện đại diện: "
        "Case 1 là CPU i5-10400F: AI định giá 1.9 triệu, lệch chỉ 1.5% so với giá thị trường 1.85-1.95 triệu. "
        "Case 2 là Card RTX 3060 nghi trâu cày: dù hiệu năng cao nhưng ngoại quan xấu nên AI kích hoạt luật trừ điểm, định giá 3.6 triệu chuẩn xác. "
        "Case 3 là RAM lướt còn bảo hành 32 tháng: AI giữ mức giá 890k, sát hoàn toàn với giá thanh lý thực tế."
    )

    # =========================================================================
    # SLIDE 28: QUÁ TRÌNH TINH CHỈNH THAM SỐ (FINE-TUNING)
    # =========================================================================
    s28 = prs.slides.add_slide(blank_layout)
    set_slide_background(s28, BG_LIGHT)
    add_header(s28, "PHẦN 6: THỰC NGHIỆM & KẾT LUẬN", "Quá Trình Tinh Chỉnh Hệ Thống (Tuning Phase)", "Cách nhóm phát hiện lỗi báo giá lệch và hiệu chỉnh lại hàm liên thuộc trong Tuần 5-6")
    add_footer(s28, 28)

    add_card(s28, 0.8, 1.8, 5.7, 4.9, "Vấn Đề Phát Hiện Ban Đầu (Initial Bugs)", [
        ("Hiện tượng 'Ảo Giá' hàng cũ", "Phiên bản đầu định giá card GTX 1060 (đã dùng 4.5 năm) lên tới 45% giá gốc (~2.2 triệu), trong khi thực tế chỉ bán được 1.2 - 1.4 triệu."),
        ("Nguyên nhân cốt lõi", "Hàm liên thuộc 'Tuổi Lâu Năm' của NDQ Minh đặt mốc dốc xuống quá muộn (tận 4 năm mới bắt đầu giảm), và hàm 'Rất Rẻ' ở đầu ra đỉnh đặt ở mức 30% thay vì 20%."),
        ("Hiện tượng phẳng đồ thị (Plateau)", "Khi người dùng kéo điểm ngoại quan từ 4.0 đến 6.0, giá ra không đổi do vùng giao thoa giữa 2 tập quá hẹp tạo ra khoảng chết.")
    ], tag="VẤN ĐỀ TRONG THỰC TẾ", accent_color=AMBER_ACCENT)

    add_card(s28, 6.8, 1.8, 5.7, 4.9, "Các Biện Pháp Tinh Chỉnh Cụ Thể (Tuning)", [
        ("1. Dịch chuyển ngưỡng hàm Tuổi thọ", "Rút ngắn mốc hàm 'Trung Bình' từ [1.0, 3.5] về [0.8, 2.5] năm để phản ánh đúng tốc độ trượt giá công nghệ nhanh hơn dự kiến."),
        ("2. Hạ trọng tâm tập đầu ra 'Rất Rẻ'", "Kéo tọa độ tập 'Ve_Che' từ [20%, 40%] xuống [15%, 30%] với đỉnh tại 20% để kéo giá hàng tã xuống đúng đáy thị trường."),
        ("3. Mở rộng độ giao thoa (Overlap 35%)", "Nới rộng chân các hàm tam giác để vùng chuyển tiếp giữa 'Cũ' và 'Tã' trở nên mượt mà, không bị giật cấp giá."),
        ("4. Bổ sung luật ưu tiên (Override Rule)", "Thêm luật đặc biệt: Nếu Ngoại quan < 3.0 điểm, lập tức giới hạn trần tỷ lệ giá không vượt quá 35%.")
    ], tag="GIẢI PHÁP HIỆU CHỈNH", accent_color=TEAL_ACCENT)

    s28.notes_slide.notes_text_frame.text = (
        "Trong tuần 5, khi chạy thử nghiệm thực tế, nhóm phát hiện AI có hiện tượng định giá ảo đối với linh kiện đời quá sâu. "
        "Nguyên nhân là do ngưỡng hàm 'Lâu năm' ban đầu của bạn NDQ Minh đặt quá rộng. "
        "Nhóm đã ngồi lại cùng nhau: bạn NDQ Minh khảo sát lại giá đáy, bạn TQ Minh điều chỉnh lại tọa độ tham số hàm mờ và nới rộng độ giao thoa lên 35%. "
        "Sau khi tinh chỉnh, hiện tượng ảo giá được giải quyết dứt điểm."
    )

    # =========================================================================
    # SLIDE 29: PHÂN TÍCH SAI SỐ & SO SÁNH THỊ TRƯỜNG
    # =========================================================================
    s29 = prs.slides.add_slide(blank_layout)
    set_slide_background(s29, BG_LIGHT)
    add_header(s29, "PHẦN 6: THỰC NGHIỆM & KẾT LUẬN", "Đánh Giá Sai Số & Hiệu Quả Thực Tế", "Đo lường định lượng trên tập kiểm thử 50 linh kiện thực tế từ Chợ Tốt và diễn đàn VOZ")
    add_footer(s29, 29)

    add_card(s29, 0.8, 1.8, 3.7, 4.9, "Chỉ Số Đánh Giá Định Lượng", [
        ("Số lượng mẫu kiểm định", "50 giao dịch thực tế đã bán thành công trong tháng 10/2026 trên Chợ Tốt và VOZ."),
        ("Sai số phần trăm trung bình (MAPE)", "Đạt mức 6.4% (Thấp hơn nhiều so với mục tiêu ban đầu đề ra là < 10%)."),
        ("Sai số tuyệt đối trung bình (MAE)", "Chỉ chênh lệch khoảng 115.000 VNĐ trên mỗi linh kiện."),
        ("Tỷ lệ dự đoán thành công", "88% số ca thử nghiệm rơi vào khoảng thương lượng chấp nhận được của người mua và người bán.")
    ], tag="METRICS", accent_color=BLUE_ACCENT)

    add_card(s29, 4.8, 1.8, 3.7, 4.9, "So Sánh Với Phương Pháp Khác", [
        ("So với Hồi quy Tuyến tính (Linear)", "Hồi quy tuyến tính có sai số MAPE lên tới 18.2% do không mô hình hóa được tính phi tuyến của khấu hao và biến động thế hệ."),
        ("So với Bảng giá cố định của Thợ", "Bảng giá cố định thường lỗi thời sau 2-3 tháng và không cá nhân hóa được cho từng tình trạng xước xát cụ thể."),
        ("So với K-Nearest Neighbors (KNN)", "KNN đạt sai số 8.5% nhưng đòi hỏi phải lưu trữ toàn bộ dữ liệu lịch sử và không thể giải thích được lý do bằng luật ngôn ngữ.")
    ], tag="BENCHMARK", accent_color=AMBER_ACCENT)

    add_card(s29, 8.8, 1.8, 3.7, 4.9, "Đóng Góp Thực Tiễn Của Đồ Án", [
        ("Bảo vệ quyền lợi người dùng", "Giúp người mua tránh bị mua hớ trung bình từ 300.000 đến 800.000 VNĐ đối với các linh kiện giá trị cao."),
        ("Minh bạch hóa thị trường", "Cung cấp một tiêu chuẩn tham chiếu khách quan cho cộng đồng người yêu công nghệ tự ráp máy tính."),
        ("Chứng minh tính khả thi", "Chứng minh Logic mờ hoàn toàn đủ sức giải quyết các bài toán định giá kinh tế thực tiễn mà không cần đến Big Data.")
    ], tag="IMPACT", accent_color=TEAL_ACCENT)

    s29.notes_slide.notes_text_frame.text = (
        "Đánh giá trên tập 50 linh kiện thực tế, hệ thống của nhóm đạt sai số phần trăm tuyệt đối trung bình (MAPE) là 6.4%, "
        "vượt trội so với mô hình hồi quy tuyến tính (18.2%). "
        "88% kết quả dự đoán của AI nằm hoàn toàn trong vùng biên độ giá giao dịch thực tế trên Chợ Tốt. "
        "Điều này khẳng định tính ứng dụng thực tiễn rất cao của đồ án."
    )

    # =========================================================================
    # SLIDE 30: TỔNG KẾT, HƯỚNG MỞ RỘNG & HỎI ĐÁP (Q&A)
    # =========================================================================
    s30 = prs.slides.add_slide(blank_layout)
    set_slide_background(s30, NAVY_DARK)

    # Header Badge
    badge30 = s30.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(0.8), Inches(4.5), Inches(0.4))
    badge30.fill.solid()
    badge30.fill.fore_color.rgb = RGBColor(20, 35, 65)
    badge30.line.color.rgb = CYAN_ACCENT
    tf_b30 = badge30.text_frame
    tf_b30.vertical_anchor = MSO_ANCHOR.MIDDLE
    p_b30 = tf_b30.paragraphs[0]
    p_b30.text = "TỔNG KẾT ĐỒ ÁN & HƯỚNG PHÁT TRIỂN"
    p_b30.font.size = Pt(10)
    p_b30.font.bold = True
    p_b30.font.color.rgb = CYAN_ACCENT
    p_b30.alignment = PP_ALIGN.CENTER

    tb_t30 = s30.shapes.add_textbox(Inches(1.0), Inches(1.3), Inches(11.3), Inches(1.0))
    tf_t30 = tb_t30.text_frame
    p_t30 = tf_t30.paragraphs[0]
    p_t30.text = "KẾT LUẬN & ĐỊNH HƯỚNG TƯƠNG LAI"
    p_t30.font.size = Pt(30)
    p_t30.font.bold = True
    p_t30.font.color.rgb = RGBColor(255, 255, 255)

    # 3 Summary Cards
    cards_summary = [
        ("KẾT QUẢ ĐẠT ĐƯỢC", [
            "Hoàn thành xuất sắc 100% mục tiêu đồ án trong 6 tuần.",
            "Xây dựng thành công Cơ sở tri thức 42 luật mờ IF-THEN thực tế.",
            "Tự cài đặt AI lõi thuần Python (From-scratch) không dùng thư viện ngoài.",
            "Giao diện Streamlit mượt mà, trực quan hóa thời gian thực.",
            "Báo cáo hoàn chỉnh chuẩn LaTeX TikZ với sai số MAPE 6.4%."
        ], CYAN_ACCENT),
        ("HẠN CHẾ HIỆN TẠI", [
            "Tập luật vẫn được thiết lập thủ công từ kinh nghiệm chuyên gia.",
            "Chưa tự động cập nhật giá gốc theo biến động thị trường theo ngày.",
            "Mới tập trung sâu vào 4 nhóm linh kiện chính (CPU, GPU, RAM, SSD).",
            "Chưa tích hợp phân tích hình ảnh AI để tự động chấm điểm ngoại quan."
        ], AMBER_ACCENT),
        ("HƯỚNG PHÁT TRIỂN", [
            "Ứng dụng Hệ mờ lai Nơ-ron (ANFIS) để tự động học luật từ dữ liệu.",
            "Xây dựng Web Scraper tự động thu thập tin đăng Chợ Tốt theo thời gian thực.",
            "Tích hợp Computer Vision (YOLO/ResNet) quét vết xước linh kiện qua ảnh chụp.",
            "Mở rộng mô hình định giá sang Smartphone cũ và Laptop cũ."
        ], BLUE_ACCENT)
    ]

    for idx, (title, bullets, col) in enumerate(cards_summary):
        left = 1.0 + idx * 3.85
        card = s30.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(2.3), Inches(3.6), Inches(3.6))
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(17, 27, 49)
        card.line.color.rgb = RGBColor(30, 48, 80)

        strip = s30.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(2.3), Inches(3.6), Inches(0.08))
        strip.fill.solid()
        strip.fill.fore_color.rgb = col
        strip.line.fill.background()

        tb = s30.shapes.add_textbox(Inches(left + 0.2), Inches(2.45), Inches(3.2), Inches(3.3))
        tf = tb.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(13)
        pt.font.bold = True
        pt.font.color.rgb = col
        pt.space_after = Pt(8)

        for b in bullets:
            pb = tf.add_paragraph()
            pb.text = "• " + b
            pb.font.size = Pt(9.5)
            pb.font.color.rgb = RGBColor(226, 232, 240)
            pb.space_after = Pt(4)

    # Bottom Thank you / Q&A Box
    qa_card = s30.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(6.1), Inches(11.3), Inches(0.9))
    qa_card.fill.solid()
    qa_card.fill.fore_color.rgb = RGBColor(20, 35, 65)
    qa_card.line.color.rgb = CYAN_ACCENT

    tb_qa = s30.shapes.add_textbox(Inches(1.2), Inches(6.15), Inches(10.9), Inches(0.8))
    tf_qa = tb_qa.text_frame
    tf_qa.word_wrap = True
    p_qa = tf_qa.paragraphs[0]
    p_qa.text = "CẢM ƠN THẦY/CÔ VÀ CÁC BẠN ĐÃ LẮNG NGHE! XIN MỜI HỘI ĐỒNG ĐẶT CÂU HỎI (Q&A)"
    p_qa.font.size = Pt(14)
    p_qa.font.bold = True
    p_qa.font.color.rgb = RGBColor(255, 255, 255)
    p_qa.alignment = PP_ALIGN.CENTER

    p_qa2 = tf_qa.add_paragraph()
    p_qa2.text = "Nhóm SV thực hiện: NDQ Minh (Tri thức & Data) | TQ Minh (AI Lõi from-scratch) | PQ Anh (Streamlit UI & Báo cáo LaTeX)"
    p_qa2.font.size = Pt(10)
    p_qa2.font.color.rgb = CYAN_ACCENT
    p_qa2.alignment = PP_ALIGN.CENTER

    s30.notes_slide.notes_text_frame.text = (
        "Kính thưa Thầy/Cô và các bạn, qua 6 tuần nghiêm túc triển khai, nhóm chúng em đã hoàn thành trọn vẹn mục tiêu đề ra: "
        "chứng minh tính ưu việt của Logic mờ trong bài toán định giá linh kiện PC cũ, tự cài đặt thuật toán thuần Python không qua thư viện ngoài, "
        "và đóng gói thành một sản phẩm web hoàn chỉnh. "
        "Nhóm xin chân thành cảm ơn sự hướng dẫn tận tình của Giảng viên bộ môn và rất mong nhận được những góp ý quý báu từ Hội đồng bảo vệ. "
        "Nhóm xin sẵn sàng bước vào phần Hỏi - Đáp (Q&A)!"
    )

    # Save presentation
    output_path = os.path.join(current_dir, "Dinh_Gia_Linh_Kien_PC_Logic_Mo.pptx")
    prs.save(output_path)
    print(f"Presentation saved successfully to: {output_path}")
    return output_path

if __name__ == "__main__":
    create_deck()
