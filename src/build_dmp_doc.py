"""
build_dmp_doc.py
Xay dung Kế hoạch Quản lý Dữ liệu (Data Management Plan - DMP) chuan 2 trang.
Dinh dang: Word (.docx) va PDF (.pdf).
Tac gia: LARKHAMPANG SEEDA (MSSV: 3120225197) - Lop 25cntt2
Truong Dai hoc Su pham, Dai hoc Da Nang
Giang vien: Tran Van Hung
"""

import os
import subprocess
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_dmp_docx(filepath):
    doc = Document()
    
    # Page setup: A4, 2cm margins
    sections = doc.sections
    for s in sections:
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)
        s.top_margin = Inches(0.7)
        s.bottom_margin = Inches(0.7)
        s.left_margin = Inches(0.8)
        s.right_margin = Inches(0.8)
    
    # Header / Title
    p_header = doc.add_paragraph()
    p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_uni = p_header.add_run("ĐẠI HỌC ĐÀ NẴNG - TRƯỜNG ĐẠI HỌC SƯ PHẠM\nKHOA TIN HỌC — LỚP 25CNTT2\n")
    r_uni.font.name = "Times New Roman"
    r_uni.font.size = Pt(11)
    r_uni.font.bold = True
    r_uni.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
    
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t = p_title.add_run("KẾ HOẠCH QUẢN LÝ DỮ LIỆU (DATA MANAGEMENT PLAN - DMP)\n")
    r_t.font.name = "Times New Roman"
    r_t.font.size = Pt(14)
    r_t.font.bold = True
    r_t.font.color.rgb = RGBColor(0xB2, 0x22, 0x22)
    
    r_sub = p_title.add_run("Đề tài: Phân tích lại dữ liệu khí hậu mở NASA POWER tại Đà Nẵng (2001–2025)\ntheo nguyên tắc FAIR và khả năng tái lập")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(11.5)
    r_sub.font.italic = True
    
    # Info Table
    table_info = doc.add_table(rows=4, cols=2)
    table_info.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_data = [
        ("Sinh viên thực hiện:", "LARKHAMPANG Seeda (MSSV: 3120225197)"),
        ("Giảng viên phụ trách:", "PGS.TS. Trần Văn Hưng — Môn: Phương pháp NCKH trong KHTN"),
        ("Mã dự án & Ngành:", "Dự án 4 (Phân tích dữ liệu khoa học mở FAIR) — Ngành: Công nghệ thông tin (Lớp 25cntt2)"),
        ("Tập dữ liệu & Tọa độ:", "NASA POWER Daily Meteorology (2001–2025) | Vĩ độ 16.0544°N, Kinh độ 108.2022°E")
    ]
    for row_idx, (k, v) in enumerate(info_data):
        row = table_info.rows[row_idx]
        cell_k, cell_v = row.cells[0], row.cells[1]
        cell_k.width = Inches(2.2)
        cell_v.width = Inches(4.5)
        
        pk = cell_k.paragraphs[0]
        pk.paragraph_format.space_before = Pt(2)
        pk.paragraph_format.space_after = Pt(2)
        rk = pk.add_run(k)
        rk.font.name = "Times New Roman"
        rk.font.bold = True
        rk.font.size = Pt(10)
        
        pv = cell_v.paragraphs[0]
        pv.paragraph_format.space_before = Pt(2)
        pv.paragraph_format.space_after = Pt(2)
        rv = pv.add_run(v)
        rv.font.name = "Times New Roman"
        rv.font.size = Pt(10)
        
        set_cell_background(cell_k, "F2F4F8")
        set_cell_background(cell_v, "FFFFFF")
    
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(6)
    p_sp.paragraph_format.space_after = Pt(4)
    
    # Sections of DMP according to FAIR
    sections_content = [
        ("1. Thu thập dữ liệu và Nguồn gốc (Data Collection & Provenance)", [
            "• Nguồn dữ liệu gốc: NASA Prediction of Worldwide Energy Resources (POWER) Project, do NASA Langley Research Center vận hành.",
            "• Định danh và giao thức: Dữ liệu được trích xuất tự động qua REST API v2.0 (giao thức bảo mật HTTPS) từ mô hình tái phân tích khí tượng MERRA-2 và hệ thống bức xạ vệ tinh CERES.",
            "• Tọa độ và thời gian: Điểm quan trắc tại trung tâm Đà Nẵng (16.0544°N, 108.2022°E), gồm 7 biến số quan trắc hàng ngày liên tục trong 25 năm (01/01/2001 đến 31/12/2025 = 9.131 ngày).",
            "• Kích thước tập dữ liệu: Tệp thô JSON (~3.1 MB) và tệp bảng thô CSV (~650 KB), không nén."
        ]),
        ("2. Tài liệu hóa và Tiêu chuẩn Siêu dữ liệu (Metadata & Documentation — Chữ F trong FAIR)", [
            "• Tiêu chuẩn siêu dữ liệu: Tập dữ liệu được mô tả đầy đủ theo tiêu chuẩn Schema.org/Dataset và DataCite Metadata Schema 4.4, lưu tại tệp 'products/dmp/metadata.json'.",
            "• Từ điển dữ liệu (Data Dictionary): Tệp 'products/dmp/data_dictionary.csv' định nghĩa chính xác 7 biến quan trắc (T2M, T2M_MAX, T2M_MIN, PRECTOTCORR, RH2M, ALLSKY_SFC_SW_DWN, WS2M), đơn vị đo lường SI chuẩn, khoảng giá trị vật lý hợp lệ và quy ước mã thiếu (-999.0).",
            "• Tính toàn vẹn dữ liệu: Tệp 'data/raw/checksums.sha256' lưu trữ mã băm SHA-256 của toàn bộ dữ liệu gốc để người phản biện độc lập có thể xác minh tính nguyên bản."
        ]),
        ("3. Đạo đức nghiên cứu, Bản quyền và Sở hữu trí tuệ (Ethics & Legal — Chữ R trong FAIR)", [
            "• Đạo đức dữ liệu: Dữ liệu khí quyển vệ tinh không chứa thông tin định danh cá nhân (PII), không vi phạm quyền riêng tư, không cần sự chấp thuận của hội đồng đạo đức y sinh.",
            "• Giấy phép bản quyền: Tuân thủ chính sách Dữ liệu Khoa học Mở của NASA (NASA Open Data Policy), dữ liệu thuộc phạm vi công cộng (Public Domain / CC0 1.0 Universal). Nghiên cứu trích dẫn đầy đủ tác quyền (Stackhouse et al., 2018; Sparks, 2018).",
            "• Chống thao túng dữ liệu (p-hacking): Không chọn lọc dữ liệu theo ý muốn; 753 ngày mưa cực đoan (> 20.00 mm/ngày) được giữ nguyên và làm rõ bằng phân tích độ nhạy (Sensitivity Analysis)."
        ]),
        ("4. Lưu trữ, Bảo mật và Sao lưu dự phòng (Storage & Backup — Chữ A trong FAIR)", [
            "• Chiến lược lưu trữ 3-2-1: (1) Bản lưu trữ chính trên máy tính cục bộ tại không gian làm việc; (2) Bản sao lưu tự động trên Google Drive có kiểm soát phiên bản; (3) Kho lưu trữ mã nguồn mở đồng bộ trên GitHub/OSF.",
            "• Định dạng lưu trữ mở: Sử dụng định dạng phi độc quyền, mã hóa UTF-8 chuẩn hóa (.csv, .json) có khả năng đọc bởi mọi nền tảng phần mềm mã nguồn mở (Python, R, Julia) ít nhất 20 năm mà không phụ thuộc phần mềm thương mại."
        ]),
        ("5. Khả năng tương tác và Tái lập nghiên cứu (Interoperability & Reproducibility — Chữ I & R)", [
            "• Môi trường tính toán: Sử dụng Python 3.14 với các thư viện chuẩn (pandas, numpy, scipy, statsmodels, scikit-learn, matplotlib, seaborn). Toàn bộ phụ thuộc được đóng gói tại 'products/requirements.txt'.",
            "• Đường ống tái lập 100%: Toàn bộ quá trình từ tải dữ liệu thô, làm sạch, kiểm tra giả định, kiểm định giả thuyết (Theil-Sen, Mann-Whitney U, OLS) và xuất biểu đồ được tự động hóa hoàn toàn trong 'notebooks/01_danang_climate_fair_analysis.ipynb'. Bất kỳ nhà khoa học nào cũng có thể chạy lại từ đầu đến cuối chỉ với 1 lệnh duy nhất."
        ])
    ]
    
    for title, items in sections_content:
        p_sec = doc.add_paragraph()
        p_sec.paragraph_format.space_before = Pt(7)
        p_sec.paragraph_format.space_after = Pt(2)
        r_sec = p_sec.add_run(title)
        r_sec.font.name = "Times New Roman"
        r_sec.font.size = Pt(11)
        r_sec.font.bold = True
        r_sec.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
        
        for item in items:
            p_item = doc.add_paragraph()
            p_item.paragraph_format.space_before = Pt(1)
            p_item.paragraph_format.space_after = Pt(1)
            p_item.paragraph_format.line_spacing = 1.15
            p_item.paragraph_format.left_indent = Inches(0.2)
            r_item = p_item.add_run(item)
            r_item.font.name = "Times New Roman"
            r_item.font.size = Pt(9.5)

    doc.save(filepath)
    print(f"Da tao thanh cong tap tin Word DMP: {filepath}")

def create_dmp_html(filepath):
    html_content = """<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<title>Kế hoạch Quản lý Dữ liệu (DMP) - LARKHAMPANG SEEDA</title>
<style>
  @page {
    size: A4 portrait;
    margin: 18mm 18mm 18mm 18mm;
  }
  body {
    font-family: 'Times New Roman', Times, serif;
    font-size: 10.5pt;
    line-height: 1.3;
    color: #111;
    margin: 0;
    padding: 0;
  }
  .header {
    text-align: center;
    border-bottom: 2px solid #1B365D;
    padding-bottom: 6px;
    margin-bottom: 10px;
  }
  .header h3 {
    margin: 0;
    font-size: 11pt;
    font-weight: bold;
    color: #1B365D;
    text-transform: uppercase;
  }
  .header h2 {
    margin: 4px 0 2px 0;
    font-size: 13.5pt;
    font-weight: bold;
    color: #B22222;
  }
  .header p {
    margin: 0;
    font-size: 10pt;
    font-style: italic;
    color: #333;
  }
  table.meta-table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 10px;
    font-size: 9.5pt;
  }
  table.meta-table td {
    padding: 3px 6px;
    border: 1px solid #ddd;
  }
  table.meta-table td.label {
    background-color: #F2F4F8;
    font-weight: bold;
    width: 28%;
    color: #1B365D;
  }
  .section-title {
    font-size: 10.5pt;
    font-weight: bold;
    color: #1B365D;
    margin: 8px 0 3px 0;
    border-bottom: 1px solid #c8d2df;
    padding-bottom: 2px;
  }
  ul {
    margin: 2px 0 6px 15px;
    padding: 0;
  }
  li {
    margin-bottom: 2px;
    font-size: 9.5pt;
    text-align: justify;
  }
  li b {
    color: #222;
  }
  .page-break {
    page-break-after: always;
  }
</style>
</head>
<body>

<div class="header">
  <h3>ĐẠI HỌC ĐÀ NẴNG — TRƯỜNG ĐẠI HỌC SƯ PHẠM</h3>
  <h3>KHOA TIN HỌC — LỚP 25CNTT2</h3>
  <h2>KẾ HOẠCH QUẢN LÝ DỮ LIỆU (DATA MANAGEMENT PLAN — DMP)</h2>
  <p>Đề tài: Phân tích lại dữ liệu khí hậu mở NASA POWER tại Đà Nẵng (2001–2025) theo nguyên tắc FAIR và khả năng tái lập</p>
</div>

<table class="meta-table">
  <tr>
    <td class="label">Sinh viên thực hiện:</td>
    <td><b>LARKHAMPANG Seeda</b> — Mã số sinh viên (MSSV): <b>3120225197</b></td>
  </tr>
  <tr>
    <td class="label">Giảng viên phụ trách:</td>
    <td><b>PGS.TS. Trần Văn Hưng</b> — Học phần: Phương pháp NCKH trong KHTN</td>
  </tr>
  <tr>
    <td class="label">Mã dự án & Chuyên ngành:</td>
    <td><b>Dự án 4</b> (Phân tích dữ liệu khoa học mở theo FAIR) — Ngành: Công nghệ thông tin (Lớp 25cntt2)</td>
  </tr>
  <tr>
    <td class="label">Bộ dữ liệu & Tọa độ trạm:</td>
    <td>NASA POWER Daily Meteorology (2001–2025) | Vĩ độ 16.0544°N, Kinh độ 108.2022°E (Đà Nẵng)</td>
  </tr>
</table>

<div class="section-title">1. Thu thập dữ liệu và Nguồn gốc (Data Collection & Provenance)</div>
<ul>
  <li><b>Nguồn cấp dữ liệu gốc:</b> Dự án NASA Prediction of Worldwide Energy Resources (POWER), do NASA Langley Research Center điều hành, phục vụ năng lượng tái tạo và nghiên cứu khí hậu toàn cầu.</li>
  <li><b>Giao thức và định danh:</b> Dữ liệu được truy xuất trực tiếp qua REST API v2.0 bằng giao thức HTTPS bảo mật. Nguồn gốc thuật toán xuất phát từ hệ thống đồng hóa khí quyển MERRA-2 của NASA GMAO kết hợp quan trắc bức xạ vệ tinh CERES.</li>
  <li><b>Không gian và thời gian:</b> Tọa độ lưới nội suy tại tâm TP. Đà Nẵng (16.0544°N, 108.2022°E). Thời gian kéo dài liên tục suốt 25 năm từ ngày 01/01/2001 đến 31/12/2025 (tổng cộng 9.131 ngày).</li>
  <li><b>Quy mô tệp:</b> Tệp gốc JSON thô (3.1 MB) và tệp CSV thô (650 KB), bảo toàn nguyên vẹn mọi trường đo.</li>
</ul>

<div class="section-title">2. Tài liệu hóa và Tiêu chuẩn Siêu dữ liệu (Metadata & Documentation — Chữ F trong FAIR)</div>
<ul>
  <li><b>Tiêu chuẩn siêu dữ liệu:</b> Toàn bộ thông tin định danh, cấu trúc và bản quyền được khai báo chuẩn hóa theo đặc tả Schema.org/Dataset và DataCite 4.4 tại tệp <code>products/dmp/metadata.json</code>.</li>
  <li><b>Từ điển dữ liệu (Data Dictionary):</b> Tệp <code>products/dmp/data_dictionary.csv</code> mô tả chi tiết 7 biến đo (T2M, T2M_MAX, T2M_MIN, PRECTOTCORR, RH2M, ALLSKY_SFC_SW_DWN, WS2M), định dạng chuẩn SI, giới hạn vật lý hợp lệ và quy ước mã khuyết (-999.0).</li>
  <li><b>Tính toàn vẹn kiểm chứng được:</b> Mã băm SHA-256 được lưu tại <code>data/raw/checksums.sha256</code> đảm bảo dữ liệu gốc không bị chỉnh sửa hay giả mạo.</li>
</ul>

<div class="section-title">3. Đạo đức nghiên cứu, Bản quyền và Sở hữu trí tuệ (Ethics & Legal — Chữ R trong FAIR)</div>
<ul>
  <li><b>Đạo đức nghiên cứu:</b> Dữ liệu khí quyển vệ tinh hoàn toàn phi cá nhân (no PII), không vi phạm quyền riêng tư và không đòi hỏi phê duyệt từ hội đồng đạo đức y sinh.</li>
  <li><b>Giấy phép mở:</b> Thuộc diện dữ liệu mở công quyền (Public Domain / CC0 1.0 Universal) theo chính sách NASA Open Science. Nghiên cứu thực hiện trích dẫn đầy đủ tác quyền (Stackhouse et al., 2018; Sparks, 2018).</li>
  <li><b>Chống thiên vị & p-hacking:</b> Mọi giả thuyết (RQ1–RQ3) được xác lập tiên quyết (Pre-registration). 753 ngày mưa cực đoan (&gt; 20.00 mm/ngày) không bị loại bỏ tùy tiện mà được đánh giá qua phân tích độ nhạy (Sensitivity Analysis).</li>
</ul>

<div class="section-title">4. Lưu trữ, Bảo mật và Sao lưu dự phòng (Storage & Backup — Chữ A trong FAIR)</div>
<ul>
  <li><b>Chiến lược sao lưu 3-2-1:</b> Dữ liệu được lưu trữ tối thiểu 3 bản sao: (1) Máy trạm phân tích cục bộ; (2) Bản sao lưu tự động trên đám mây đồng bộ; (3) Kho lưu trữ phiên bản mã nguồn GitHub/OSF.</li>
  <li><b>Định dạng lưu trữ mở:</b> Sử dụng định dạng phi độc quyền, mã hóa UTF-8 (.csv, .json) có khả năng đọc tự động bằng mọi ngôn ngữ lập trình khoa học (Python, R, Julia) bền vững trên 20 năm.</li>
</ul>

<div class="section-title">5. Khả năng tương tác và Tái lập nghiên cứu (Interoperability & Reproducibility — Chữ I & R)</div>
<ul>
  <li><b>Môi trường thực thi:</b> Ngôn ngữ Python 3.14 cùng các gói thư viện khoa học cốt lõi (pandas, scipy, statsmodels, scikit-learn, seaborn). Danh mục thư viện được khóa phiên bản tại <code>products/requirements.txt</code>.</li>
  <li><b>Khả năng tái lập 100%:</b> Toàn bộ quy trình tính toán từ dữ liệu gốc đến biểu đồ cuối cùng được đóng gói trong <code>notebooks/01_danang_climate_fair_analysis.ipynb</code>. Bất kỳ nhà nghiên cứu nào cũng có thể tái lập toàn bộ kết quả một cách độc lập chỉ trong vài giây.</li>
</ul>

</body>
</html>"""
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"Da tao thanh cong tap tin HTML DMP: {filepath}")

def main():
    docx_path = os.path.join("products", "dmp", "DMP_DaNang_NASA_POWER.docx")
    html_path = os.path.join("products", "dmp", "dmp.html")
    pdf_path = os.path.join("products", "dmp", "DMP_DaNang_NASA_POWER.pdf")
    
    create_dmp_docx(docx_path)
    create_dmp_html(html_path)
    
    # Render PDF using Headless Chrome or Edge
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
    print(f"Dang xuat PDF tu HTML bang Chrome/Edge: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)
    print(f"Da tao thanh cong tap tin PDF DMP: {pdf_path}")

if __name__ == '__main__':
    main()
