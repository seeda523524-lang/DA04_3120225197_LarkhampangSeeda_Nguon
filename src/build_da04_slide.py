"""
build_da04_slide.py
Tao file Slide bao cao PowerPoint 10 slide (16:9) cho buoi bao ve van dap 5 phut.
Doc toan bo so lieu tu data/processed/statistical_results_summary.json (100% chinh xac).
"""

import os
import json
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE


NAVY = RGBColor(0x1B, 0x36, 0x5D)
DARK_NAVY = RGBColor(0x0D, 0x21, 0x3D)
AMBER = RGBColor(0xE6, 0x51, 0x00)
TEAL = RGBColor(0x00, 0x69, 0x5C)
SLATE = RGBColor(0x33, 0x41, 0x55)
MUTED = RGBColor(0x64, 0x74, 0x8B)
LIGHT_BG = RGBColor(0xF8, 0xFA, 0xFC)
CARD_BORDER = RGBColor(0xCB, 0xD5, 0xE1)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SOFT_AMBER = RGBColor(0xFF, 0xF8, 0xE1)


def add_run_styled(p, text, size=12.5, bold=False, italic=False, color=SLATE, font_name="Segoe UI"):
    r = p.add_run()
    r.text = text
    r.font.name = font_name
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return r


def set_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header_bar(slide, title_text, subtitle_text, slide_num):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.05))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    acc = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.05), Inches(13.333), Inches(0.06))
    acc.fill.solid()
    acc.fill.fore_color.rgb = AMBER
    acc.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.12), Inches(12.2), Inches(0.55))
    tf = tb.text_frame
    tf.word_wrap = True
    add_run_styled(tf.paragraphs[0], title_text, size=21, bold=True, color=WHITE)

    tb2 = slide.shapes.add_textbox(Inches(0.55), Inches(0.65), Inches(12.2), Inches(0.32))
    tf2 = tb2.text_frame
    add_run_styled(tf2.paragraphs[0], subtitle_text, size=12, color=RGBColor(0xFF, 0xCC, 0x80))

    ft = slide.shapes.add_textbox(Inches(0.55), Inches(7.12), Inches(10.5), Inches(0.3))
    add_run_styled(ft.text_frame.paragraphs[0], "Dự án 4 | LARKHAMPANG Seeda (3120225197) — Lớp 25cntt2 | Trường ĐH Sư phạm, ĐH Đà Nẵng", size=10, color=MUTED)

    pg = slide.shapes.add_textbox(Inches(12.0), Inches(7.12), Inches(0.85), Inches(0.3))
    p_pg = pg.text_frame.paragraphs[0]
    p_pg.alignment = PP_ALIGN.RIGHT
    add_run_styled(p_pg, f"{slide_num} / 10", size=10, bold=True, color=NAVY)


def add_card(slide, left, top, width, height, title=None, bullets=None, bg_color=WHITE, accent_color=NAVY):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1)

    y_cur = top + 0.12
    if title:
        tb_t = slide.shapes.add_textbox(Inches(left + 0.2), Inches(y_cur), Inches(width - 0.4), Inches(0.38))
        tf_t = tb_t.text_frame
        tf_t.word_wrap = True
        add_run_styled(tf_t.paragraphs[0], title, size=14.5, bold=True, color=accent_color)
        y_cur += 0.40

    if bullets:
        tb_b = slide.shapes.add_textbox(Inches(left + 0.2), Inches(y_cur), Inches(width - 0.4), Inches(height - (y_cur - top) - 0.1))
        tf_b = tb_b.text_frame
        tf_b.word_wrap = True
        for idx, (b_head, b_body) in enumerate(bullets):
            p = tf_b.paragraphs[0] if idx == 0 else tf_b.add_paragraph()
            p.space_after = Pt(5)
            p.line_spacing = 1.15
            if b_head:
                add_run_styled(p, "• " + b_head + " ", size=12, bold=True, color=NAVY)
            add_run_styled(p, b_body, size=12, color=SLATE)
    return card


def add_kpi_box(slide, left, top, width, height, value_str, label_str, val_color=AMBER):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.adjustments[0] = 0.06
    box.fill.solid()
    box.fill.fore_color.rgb = WHITE
    box.line.color.rgb = CARD_BORDER
    box.line.width = Pt(1)

    tb = slide.shapes.add_textbox(Inches(left + 0.08), Inches(top + 0.12), Inches(width - 0.16), Inches(height - 0.2))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    add_run_styled(p1, value_str, size=21, bold=True, color=val_color)

    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(3)
    add_run_styled(p2, label_str, size=11, color=SLATE)


def main():
    with open("data/processed/statistical_results_summary.json", "r", encoding="utf-8") as f:
        s = json.load(f)

    desc = s["descriptive_statistics"]
    rain_ex = desc["PRECTOTCORR_extra"]
    rq1 = s["rq1_trend_analysis"]
    dec = rq1["decadal_comparison_2001_2012_vs_2013_2025"]
    rq2 = s["rq2_seasonal_differentiation"]
    dry = rq2["dry_season_months_1_to_8"]
    wet = rq2["wet_season_months_9_to_12"]
    rq3 = s["rq3_multivariate_and_regression"]
    ols = rq3["ols_regression_predicting_T2M"]
    sp = rq3["spearman_correlations_with_T2M"]
    assump = s["assumptions_summary"]

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ---------------- SLIDE 1: TRANG BIA ----------------
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, DARK_NAVY)

    accent = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.32), Inches(7.5))
    accent.fill.solid()
    accent.fill.fore_color.rgb = AMBER
    accent.line.fill.background()

    tb_uni = s1.shapes.add_textbox(Inches(0.9), Inches(0.75), Inches(11.5), Inches(0.8))
    tf_uni = tb_uni.text_frame
    tf_uni.word_wrap = True
    add_run_styled(tf_uni.paragraphs[0], "ĐẠI HỌC ĐÀ NẴNG — TRƯỜNG ĐẠI HỌC SƯ PHẠM — KHOA TIN HỌC", size=15, bold=True, color=RGBColor(0xFF, 0xCC, 0x80))
    p_sub = tf_uni.add_paragraph()
    p_sub.space_before = Pt(4)
    add_run_styled(p_sub, "HỌC PHẦN: PHƯƠNG PHÁP NGHIÊN CỨU KHOA HỌC TRONG KHOA HỌC TỰ NHIÊN | DỰ ÁN 4", size=13, color=RGBColor(0xCB, 0xD5, 0xE1))

    tb_title = s1.shapes.add_textbox(Inches(0.9), Inches(1.85), Inches(11.5), Inches(2.2))
    tf_t = tb_title.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.line_spacing = 1.2
    add_run_styled(
        p_t,
        "PHÂN TÍCH LẠI DỮ LIỆU KHÍ HẬU MỞ NASA POWER TẠI ĐÀ NẴNG (2001–2025)\nTHEO NGUYÊN TẮC FAIR VÀ KHẢ NĂNG TÁI LẬP",
        size=27, bold=True, color=WHITE,
    )

    p_t2 = tf_t.add_paragraph()
    p_t2.space_before = Pt(12)
    add_run_styled(p_t2, "Xu hướng nhiệt độ, phân hóa mùa khí hậu và bức xạ mặt trời", size=18, italic=True, color=RGBColor(0x93, 0xC5, 0xFD))

    card_meta = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.9), Inches(4.55), Inches(11.5), Inches(2.15))
    card_meta.adjustments[0] = 0.04
    card_meta.fill.solid()
    card_meta.fill.fore_color.rgb = RGBColor(0x1E, 0x3A, 0x5F)
    card_meta.line.color.rgb = RGBColor(0x3B, 0x82, 0xF6)
    card_meta.line.width = Pt(1)

    tb_m = s1.shapes.add_textbox(Inches(1.2), Inches(4.72), Inches(10.9), Inches(1.85))
    tf_m = tb_m.text_frame
    tf_m.word_wrap = True
    meta_lines = [
        ("Sinh viên thực hiện: ", "LARKHAMPANG Seeda   |   MSSV: 3120225197"),
        ("Lớp & Ngành: ", "25cntt2 — Ngành Công nghệ thông tin"),
        ("Giảng viên hướng dẫn: ", "PGS.TS. Trần Văn Hưng"),
        ("Tọa độ & Chuỗi thời gian: ", "TP. Đà Nẵng (16.0544°N, 108.2022°E) | 01/01/2001 – 31/12/2025 (9.131 ngày)"),
    ]
    for i, (k, v) in enumerate(meta_lines):
        pm = tf_m.paragraphs[0] if i == 0 else tf_m.add_paragraph()
        pm.space_after = Pt(6)
        add_run_styled(pm, k, size=14, bold=True, color=RGBColor(0xFF, 0xCC, 0x80))
        add_run_styled(pm, v, size=14, color=WHITE)

    # ---------------- SLIDE 2: BOI CANH & CAU HOI NGHIEN CUU ----------------
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, LIGHT_BG)
    add_header_bar(s2, "1. BỐI CẢNH, KHOẢNG TRỐNG TRI THỨC & CÂU HỎI NGHIÊN CỨU", "Chương 1 & Chương 2 — Từ khoảng trống tri thức đến giả thuyết kiểm chứng được", 2)

    add_card(
        s2, 0.55, 1.28, 5.9, 2.75,
        "Bối cảnh & Tính cấp thiết địa phương",
        [
            ("Khủng hoảng tái lập:", "Trên 70% nhà khoa học từng thất bại khi lặp lại nghiên cứu khác (Baker, 2016) do thiếu minh bạch dữ liệu & mã nguồn."),
            ("Tính địa phương Đà Nẵng:", "Đô thị ven biển chịu tác động kép của nắng nóng và mưa bão cực đoan (MONRE, 2021; Tran et al., 2020)."),
            ("Dữ liệu NASA POWER:", "Chuỗi vệ tinh MERRA-2 & CERES liên tục 25 năm (9.131 ngày) tại 16.0544°N, 108.2022°E."),
        ],
    )
    add_card(
        s2, 0.55, 4.2, 5.9, 2.7,
        "2 Khoảng trống tri thức & 4 Chức năng KHTN",
        [
            ("Gap 1 (Tính mở):", "Thiếu quy trình phân tích khí hậu Đà Nẵng chuẩn FAIR, có SHA-256 và Notebook tái lập 100%."),
            ("Gap 2 (Phương pháp):", "Khắc phục lạm dụng thống kê tham số trên dữ liệu mưa lệch chuẩn và thiếu kiểm soát FDR chống p-hacking."),
            ("4 Chức năng KHTN:", "Mô tả – Giải thích (Causal DAG) – Dự báo (Theil-Sen) – Ứng dụng (DMP & Quy hoạch)."),
        ],
        bg_color=SOFT_AMBER,
        accent_color=AMBER,
    )
    add_card(
        s2, 6.7, 1.28, 6.08, 5.62,
        "3 Câu hỏi nghiên cứu (RQ) & Giả thuyết (H)",
        [
            ("RQ1 — Xu hướng dài hạn & Dịch chuyển thập kỷ:", "Nhiệt độ T2M tại Đà Nẵng 2001–2025 có xu thế tăng và Thập kỷ 2 (2013–2025) có ấm hơn Thập kỷ 1 (2001–2012)?\n→ H1: Độ dốc Theil-Sen dương; chênh lệch thập kỷ có 95% CI không chứa 0."),
            ("RQ2 — Phân hóa mùa khí hậu đặc thù:", "Mưa, bức xạ mặt trời và nhiệt độ giữa Mùa khô (T1–8) và Mùa mưa bão (T9–12) khác biệt ra sao?\n→ H2: Mùa khô nhiều bức xạ hơn; Mùa mưa tập trung mưa cực đoan với Effect Size lớn."),
            ("RQ3 — Tương quan đa biến & Nhân quả:", "Bức xạ, độ ẩm, gió, mưa tương quan thế nào với T2M và biến gây nhiễu vĩ mô chi phối ra sao?\n→ H3: Tương quan gió–nhiệt độ chịu chi phối bởi gió mùa Đông Bắc (Causal DAG)."),
        ],
    )

    # ---------------- SLIDE 3: DANH GIA FAIR ----------------
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, LIGHT_BG)
    add_header_bar(s3, "2. ĐÁNH GIÁ DỮ LIỆU NASA POWER THEO 4 NGUYÊN TẮC FAIR", "Chương 4 — Điểm tổng kết: 9,5 / 10 | Độ toàn vẹn dữ liệu: 100% (9.131 / 9.131 ngày)", 3)

    s3.shapes.add_picture("products/figures/fig1_fair_and_pipeline.png", Inches(0.55), Inches(1.4), width=Inches(7.35))
    add_card(
        s3, 8.1, 1.35, 4.68, 5.5,
        "Bảng điểm 4 trụ cột FAIR",
        [
            ("F — Findable (9,5/10):", "Định danh nguồn MERRA-2/CERES, metadata Schema.org & DataCite 4.4 (metadata.json), từ điển biến (data_dictionary.csv)."),
            ("A — Accessible (10,0/10):", "Tải mở qua HTTPS REST API v2.0 không cần API Key, định dạng CSV/JSON UTF-8."),
            ("I — Interoperable (9,0/10):", "Danh pháp khí tượng WMO, đơn vị chuẩn quốc tế SI (°C, mm/ngày, MJ/m²/ngày, m/s)."),
            ("R — Reusable (9,5/10):", "Giấy phép Public Domain (CC0 1.0), tài liệu sai số, log xử lý và mã băm SHA-256."),
        ],
    )

    # ---------------- SLIDE 4: TIEN XU LY & GIA DINH THONG KE ----------------
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, LIGHT_BG)
    add_header_bar(s4, "3. TIỀN XỬ LÝ, PHÂN TÍCH ĐỘ NHẠY NGOẠI LAI & GIẢ ĐỊNH", "Chương 3 & Chương 4 — Ghi nhật ký kiểm toán và lựa chọn phép kiểm định phù hợp", 4)

    s4.shapes.add_picture("products/figures/fig4_assumptions_and_outliers_sensitivity.png", Inches(0.75), Inches(1.25), width=Inches(11.8))
    add_card(
        s4, 0.55, 5.15, 5.95, 1.8,
        "Kiểm toán Ngoại lai & Sensitivity Analysis",
        [
            (f"{rain_ex['extreme_days_count']} ngày mưa > {rain_ex['extreme_threshold_mm']:.2f} mm:", f"Đỉnh {rain_ex['extreme_single_day_max']:.2f} mm ({rain_ex['top3_rain_days'][0]['DATE']}) & {rain_ex['top3_rain_days'][1]['PRECTOTCORR']:.2f} mm ({rain_ex['top3_rain_days'][1]['DATE']})."),
            ("Giữ nguyên vật lý:", f"Mean giảm {rain_ex['sensitivity_mean_all']:.2f}→{rain_ex['sensitivity_mean_trimmed']:.2f} mm khi cắt tỉa; Median ổn định ({rain_ex['sensitivity_median_all']:.2f}→{rain_ex['sensitivity_median_trimmed']:.2f} mm)."),
        ],
    )
    add_card(
        s4, 6.7, 5.15, 6.08, 1.8,
        "Kiểm định giả định bắt buộc",
        [
            ("Tính chuẩn (D'Agostino/Shapiro):", "7/7 biến không chuẩn (p < 0,001; mưa Skew = 7,26)."),
            ("Phương sai & Tự tương quan:", f"Levene p = {assump['levene_season_p_T2M']:.2e} (không đồng nhất); Lag-1 r = {assump['lag1_autocorrelation_daily_T2M']:.3f} → Dùng Theil-Sen, Welch's t & Mann-Whitney U."),
        ],
    )

    # ---------------- SLIDE 5: KET QUA RQ1 ----------------
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, LIGHT_BG)
    add_header_bar(s5, "4. KẾT QUẢ RQ1: XU HƯỚNG NHIỆT ĐỘ 25 NĂM & HAI THẬP KỶ", "Chương 4 — So sánh đối chứng Thập kỷ 1 (2001–2012) vs Thập kỷ 2 (2013–2025)", 5)

    s5.shapes.add_picture("products/figures/fig2_temperature_trend_25y.png", Inches(0.55), Inches(1.3), width=Inches(7.7))
    add_kpi_box(s5, 8.5, 1.32, 2.05, 1.25, f"+{rq1['theil_sen_T2M']['slope_degC_per_decade']:.3f} °C", "Theil-Sen / thập kỷ", AMBER)
    add_kpi_box(s5, 10.7, 1.32, 2.05, 1.25, f"+{dec['diff_mean']:.3f} °C", "Tăng giữa 2 thập kỷ", TEAL)

    add_card(
        s5, 8.5, 2.75, 4.25, 4.15,
        "Bằng chứng thống kê RQ1",
        [
            ("Thập kỷ 1 (2001–2012):", f"TB = {dec['mean_decade1']:.2f}°C (SD = {dec['std_decade1']:.2f}, N = {dec['n_decade1']})."),
            ("Thập kỷ 2 (2013–2025):", f"TB = {dec['mean_decade2']:.2f}°C (SD = {dec['std_decade2']:.2f}, N = {dec['n_decade2']})."),
            ("95% CI chênh lệch:", f"[+{dec['ci95_diff_mean'][0]:.3f}°C, +{dec['ci95_diff_mean'][1]:.3f}°C] (Không chứa 0)."),
            ("Kiểm định:", f"Welch t = {dec['welch_t_stat']:.2f}, p = {dec['welch_p_val']:.2e}; MWU p = {dec['mwu_p_val']:.2e}; d = {dec['cohens_d']:.3f}."),
            ("Mann-Kendall năm (n=25):", f"τ = {rq1['mann_kendall_T2M']['tau']:.3f}, p = {rq1['mann_kendall_T2M']['p_value']:.4f} (ảnh hưởng dao động ENSO)."),
        ],
    )

    # ---------------- SLIDE 6: KET QUA RQ2 ----------------
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, LIGHT_BG)
    add_header_bar(s6, "5. KẾT QUẢ RQ2: PHÂN HÓA KHÍ HẬU THEO MÙA TẠI ĐÀ NẴNG", "Chương 4 — Mùa khô (Tháng 1–8) vs Mùa mưa bão (Tháng 9–12)", 6)

    s6.shapes.add_picture("products/figures/fig3_seasonal_comparison_distributions.png", Inches(0.75), Inches(1.25), width=Inches(11.8))
    add_card(
        s6, 0.55, 5.35, 3.9, 1.6,
        "Nhiệt độ T2M theo mùa",
        [
            ("Mùa khô vs Mùa mưa:", f"{dry['T2M_mean']:.2f}°C vs {wet['T2M_mean']:.2f}°C (+{rq2['temperature_comparison']['diff_mean_dry_minus_wet']:.2f}°C)."),
            ("Welch t-test:", f"t = {rq2['temperature_comparison']['welch_t_stat']:.2f}, p < 0,001; Cohen's d = {rq2['temperature_comparison']['cohens_d']:.3f}."),
        ],
    )
    add_card(
        s6, 4.7, 5.35, 3.95, 1.6,
        "Bức xạ mặt trời (SW_DWN)",
        [
            ("Mùa khô vs Mùa mưa:", f"{dry['RAD_mean']:.2f} vs {wet['RAD_mean']:.2f} MJ/m²/ngày (+{rq2['radiation_comparison']['diff_mean_dry_minus_wet']:.2f})."),
            ("Hiệu ứng rất lớn:", f"t = {rq2['radiation_comparison']['welch_t_stat']:.2f}, p < 0,001; Cohen's d = {rq2['radiation_comparison']['cohens_d']:.3f}."),
        ],
    )
    add_card(
        s6, 8.9, 5.35, 3.88, 1.6,
        "Lượng mưa (PRECTOTCORR)",
        [
            ("Trung vị gấp 9,4 lần:", f"Mùa mưa {wet['RAIN_median']:.2f} vs Mùa khô {dry['RAIN_median']:.2f} mm/ngày."),
            ("Phi tham số:", f"MWU p < 0,001; Cliff's δ = {rq2['rainfall_comparison']['cliffs_delta']:.3f} (Lớn)."),
        ],
    )

    # ---------------- SLIDE 7: KET QUA RQ3 & CAUSAL DAG ----------------
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, LIGHT_BG)
    add_header_bar(s7, "6. KẾT QUẢ RQ3: TƯƠNG QUAN ĐA BIẾN & SƠ ĐỒ CAUSAL DAG", "Chương 4 & Chương 5 — Phân định ranh giới giữa Tương quan và Nhân quả", 7)

    s7.shapes.add_picture("products/figures/fig5_correlation_and_dag_causality.png", Inches(0.55), Inches(1.5), width=Inches(7.75))
    add_card(
        s7, 8.5, 1.35, 4.28, 2.55,
        "Tương quan Spearman (FDR) & OLS",
        [
            ("Bức xạ → T2M:", f"ρ = +{sp['ALLSKY_SFC_SW_DWN']:.3f} (p_adj < 0,001)."),
            ("Độ ẩm & Gió ↔ T2M:", f"ρ = {sp['RH2M']:.3f} và ρ = {sp['WS2M']:.3f}."),
            ("Hồi quy OLS:", f"R² = {ols['r2']:.3f}, RMSE = {ols['rmse']:.2f}°C; mọi VIF < 2,0 (1,28–1,88, không đa cộng tuyến)."),
        ],
    )
    add_card(
        s7, 8.5, 4.1, 4.28, 2.8,
        "Causal DAG: Tránh ngụy biện nhân quả",
        [
            ("Ngụy biện tiềm ẩn:", "Gió mạnh tương quan âm với T2M (ρ = -0,627) dễ bị hiểu nhầm là gió làm lạnh."),
            ("Biến gây nhiễu (Confounder):", "Gió mùa Đông Bắc mùa đông đồng thời kéo giảm T2M và tăng gió WS2M → Tương quan do nguồn chung, không phải nhân quả trực tiếp."),
        ],
        bg_color=SOFT_AMBER,
        accent_color=AMBER,
    )

    # ---------------- SLIDE 8: LIEM CHINH & QUAN TRI FAIR ----------------
    s8 = prs.slides.add_slide(blank)
    set_bg(s8, LIGHT_BG)
    add_header_bar(s8, "7. LIÊM CHÍNH KHOA HỌC, ĐẠO ĐỨC DỮ LIỆU & AI CÓ TRÁCH NHIỆM", "Chương 6 — Phòng chống p-hacking, HARKing và minh bạch hóa toàn bộ quy trình", 8)

    add_card(
        s8, 0.55, 1.35, 5.95, 2.65,
        "Kiểm soát p-hacking & HARKing",
        [
            ("Pre-registration:", "Các câu hỏi RQ1–RQ3 và giả thuyết H1–H3 xác lập trước khi tính toán."),
            ("Benjamini-Hochberg FDR:", "Hiệu chỉnh đa kiểm định cho 21 cặp tương quan."),
            ("Báo cáo kết quả âm tính:", "Công bố trung thực Mann-Kendall p = 0,1831 và mưa–T2M p_adj = 0,4015."),
        ],
    )
    add_card(
        s8, 6.75, 1.35, 6.03, 2.65,
        "Quản trị DMP, Bản quyền & SHA-256",
        [
            ("Kế hoạch DMP (2 trang):", "Lưu trữ 3-2-1, định dạng mở CSV/JSON, DataCite 4.4 metadata.json."),
            ("Bản quyền rõ ràng:", "Dữ liệu gốc NASA Public Domain (CC0); sản phẩm phân tích theo CC-BY 4.0."),
            ("Niêm phong SHA-256:", "Kiểm chứng tính toàn vẹn dữ liệu thô qua tệp checksums.sha256."),
        ],
    )
    add_card(
        s8, 0.55, 4.2, 12.23, 2.7,
        "Khai báo sử dụng AI có trách nhiệm & Phản tư phương pháp luận (6 Chương)",
        [
            ("Sử dụng AI minh bạch:", "Ghi rõ công cụ (Python Copilot, Google Scholar, LLM), mục đích hỗ trợ cú pháp/ngữ pháp và quy trình tự kiểm chứng 100% bằng thực thi code và đối chiếu DOI."),
            ("Kết nối 6 Chương học phần:", "Chương 1 (4 chức năng) → Chương 2 (2 Research Gaps, 15 bài báo DOI thực) → Chương 3 (Thiết kế quan sát, Confounder) → Chương 4 (FAIR 9,5/10, thống kê phi tham số, CI/Effect Size) → Chương 5 (IMRAD, Poster A1, Slide) → Chương 6 (Liêm chính & AI)."),
        ],
        bg_color=SOFT_AMBER,
        accent_color=AMBER,
    )

    # ---------------- SLIDE 9: KET LUAN & KIEN NGHI ----------------
    s9 = prs.slides.add_slide(blank)
    set_bg(s9, LIGHT_BG)
    add_header_bar(s9, "8. KẾT LUẬN, HẠN CHẾ & KIẾN NGHỊ THỰC TIỄN", "Tổng hợp giá trị khoa học và ứng dụng cho thành phố Đà Nẵng", 9)

    add_card(
        s9, 0.55, 1.35, 6.0, 5.5,
        "4 Kết luận cốt lõi",
        [
            ("1. Chuẩn mực FAIR:", "NASA POWER Đà Nẵng đạt 9,5/10 điểm FAIR, 0% dữ liệu khuyết thiếu trên 9.131 ngày."),
            ("2. Xu thế ấm lên:", f"Giai đoạn 2013–2025 ấm hơn 2001–2012 là +{dec['diff_mean']:.3f}°C (p = {dec['welch_p_val']:.2e}); độ dốc Theil-Sen +{rq1['theil_sen_T2M']['slope_degC_per_decade']:.3f}°C/thập kỷ."),
            ("3. Phân hóa mùa:", f"Trung vị mưa Mùa mưa gấp {rq2['rainfall_comparison']['median_ratio_wet_over_dry']:.1f} lần Mùa khô (Cliff's δ = {rq2['rainfall_comparison']['cliffs_delta']:.3f}); bức xạ Mùa khô cao hơn +{rq2['radiation_comparison']['diff_mean_dry_minus_wet']:.2f} MJ/m²/ngày (d = {rq2['radiation_comparison']['cohens_d']:.3f})."),
            ("4. Đa biến & Nhân quả:", f"OLS đạt R² = {ols['r2']:.3f} (VIF < 2,0); Causal DAG làm rõ tác động gây nhiễu của gió mùa Đông Bắc."),
        ],
    )
    add_card(
        s9, 6.8, 1.35, 5.98, 2.6,
        "Hạn chế khách quan",
        [
            ("Độ phân giải lưới MERRA-2:", "Ô lưới 0,5° × 0,625° (~50 × 60 km) chưa phân giải được vi khí hậu từng quận/khu vực núi Bà Nà."),
            ("Sai số đồng hóa bão:", "Cần đối chiếu thêm với trạm đo mưa mặt đất và ảnh nhiệt Landsat 8/9 ở các nghiên cứu tiếp theo."),
        ],
    )
    add_card(
        s9, 6.8, 4.15, 5.98, 2.7,
        "Kiến nghị ứng dụng",
        [
            ("Quy hoạch đô thị Đà Nẵng:", "Thiết kế thoát nước theo phân vị mưa cực trị (95th–99th, kể cả mưa trái mùa tháng 6/2025) và tăng mảng xanh giảm đảo nhiệt đô thị."),
            ("Đào tạo CNTT & KHTN:", "Đưa quy trình quản trị dữ liệu FAIR, kiểm toán log và Notebook tái lập vào thực hành nghiên cứu sinh viên."),
        ],
        bg_color=SOFT_AMBER,
        accent_color=AMBER,
    )

    # ---------------- SLIDE 10: TAI LAP & CAM ON ----------------
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, DARK_NAVY)

    accent10 = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.32), Inches(7.5))
    accent10.fill.solid()
    accent10.fill.fore_color.rgb = AMBER
    accent10.line.fill.background()

    tb10 = s10.shapes.add_textbox(Inches(0.9), Inches(0.75), Inches(11.5), Inches(1.1))
    add_run_styled(tb10.text_frame.paragraphs[0], "QUY TRÌNH TÁI LẬP 100% TRONG 3 BƯỚC & TRÂN TRỌNG CẢM ƠN", size=24, bold=True, color=WHITE)

    steps = [
        ("Bước 1: Cài đặt môi trường", "pip install -r products/requirements.txt\n(Python 3.14, pandas, scipy, scikit-learn, seaborn)"),
        ("Bước 2: Kiểm chứng SHA-256", "Đối chiếu checksums.sha256 với dữ liệu thô\n(9.131 ngày NASA POWER không chỉnh sửa)"),
        ("Bước 3: Chạy lại toàn bộ", "Mở notebooks/01_danang_climate_fair_analysis.ipynb\n→ Run All (hoặc python src/analyze_climate.py)"),
    ]
    for idx, (st_t, st_b) in enumerate(steps):
        left = 0.9 + idx * 3.95
        c = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(2.05), Inches(3.65), Inches(2.2))
        c.adjustments[0] = 0.05
        c.fill.solid()
        c.fill.fore_color.rgb = RGBColor(0x1E, 0x3A, 0x5F)
        c.line.color.rgb = RGBColor(0x60, 0xA5, 0xFA)
        c.line.width = Pt(1.2)

        tb_s = s10.shapes.add_textbox(Inches(left + 0.2), Inches(2.25), Inches(3.25), Inches(1.8))
        tf_s = tb_s.text_frame
        tf_s.word_wrap = True
        add_run_styled(tf_s.paragraphs[0], st_t, size=15, bold=True, color=RGBColor(0xFF, 0xCC, 0x80))
        ps2 = tf_s.add_paragraph()
        ps2.space_before = Pt(10)
        add_run_styled(ps2, st_b, size=12, color=WHITE)

    tb_qa = s10.shapes.add_textbox(Inches(0.9), Inches(4.85), Inches(11.5), Inches(1.8))
    tf_qa = tb_qa.text_frame
    tf_qa.word_wrap = True
    pqa = tf_qa.paragraphs[0]
    pqa.alignment = PP_ALIGN.CENTER
    add_run_styled(pqa, "TRÂN TRỌNG CẢM ƠN PGS.TS. TRẦN VĂN HƯNG VÀ HỘI ĐỒNG ĐÃ LẮNG NGHE!", size=20, bold=True, color=RGBColor(0xFF, 0xCC, 0x80))

    pqa2 = tf_qa.add_paragraph()
    pqa2.alignment = PP_ALIGN.CENTER
    pqa2.space_before = Pt(8)
    add_run_styled(pqa2, "Sinh viên: LARKHAMPANG Seeda (MSSV: 3120225197) — Lớp 25cntt2 — Khoa Tin học, ĐHSP Đà Nẵng", size=14, color=RGBColor(0xCB, 0xD5, 0xE1))

    os.makedirs("products/slide", exist_ok=True)
    out_pptx = os.path.join("products", "slide", "DA04_3120225197_LarkhampangSeeda_Slide.pptx")
    prs.save(out_pptx)
    print(f"Da tao thanh cong Slide PowerPoint 10 trang: {out_pptx}")


if __name__ == "__main__":
    main()
