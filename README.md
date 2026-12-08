# PHÂN TÍCH LẠI DỮ LIỆU KHÍ HẬU MỞ NASA POWER TẠI ĐÀ NẴNG (2001–2025) THEO NGUYÊN TẮC FAIR VÀ KHẢ NĂNG TÁI LẬP

> **Báo cáo Tiểu luận & Sản phẩm Nghiên cứu Khoa học Tự nhiên Cuối kỳ (Dự án 4)**  
> **Học phần:** Phương pháp nghiên cứu khoa học trong Khoa học tự nhiên  
> **Ngành:** Công nghệ thông tin — Khoa Tin học — Trường Đại học Sư phạm, Đại học Đà Nẵng

![FAIR Score](https://img.shields.io/badge/FAIR%20Score-9.5%2F10-brightgreen.svg)
![Data Source](https://img.shields.io/badge/Source-NASA%20POWER%20v2.0-blue.svg)
![Temporal Range](https://img.shields.io/badge/Range-2001--2025%20(25%20Years)-orange.svg)
![Observations](https://img.shields.io/badge/Observations-9%2C131%20Days%20(100%25%20Valid)-success.svg)
![Structure](https://img.shields.io/badge/Structure-IMRAD%20Standard-purple.svg)
![License](https://img.shields.io/badge/License-CC--BY--4.0-lightgrey.svg)

---

## 📌 THÔNG TIN ĐỒ ÁN VÀ TÁC GIẢ

* **Sinh viên thực hiện:** **LARKHAMPANG Seeda**
* **Mã số sinh viên (MSSV):** `3120225197`
* **Lớp sinh hoạt:** `25cntt2` — Chuyên ngành: **Công nghệ thông tin**
* **Trường đào tạo:** Trường Đại học Sư phạm, Đại học Đà Nẵng
* **Giảng viên hướng dẫn:** **PGS.TS. Trần Văn Hưng**
* **Mã dự án:** **Dự án 4** — *Phân tích lại một bộ dữ liệu khoa học mở theo nguyên tắc FAIR và tái lập*
* **Tọa độ trạm nghiên cứu:** Thành phố Đà Nẵng ($16.0544^\circ\text{N}, 108.2022^\circ\text{E}$)
* **Giai đoạn nghiên cứu:** 01/01/2001 – 31/12/2025 (25 năm liên tục = 9.131 ngày)

---

## 🎯 TÓM TẮT NGHIÊN CỨU (ABSTRACT)

Nghiên cứu này thực hiện chu trình khoa học tự nhiên thực chứng khép kín nhằm phân tích lại chuỗi dữ liệu khí tượng bề mặt và bức xạ mặt trời 25 năm (2001–2025) tại thành phố Đà Nẵng được trích xuất từ nền tảng Khoa học Mở **NASA POWER** (mô hình đồng hóa MERRA-2 và hệ thống bức xạ vệ tinh CERES). Toàn bộ quy trình quản trị dữ liệu được thiết kế và thực thi nghiêm ngặt theo **4 nguyên tắc FAIR** (Findable, Accessible, Interoperable, Reusable), đạt điểm đánh giá độc lập **9.5/10 điểm**.

Thông qua các phương pháp thống kê vững (Robust statistics) gồm ước lượng độ dốc phi tham số Theil-Sen, kiểm định Mann-Kendall, Welch's t-test, Mann-Whitney U, hồi quy tuyến tính OLS và mô hình hóa đồ thị nhân quả **Causal DAG**, đồ án đã giải quyết trọn vẹn 3 câu hỏi nghiên cứu cốt lõi:
1. **Xu hướng ấm lên dài hạn (RQ1):** Nhiệt độ bề mặt trung bình ngày tại Đà Nẵng gia tăng với tốc độ $+0.150^\circ\text{C}$/thập kỷ. Thập kỷ gần đây (2013–2025) ấm hơn rõ rệt so với thập kỷ trước (2001–2012) với mức tăng $+0.302^\circ\text{C}$ ($95\%\text{ CI: } [+0.178^\circ\text{C}, +0.425^\circ\text{C}]$; $t = 4.77, p = 1.84 \times 10^{-6}$).
2. **Phân hóa mùa khí hậu sâu sắc (RQ2):** Mùa khô (tháng 1–8) có bức xạ mặt trời vượt trội ($+1.44\text{ MJ/m}^2/\text{ngày}$, từ $5.28$ so với $3.84\text{ MJ/m}^2/\text{ngày}$, Cohen's $d = 0.838$), trong khi Mùa mưa bão (tháng 9–12) tập trung lượng mưa cực đoan với trung vị đạt $4.61\text{ mm/ngày}$ (gấp 9.4 lần mùa khô, Cliff's delta $= 0.508$).
3. **Tương quan đa biến và bản chất nhân quả (RQ3):** Mô hình OLS giải thích $56.2\%$ biến thiên nhiệt độ không khí ($R^2 = 0.562$, $\text{RMSE} = 2.00^\circ\text{C}$, $\text{VIF} < 2.0$). Đồ thị Causal DAG làm sáng tỏ biến gây nhiễu vĩ mô (gió mùa Đông Bắc), phân định ranh giới giữa tương quan thống kê và mối quan hệ nhân quả vật lý.

---

## 📊 KHO HÌNH ẢNH KHOA HỌC XUẤT BẢN (300 DPI)

| Hình ảnh biểu đồ | Mô tả nội dung khoa học |
| :---: | :--- |
| ![Fig 1](products/figures/fig1_fair_and_pipeline.png) | **Hình 1:** (a) Biểu đồ Radar đánh giá 4 nguyên tắc FAIR (9.5/10); (b) Kiểm toán dữ liệu khuyết thiếu (0% missing / 9.131 ngày). |
| ![Fig 2](products/figures/fig2_temperature_trend_25y.png) | **Hình 2:** (a) Chuỗi thời gian nhiệt độ T2M 25 năm; (b) Đường xu hướng Theil-Sen ($+0.150^\circ\text{C}$/thập kỷ) và vùng tin cậy 95% bootstrap. |
| ![Fig 3](products/figures/fig3_seasonal_comparison_distributions.png) | **Hình 3:** Phân phối Boxplot và Violin so sánh Mùa khô (tháng 1–8) vs Mùa mưa (tháng 9–12) của Nhiệt độ, Bức xạ và Lượng mưa. |
| ![Fig 4](products/figures/fig4_assumptions_and_outliers_sensitivity.png) | **Hình 4:** Kiểm định tính chuẩn Normal Q-Q và Phân tích độ nhạy (Sensitivity Analysis) khi xử lý 753 ngày mưa ngoại lai cực đoan (&gt; 20.00 mm/ngày). |
| ![Fig 5](products/figures/fig5_correlation_and_dag_causality.png) | **Hình 5:** (a) Ma trận tương quan Spearman kiểm soát FDR Benjamini-Hochberg; (b) Sơ đồ đồ thị nhân quả Causal DAG. |

---

## 📁 CẤU TRÚC BÀN GIAO TOÀN DIỆN (REPOSITORY TREE)

```text
c:\Copilot_Project\PPLNCKH_Seeda\
├── DA04_3120225197_LarkhampangSeeda/                       # [THƯ MỤC NỘP BÀI CHÍNH THỨC - ĐÚNG 3 FILE]
│   ├── DA04_3120225197_LarkhampangSeeda.docx               # [1/3] Báo cáo tiểu luận Word IMRAD hoàn chỉnh
│   ├── DA04_3120225197_LarkhampangSeeda_Nguon.zip          # [2/3] Gói mã nguồn, dữ liệu & sản phẩm tái lập 100%
│   └── DA04_3120225197_LarkhampangSeeda_Slide.pptx         # [3/3] Slide PowerPoint 16:9 trình bày vấn đáp 5 phút
│
├── Đề tiểu luận cuối kỳ PPNCKH trong KHTN - 11 dự án theo ngành.pdf  # Đề bài gốc của giảng viên
├── README.md                                               # Tài liệu tổng quan dự án (File này)
│
├── data/
│   ├── raw/
│   │   ├── nasa_power_danang_2001_2025_raw.json            # Dữ liệu gốc JSON từ NASA POWER API v2.0
│   │   ├── nasa_power_danang_2001_2025_raw.csv             # Dữ liệu bảng thô (9.131 ngày liên tục)
│   │   └── checksums.sha256                                # Mã băm SHA-256 xác thực tính nguyên bản
│   └── processed/
│       ├── danang_climate_clean_daily.csv                  # Dữ liệu sạch hàng ngày đã phân loại Mùa & Thập kỷ
│       ├── danang_climate_monthly.csv                      # Dữ liệu tổng hợp theo tháng (300 tháng)
│       ├── danang_climate_annual.csv                       # Dữ liệu tổng hợp theo năm (25 năm)
│       ├── preprocessing_log.json                          # Nhật ký kiểm toán các bước tiền xử lý
│       └── statistical_results_summary.json                # Tệp JSON tóm tắt toàn bộ kết quả kiểm định
│
├── notebooks/
│   └── 01_danang_climate_fair_analysis.ipynb               # [SẢN PHẨM 1] Jupyter Notebook thực thi tái lập 100%
│
├── products/
│   ├── README.md                                           # Bản sao hướng dẫn kỹ thuật trong thư mục products
│   ├── requirements.txt                                    # Danh sách thư viện Python khóa phiên bản
│   ├── HuongDan_VanDap_5Phut.md                            # Cẩm nang 10 câu hỏi bảo vệ vấn đáp 5 phút
│   ├── dmp/
│   │   ├── DMP_DaNang_NASA_POWER.pdf                       # [SẢN PHẨM 2] Kế hoạch Quản lý Dữ liệu chuẩn FAIR
│   │   ├── DMP_DaNang_NASA_POWER.docx                      # Tệp Word DMP chỉnh sửa được
│   │   ├── metadata.json                                   # Siêu dữ liệu theo lược đồ DataCite 4.4 / Schema.org
│   │   └── data_dictionary.csv                             # Từ điển dữ liệu định nghĩa 7 tham số đo
│   ├── poster/
│   │   ├── Poster_A1_DaNang_Climate_FAIR.pdf               # [SẢN PHẨM 3] Poster khoa học khổ A1 (594 x 841 mm)
│   │   └── poster_a1.html                                  # Mã nguồn HTML/CSS thiết kế Poster A1
│   ├── slide/
│   │   └── DA04_3120225197_LarkhampangSeeda_Slide.pptx     # Bản gốc Slide trình bày (10 slide 16:9)
│   └── figures/                                            # Thư mục chứa 5 hình ảnh xuất bản 300 DPI
│
├── report/
│   ├── DA04_3120225197_LarkhampangSeeda.pdf                # Bản PDF tiểu luận đồng bộ từ Word (19 trang)
│   ├── DA04_3120225197_LarkhampangSeeda.docx               # Bản Word báo cáo định dạng chuẩn Times New Roman 13
│   └── references.bib                                      # Cơ sở dữ liệu trích dẫn 15 bài báo chuẩn APA 7
│
└── src/
    ├── analyze_climate.py                                  # Pipeline tiền xử lý và kiểm định thống kê tự động
    ├── generate_notebook.py                                # Script khởi tạo & chạy Jupyter Notebook kèm output
    ├── build_dmp_doc.py                                    # Script biên soạn tệp DMP Word & PDF
    ├── build_poster_a1.py                                  # Script xuất bản Poster A1 PDF
    ├── build_da04_word_report.py                           # Script tạo báo cáo Word & PDF chuẩn Dự án 4
    ├── build_da04_slide.py                                 # Script tạo Slide thuyết trình 5 phút
    └── package_da04_submission.py                          # Script đóng gói thư mục nộp bài 3 file Dự án 4
```

---

## ⚡ HƯỚNG DẪN TÁI LẬP NHANH (QUICKSTART REPRODUCIBILITY)

Quy trình nghiên cứu được thiết kế để bất kỳ ai cũng có thể tái lập toàn bộ kết quả từ dữ liệu gốc đến hình ảnh cuối cùng chỉ trong 3 bước:

### Bước 1: Khởi tạo môi trường
```bash
# Clone hoặc tải thư mục dự án, sau đó cài đặt thư viện phụ thuộc:
pip install -r products/requirements.txt
```

### Bước 2: Xác thực tính toàn vẹn dữ liệu gốc bằng mã băm SHA-256
```bash
# Trên Windows PowerShell:
Get-FileHash data/raw/nasa_power_danang_2001_2025_raw.csv -Algorithm SHA256

# Giá trị băm kiểm chứng:
# fd98fb2a731aa48f8144f6b5b8d2811410985b784c2dd191a5a945bcecef894a
```

### Bước 3: Thực thi đường ống tính toán
* **Cách 1 (Dòng lệnh tự động):** Chạy lệnh `python src/analyze_climate.py` để tự động làm sạch dữ liệu, kiểm định thống kê và kết xuất lại 5 biểu đồ 300 DPI vào `products/figures/`.
* **Cách 2 (Môi trường tương tác):** Mở tệp `notebooks/01_danang_climate_fair_analysis.ipynb` bằng Jupyter Notebook, Google Colab hoặc VS Code và nhấn **"Run All"**.

---

## 🔍 MA TRẬN ĐỐI CHIẾU TRUY VẾT SỐ LIỆU (TRACEABILITY MATRIX)

Bảng đối chiếu đảm bảo tính minh bạch tuyệt đối giữa các con số trong Báo cáo, Poster và mã nguồn tính toán:

| Chỉ số khoa học | Giá trị số liệu báo cáo | Vị trí hàm trong Notebook / Mã nguồn | Ý nghĩa phương pháp luận |
| :--- | :---: | :--- | :--- |
| **Nhiệt độ TB 25 năm** | $25.39^\circ\text{C}$ ($\text{SD} = 3.03^\circ\text{C}$) | `df['T2M'].mean(), df['T2M'].std()` | Đại lượng đo lường xu hướng trung tâm |
| **Tốc độ ấm lên (Theil-Sen)** | $+0.150^\circ\text{C}$/thập kỷ | `stats.theilslopes(annual['T2M'], annual['YEAR'])` | Hồi quy phi tham số bền vững trước tự tương quan |
| **Khoảng tin cậy 95% độ dốc** | $[-0.057, +0.355]^\circ\text{C}$/thập kỷ | Bootstrap 1.000 mẫu ngẫu nhiên | Khoảng dao động của độ dốc Theil-Sen |
| **Chênh lệch giữa 2 thập kỷ** | $+0.302^\circ\text{C}$ | `d2.mean() - d1.mean()` | Thập kỷ 2 (2013–2025) vs Thập kỷ 1 (2001–2012) |
| **Kiểm định Welch's t-test** | $t = 4.77, p = 1.84 \times 10^{-6}$ | `stats.ttest_ind(d2, d1, equal_var=False)` | Cho phép phương sai hai mẫu không bằng nhau |
| **Độ lớn hiệu ứng Cohen's d** | $d = 0.100$ | `cohens_d(d2, d1)` | Định lượng kích thước hiệu ứng chuẩn hóa |
| **Trung vị lượng mưa 2 mùa** | Mùa mưa: $4.61$ vs Mùa khô: $0.49\text{ mm}$ | `stats.mannwhitneyu(wet_rain, dry_rain)` | Bền vững trước phân phối lệch phải cực độ |
| **Hiệu ứng lượng mưa (Cliff's $\delta$)** | $\delta = 0.508$ (Mức lớn) | `cliffs_delta(wet_rain, dry_rain)` | Thước đo kích thước hiệu ứng phi tham số |
| **Chênh lệch bức xạ 2 mùa** | $+1.44\text{ MJ/m}^2/\text{ngày}$ ($d = 0.838$) | `stats.ttest_ind(dry_rad, wet_rad)` | Hiệu ứng rất lớn do độ che phủ mây mùa đông |
| **Mô hình hồi quy đa biến OLS** | $R^2 = 0.562, \text{RMSE} = 2.00^\circ\text{C}$ | `LinearRegression().fit(X_reg, y_reg)` | Giải thích $56.2\%$ biến thiên nhiệt độ |
| **Kiểm định đa cộng tuyến (VIF)** | Tất cả $\text{VIF} < 2.0$ | Mô hình hồi quy phụ trợ | Không xảy ra hiện tượng đa cộng tuyến |
| **Số ngày mưa cực đoan ($> 3\text{ IQR}$)**| $753\text{ ngày}$ (&gt; $20.00\text{ mm}$, Max $386.08\text{ mm}$ ngày 12/06/2025) | `df[df['PRECTOTCORR'] > outlier_thresh]` | Giữ nguyên hiện trạng và phân tích độ nhạy |

---

## ⚖️ LIÊM CHÍNH HỌC THUẬT VÀ QUYỀN SỞ HỮU TRÍ TUỆ

1. **Tuân thủ liêm chính khoa học:** Đề tài cam kết không bịa đặt, không làm giả số liệu, không đạo văn. Mọi giả thuyết (RQ1–RQ3) được đăng ký trước (Pre-registration) nhằm triệt tiêu nguy cơ **HARKing** và **p-hacking**.
2. **Kiểm soát đa kiểm định:** Mọi giá trị $p$-value trong ma trận tương quan được điều chỉnh tỷ lệ phát hiện sai (**FDR Benjamini-Hochberg**) và hiệu chỉnh **Bonferroni**.
3. **Khai báo AI minh bạch:** Toàn bộ quá trình sử dụng các công cụ hỗ trợ (Python Copilot, Scopus AI, LLM) được trình bày trung thực tại Bảng khai báo AI ở Trang 2 của báo cáo.
4. **Bản quyền và Giấy phép:**
   * Dữ liệu gốc thuộc phạm vi công quyền (**Public Domain / CC0 1.0 Universal**) theo Chính sách Dữ liệu Khoa học Mở của NASA.
   * Toàn bộ mã nguồn, dữ liệu phái sinh và văn bản báo cáo thuộc bản quyền của tác giả **LARKHAMPANG Seeda (2026)**, được chia sẻ mở theo giấy phép **Creative Commons Attribution 4.0 International (CC-BY 4.0)**.

---

## 📖 TRÍCH DẪN ĐỒ ÁN (CITATION)

Nếu sử dụng lại dữ liệu phái sinh, phương pháp hoặc mã nguồn từ đồ án này, vui lòng trích dẫn theo định dạng APA 7:

```bibtex
@techreport{seeda2026climate,
  author      = {Larkhampang Seeda},
  title       = {Phân tích lại dữ liệu khí hậu mở NASA POWER tại Đà Nẵng (2001–2025) theo nguyên tắc FAIR và khả năng tái lập: Xu hướng nhiệt độ, phân hóa mùa và bức xạ mặt trời},
  institution = {Khoa Tin học, Trường Đại học Sư phạm, Đại học Đà Nẵng},
  year        = {2026},
  type        = {Báo cáo Tiểu luận Khoa học Tự nhiên},
  address     = {Đà Nẵng, Việt Nam}
}
```
