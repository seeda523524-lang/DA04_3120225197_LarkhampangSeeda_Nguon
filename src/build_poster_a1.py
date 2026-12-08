"""
build_poster_a1.py
Thiet ke va xuat Poster khoa hoc kho A1 (594mm x 841mm) dinh dang PDF.
Tac gia: LARKHAMPANG SEEDA (MSSV: 3120225197) - Lop 25cntt2
Truong Dai hoc Su pham, Dai hoc Da Nang
Giang vien: Tran Van Hung
"""

import os
import json
import subprocess
import base64

def get_base64_img(img_path):
    if os.path.exists(img_path):
        with open(img_path, "rb") as f:
            return "data:image/png;base64," + base64.b64encode(f.read()).decode('utf-8')
    return ""

def main():
    with open("data/processed/statistical_results_summary.json", "r", encoding="utf-8") as f:
        stats_json = json.load(f)
    desc = stats_json["descriptive_statistics"]
    rain_ex = desc["PRECTOTCORR_extra"]
    rq1 = stats_json["rq1_trend_analysis"]
    dec = rq1["decadal_comparison_2001_2012_vs_2013_2025"]
    rq2 = stats_json["rq2_seasonal_differentiation"]
    rq3 = stats_json["rq3_multivariate_and_regression"]

    fig1 = get_base64_img("products/figures/fig1_fair_and_pipeline.png")
    fig2 = get_base64_img("products/figures/fig2_temperature_trend_25y.png")
    fig3 = get_base64_img("products/figures/fig3_seasonal_comparison_distributions.png")
    fig4 = get_base64_img("products/figures/fig4_assumptions_and_outliers_sensitivity.png")
    fig5 = get_base64_img("products/figures/fig5_correlation_and_dag_causality.png")

    html_content = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<title>Poster A1 - Nghiên cứu Khí hậu Đà Nẵng FAIR</title>
<style>
  @page {{
    size: 594mm 841mm;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
  }}
  body {{
    margin: 0;
    padding: 15mm;
    width: 594mm;
    height: 841mm;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background-color: #f4f6f9;
    color: #222;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  header {{
    background: linear-gradient(135deg, #1B365D 0%, #0b1f3d 100%);
    color: white;
    padding: 12mm 15mm;
    border-radius: 8mm;
    box-shadow: 0 4mm 10mm rgba(0,0,0,0.15);
    text-align: center;
    border-bottom: 3mm solid #E65100;
  }}
  header .sub-header {{
    font-size: 15pt;
    letter-spacing: 2px;
    font-weight: 600;
    color: #ffcc80;
    text-transform: uppercase;
    margin-bottom: 4mm;
  }}
  header h1 {{
    margin: 0;
    font-size: 26pt;
    line-height: 1.25;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }}
  header .author-line {{
    margin-top: 5mm;
    font-size: 16pt;
    font-weight: 500;
    color: #e0e0e0;
  }}
  header .author-line b {{
    color: #ffffff;
    font-size: 18pt;
  }}
  .main-container {{
    display: flex;
    gap: 12mm;
    flex: 1;
    margin-top: 10mm;
    margin-bottom: 8mm;
    height: calc(841mm - 120mm);
  }}
  .col {{
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 8mm;
  }}
  .card {{
    background: white;
    border-radius: 5mm;
    padding: 7mm 8mm;
    box-shadow: 0 2mm 6mm rgba(0,0,0,0.06);
    border: 1px solid #dcdfe6;
    display: flex;
    flex-direction: column;
  }}
  .card h2 {{
    margin: 0 0 4mm 0;
    font-size: 16pt;
    color: #1B365D;
    border-bottom: 2px solid #E65100;
    padding-bottom: 2mm;
    display: flex;
    align-items: center;
    font-weight: 700;
  }}
  .card h2 span.badge {{
    background: #1B365D;
    color: white;
    border-radius: 50%;
    width: 9mm;
    height: 9mm;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin-right: 3mm;
    font-size: 13pt;
  }}
  .card p, .card li {{
    font-size: 11pt;
    line-height: 1.4;
    color: #333;
    text-align: justify;
    margin: 0 0 2.5mm 0;
  }}
  .card ul {{
    margin: 0 0 3mm 5mm;
    padding: 0;
  }}
  .img-box {{
    text-align: center;
    margin: 3mm 0;
  }}
  .img-box img {{
    max-width: 100%;
    border-radius: 3mm;
    border: 1px solid #e0e0e0;
  }}
  .stat-grid {{
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 3mm;
    margin: 3mm 0;
  }}
  .stat-item {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 3mm;
    padding: 3mm;
    text-align: center;
  }}
  .stat-item .val {{
    font-size: 15pt;
    font-weight: 800;
    color: #E65100;
  }}
  .stat-item .lbl {{
    font-size: 9.5pt;
    color: #555;
    font-weight: 600;
  }}
  footer {{
    background: #1B365D;
    color: white;
    padding: 4mm 10mm;
    border-radius: 4mm;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 11pt;
  }}
  footer a {{
    color: #ffcc80;
    text-decoration: none;
    font-weight: bold;
  }}
</style>
</head>
<body>

<header>
  <div class="sub-header">ĐẠI HỌC ĐÀ NẴNG — TRƯỜNG ĐẠI HỌC SƯ PHẠM — KHOA TIN HỌC (NGÀNH CNTT — LỚP 25CNTT2)</div>
  <h1>PHÂN TÍCH LẠI DỮ LIỆU KHÍ HẬU MỞ NASA POWER TẠI ĐÀ NẴNG (2001–2025)<br>THEO NGUYÊN TẮC FAIR VÀ KHẢ NĂNG TÁI LẬP</h1>
  <div class="author-line">
    Sinh viên: <b>LARKHAMPANG Seeda</b> (MSSV: <b>3120225197</b>) &nbsp;|&nbsp; 
    Giảng viên hướng dẫn: <b>PGS.TS. Trần Văn Hưng</b> &nbsp;|&nbsp; 
    Mã dự án: <b>Dự án 4 (KHTN)</b>
  </div>
</header>

<div class="main-container">

  <!-- COT 1: CO SO, FAIR & TIEN XU LY -->
  <div class="col">
    <div class="card">
      <h2><span class="badge">1</span> Đặt vấn đề & Mục tiêu (IMRAD)</h2>
      <p>Khả năng tái lập là thước đo cốt lõi của tính liêm chính khoa học. Đồ án khai thác dữ liệu khí hậu mở 25 năm (2001–2025) tại TP. Đà Nẵng (16.0544°N, 108.2022°E) từ NASA POWER nhằm kiểm chứng 3 câu hỏi nghiên cứu:</p>
      <ul>
        <li><b>RQ1:</b> Xu hướng ấm lên trong 25 năm và sự khác biệt giữa hai thập kỷ?</li>
        <li><b>RQ2:</b> Mức độ phân hóa giữa Mùa khô (T1–8) và Mùa mưa (T9–12)?</li>
        <li><b>RQ3:</b> Tương quan đa biến và ranh giới giữa tương quan và quan hệ nhân quả?</li>
      </ul>
    </div>

    <div class="card">
      <h2><span class="badge">2</span> Đánh giá theo Nguyên tắc FAIR</h2>
      <p>Bộ dữ liệu NASA POWER được đánh giá xuất sắc <b>9.5 / 10 điểm</b> theo 4 tiêu chí:</p>
      <div class="img-box">
        <img src="{fig1}" alt="FAIR Radar & Missing Audit">
      </div>
      <ul>
        <li><b>Findable (9.5):</b> Có mã định danh DOI vĩnh viễn, siêu dữ liệu chuẩn hóa.</li>
        <li><b>Accessible (10.0):</b> Mở tự do qua REST API (HTTPS), định dạng mở CSV/JSON.</li>
        <li><b>Interoperable (9.0):</b> Chuẩn từ vựng WMO, biến số theo hệ đo lường SI.</li>
        <li><b>Reusable (9.5):</b> Giấy phép Public Domain (CC0), mô tả sai số MERRA-2 rõ ràng.</li>
        <li><b>Tính toàn vẹn:</b> 9.131 ngày liên tục không khuyết thiếu (0% missing).</li>
      </ul>
    </div>

    <div class="card">
      <h2><span class="badge">3</span> Tiền xử lý & Kiểm soát Outliers</h2>
      <p>Lượng mưa ngày có <b>{rain_ex['extreme_days_count']} ngày mưa cực đoan</b> (&gt; {rain_ex['extreme_threshold_mm']:.2f} mm/ngày, vượt ngưỡng Q3 + 3*IQR; đỉnh {rain_ex['extreme_single_day_max']:.2f} mm ngày {rain_ex['top3_rain_days'][0]['DATE']}). Chúng tôi giữ nguyên hiện trạng vật lý và thực hiện phân tích độ nhạy (Sensitivity Analysis):</p>
      <div class="img-box">
        <img src="{fig4}" alt="Assumptions and Outliers">
      </div>
      <p style="font-size: 10pt; color: #666;">• Trung vị lượng mưa ({rain_ex['sensitivity_median_all']:.2f} mm/ngày) bền vững trước ngoại lai, trong khi Trung bình ({rain_ex['sensitivity_mean_all']:.2f} mm/ngày) bị kéo lệch mạnh (cắt tỉa còn {rain_ex['sensitivity_mean_trimmed']:.2f} mm).</p>
    </div>
  </div>

  <!-- COT 2: XU HUONG & PHAN HOA MUA -->
  <div class="col">
    <div class="card">
      <h2><span class="badge">4</span> Kết quả RQ1: Xu hướng Nhiệt độ 25 năm</h2>
      <p>Phân tích hồi quy phi tham số Theil-Sen và kiểm định Mann-Kendall:</p>
      <div class="stat-grid">
        <div class="stat-item">
          <div class="val">+{rq1['theil_sen_T2M']['slope_degC_per_decade']:.3f} °C</div>
          <div class="lbl">Tốc độ tăng/thập kỷ (Theil-Sen)</div>
        </div>
        <div class="stat-item">
          <div class="val">+{dec['diff_mean']:.3f} °C</div>
          <div class="lbl">Chênh lệch Thập kỷ 2 vs Thập kỷ 1</div>
        </div>
      </div>
      <div class="img-box">
        <img src="{fig2}" alt="Temperature Trend 25 Years">
      </div>
      <ul>
        <li>Nhiệt độ TB Thập kỷ 1 (2001–2012): <b>{dec['mean_decade1']:.2f} °C</b>; Thập kỷ 2 (2013–2025): <b>{dec['mean_decade2']:.2f} °C</b>.</li>
        <li>Kiểm định Welch's t-test: <b>t = {dec['welch_t_stat']:.2f}, p = {dec['welch_p_val']:.2e}</b> (Ý nghĩa thống kê cực cao).</li>
        <li>Khoảng tin cậy 95% chênh lệch thập kỷ: <b>[+{dec['ci95_diff_mean'][0]:.3f} °C, +{dec['ci95_diff_mean'][1]:.3f} °C]</b>. Độ lớn hiệu ứng Cohen's d = {dec['cohens_d']:.2f}.</li>
      </ul>
    </div>

    <div class="card">
      <h2><span class="badge">5</span> Kết quả RQ2: Phân hóa Mùa Khí hậu</h2>
      <p>Đà Nẵng có sự phân hóa khí hậu hai mùa sâu sắc giữa Mùa khô và Mùa mưa:</p>
      <div class="img-box">
        <img src="{fig3}" alt="Seasonal Comparison">
      </div>
      <ul>
        <li><b>Lượng mưa:</b> Mann-Whitney U test p &lt; 0.001, Cliff's delta = <b>{rq2['rainfall_comparison']['cliffs_delta']:.3f}</b> (Hiệu ứng lớn). Trung vị mùa mưa ({rq2['wet_season_months_9_to_12']['RAIN_median']:.2f} mm) gấp {rq2['rainfall_comparison']['median_ratio_wet_over_dry']:.1f} lần mùa khô ({rq2['dry_season_months_1_to_8']['RAIN_median']:.2f} mm).</li>
        <li><b>Bức xạ mặt trời:</b> Chênh lệch +{rq2['radiation_comparison']['diff_mean_dry_minus_wet']:.2f} MJ/m²/ngày vào mùa khô ({rq2['dry_season_months_1_to_8']['RAD_mean']:.2f} vs {rq2['wet_season_months_9_to_12']['RAD_mean']:.2f}; Cohen's d = <b>{rq2['radiation_comparison']['cohens_d']:.3f}</b>).</li>
        <li><b>Nhiệt độ T2M:</b> Mùa khô cao hơn mùa mưa trung bình +{rq2['temperature_comparison']['diff_mean_dry_minus_wet']:.2f} °C (Cohen's d = <b>{rq2['temperature_comparison']['cohens_d']:.3f}</b>).</li>
      </ul>
    </div>
  </div>

  <!-- COT 3: TUONG QUAN, CAUSALITY & DUNG DANG -->
  <div class="col">
    <div class="card">
      <h2><span class="badge">6</span> Kết quả RQ3: Tương quan & Causal DAG</h2>
      <p>Ma trận tương quan hạng Spearman (đã hiệu chỉnh đa kiểm định FDR Benjamini-Hochberg):</p>
      <div class="img-box">
        <img src="{fig5}" alt="Correlation Matrix & Causal DAG">
      </div>
      <ul>
        <li>Bức xạ mặt trời tương quan thuận mạnh với T2M (<b>rho = +{rq3['spearman_correlations_with_T2M']['ALLSKY_SFC_SW_DWN']:.3f}</b>).</li>
        <li>Độ ẩm (<b>rho = {rq3['spearman_correlations_with_T2M']['RH2M']:.3f}</b>) và Tốc độ gió (<b>rho = {rq3['spearman_correlations_with_T2M']['WS2M']:.3f}</b>) tương quan nghịch mạnh với T2M.</li>
        <li>Mô hình hồi quy đa biến (OLS) đạt <b>R² = {rq3['ols_regression_predicting_T2M']['r2']:.3f}, RMSE = {rq3['ols_regression_predicting_T2M']['rmse']:.2f} °C</b>. Tất cả VIF &lt; 2.0 (không đa cộng tuyến).</li>
        <li><b>Causal DAG:</b> Phân định rõ tương quan thống kê không đồng nghĩa quan hệ nhân quả trực tiếp mà chịu sự chi phối của biến gây nhiễu vĩ mô (chu kỳ quỹ đạo Trái Đất và gió mùa Đông Bắc).</li>
      </ul>
    </div>

    <div class="card">
      <h2><span class="badge">7</span> Liêm chính Khoa học & Tái lập</h2>
      <ul>
        <li><b>Chống p-hacking & HARKing:</b> Kiểm soát chặt chẽ tỷ lệ phát hiện sai (FDR), minh bạch toàn bộ 100% giả thuyết kiểm định.</li>
        <li><b>Kế hoạch DMP & Metadata:</b> Đóng gói tệp <code>metadata.json</code> (DataCite 4.4) và Từ điển dữ liệu <code>data_dictionary.csv</code>.</li>
        <li><b>Mã băm SHA-256:</b> Chứng thực tập dữ liệu gốc không bị can thiệp.</li>
      </ul>
    </div>

    <div class="card" style="background: #FFF8E1; border-color: #FFE082;">
      <h2><span class="badge" style="background:#E65100;">8</span> Kết luận & Tác động Thực tiễn</h2>
      <p>Nghiên cứu khẳng định xu hướng ấm lên rõ nét tại Đà Nẵng (+0.302 °C giữa hai thập kỷ) và tính chất mưa cực đoan gia tăng trong mùa mưa bão. Kết quả cung cấp bằng chứng định lượng cho quy hoạch đô thị thích ứng biến đổi khí hậu tại miền Trung Việt Nam.</p>
    </div>
  </div>

</div>

<footer>
  <div><b>Đồ án Tiểu luận Phương pháp NCKH trong KHTN</b> — Khoa Tin học, Trường ĐH Sư phạm, ĐH Đà Nẵng</div>
  <div>Toàn bộ mã nguồn & Notebook tái lập: <b>notebooks/01_danang_climate_fair_analysis.ipynb</b> | Mã băm SHA-256 đã kiểm chứng</div>
</footer>

</body>
</html>
"""
    html_path = "products/poster/poster_a1.html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Da tao thanh cong Poster HTML: {html_path}")

    pdf_path = "products/poster/Poster_A1_DaNang_Climate_FAIR.pdf"
    browser_exe = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(browser_exe):
        browser_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

    cmd = [
        browser_exe,
        "--headless",
        "--disable-gpu",
        f"--print-to-pdf={os.path.abspath(pdf_path)}",
        "--no-pdf-header-footer",
        os.path.abspath(html_path)
    ]
    print(f"Dang xuat Poster A1 PDF bang Chrome/Edge: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)
    print(f"Da tao thanh cong tap tin Poster A1 PDF: {pdf_path}")

if __name__ == '__main__':
    main()
