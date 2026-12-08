# CẨM NANG BẢO VỆ VẤN ĐÁP 5 PHÚT (ORAL DEFENSE GUIDE)
## HỌC PHẦN: PHƯƠNG PHÁP NGHIÊN CỨU KHOA HỌC TRONG KHTN (DỰ ÁN 4)

> **Lưu ý quan trọng cho sinh viên LARKHAMPANG Seeda:**
> Theo quy định tại Trang 15 và Trang 19 của đề bài: *Mỗi sinh viên có 5 phút vấn đáp giải thích sản phẩm. Nếu không giải thích được sản phẩm của mình, giảng viên có thể trừ tới 2 điểm ở điểm cuối kỳ.*
> Dưới đây là 10 câu hỏi giảng viên (**PGS.TS. Trần Văn Hưng**) thường hỏi nhất đối với Dự án 4, kèm câu trả lời mẫu bằng **Tiếng Việt** (để bạn trả lời thầy) và **Giải thích bằng Tiếng Thái** (để bạn hiểu rõ bản chất).

---

### Câu 1: Em hãy giới thiệu ngắn gọn nguồn gốc bộ dữ liệu và vì sao bộ dữ liệu này đạt chuẩn FAIR?
* **Trả lời bằng Tiếng Việt:**
  > "Thưa Thầy, em sử dụng tập dữ liệu khí hậu chuỗi thời gian 25 năm (2001–2025) tại tọa độ thành phố Đà Nẵng (16.0544°N, 108.2022°E) từ Dự án NASA POWER của Trung tâm Nghiên cứu Langley. Bộ dữ liệu đạt chuẩn FAIR xuất sắc với 9.5/10 điểm vì:
  > 1. **Findable:** Có mã định danh DOI vĩnh viễn, được mô tả siêu dữ liệu chuẩn DataCite 4.4 và Schema.org trong tệp `metadata.json`.
  > 2. **Accessible:** Truy xuất mở tự do qua giao thức HTTPS REST API v2.0, không rào cản chi phí.
  > 3. **Interoperable:** Dùng định dạng mở CSV/JSON, danh pháp WMO và hệ đo lường quốc tế SI.
  > 4. **Reusable:** Có giấy phép dữ liệu mở công quyền (Public Domain / CC0) và tài liệu hóa thuật toán MERRA-2 rõ ràng."
* 🇹🇭 **คำอธิบายภาษาไทย:**
  > ข้อนี้เป็นการทดสอบว่าเรารู้จักข้อมูลไหม ให้ตอบว่ามาจาก NASA POWER API ของเมืองดานัง 25 ปี (9,131 วัน) ได้คะแนน FAIR 9.5/10 เพราะมีรหัส DOI ชัดเจน, โหลดฟรีผ่าน HTTPS, เป็นไฟล์ CSV/JSON มาตรฐาน SI, และมีลิขสิทธิ์ Public Domain ใช้งานต่อได้ทันที

---

### Câu 2: Trong dữ liệu có 753 ngày mưa cực đoan (Outliers), tại sao em không loại bỏ mà lại giữ nguyên?
* **Trả lời bằng Tiếng Việt:**
  > "Thưa Thầy, theo nguyên tắc liêm chính khoa học (Chương 6), một nhà nghiên cứu không được tùy tiện xóa bỏ ngoại lai để 'làm đẹp' số liệu. Đối với khí hậu miền Trung, 753 ngày vượt ngưỡng 20.00 mm/ngày (bao gồm trận mưa kỷ lục ngày 12/06/2025 đạt 386.08 mm/ngày và đợt ngập lịch sử ngày 14/10/2022 đạt 369.44 mm/ngày) là hiện tượng vật lý có thật của thiên tai, chứ không phải lỗi cảm biến. Do đó, em giữ nguyên dữ liệu gốc và thực hiện **Phân tích độ nhạy (Sensitivity Analysis)**: chứng minh rằng Trung vị (Median = 1.01 mm, cắt tỉa 0.76 mm) bền vững hơn hẳn Trung bình (Mean giảm mạnh từ 6.74 xuống 2.70 mm)."
* 🇹🇭 **คำอธิบายภาษาไทย:**
  > อาจารย์มักถามว่าทำไมไม่ลบค่าผิดปกติ (ฝนตกหนักสุดขั้ว 386 มม.) ให้ตอบว่า "เพราะมันคือภัยธรรมชาติจริงในดานัง ไม่ใช่เซนเซอร์พัง ถ้าลบออกจะถือว่าปลอมแปลงข้อมูล (Data fabrication) เราจึงเก็บไว้แล้วใช้วิธี Sensitivity Analysis แสดงให้เห็นว่าค่า Median ทนทานต่อ Outlier"

---

### Câu 3: Tại sao em lại chọn kiểm định phi tham số Theil-Sen và Mann-Kendall thay vì hồi quy tuyến tính OLS thông thường cho chuỗi thời gian?
* **Trả lời bằng Tiếng Việt:**
  > "Thưa Thầy, qua bước kiểm định giả định ở Chương 2, em phát hiện hai vấn đề: Thứ nhất, dữ liệu khí hậu có tính tự tương quan (Lag-1 autocorrelation) rất cao (r = 0.968). Thứ hai, dữ liệu phân phối không chuẩn và có ngoại lai. Hồi quy tuyến tính OLS rất nhạy cảm với ngoại lai và tự tương quan, dễ gây sai số loại I. Phương pháp Theil-Sen lấy trung vị của tất cả các độ dốc nên có điểm đổ vỡ (breakdown point) lên tới 29%, kết hợp kiểm định Mann-Kendall xếp hạng giúp kết luận xu thế tăng +0.150 °C/thập kỷ có độ tin cậy khoa học cao nhất."
* 🇹🇭 **คำอธิบายภาษาไทย:**
  > ตอบว่า "เพราะข้อมูลสภาพอากาศมีค่า Autocorrelation สูงและไม่แจกแจงแบบปกติ ถ้าใช้ OLS ธรรมดาจะเพี้ยนง่าย การใช้ Theil-Sen ซึ่งหาค่ามัธยฐานของความชัน (Median of slopes) จะทนทานต่อ Outlier สูงมาก"

---

### Câu 4: Kết quả kiểm định sự khác biệt giữa hai thập kỷ (2001–2012 vs 2013–2025) cho thấy điều gì?
* **Trả lời bằng Tiếng Việt:**
  > "Thưa Thầy, kết quả kiểm định Welch's t-test cho t = 4.77, p = 1.84 × 10⁻⁶ (rất nhỏ hơn 0.001) và kiểm định phi tham số Mann-Whitney U cho p = 2.27 × 10⁻⁹. Chênh lệch nhiệt độ trung bình giữa hai thập kỷ là **+0.302 °C** với khoảng tin cậy 95% là **[+0.178 °C, +0.425 °C]**. Vì khoảng tin cậy hoàn toàn dương và không chứa số 0, em kết luận chắc chắn rằng Thập kỷ gần đây tại Đà Nẵng đã ấm lên rõ rệt so với thập kỷ trước."
* 🇹🇭 **คำอธิบายภาษาไทย:**
  > ชี้ไปที่ตัวเลข chênh lệch +0.302 °C บอกอาจารย์ว่าช่วงปี 2013–2025 ร้อนกว่า 2001–2012 อย่างมีนัยสำคัญมาก ค่า p-value ต่ำกว่า 0.001 และช่วงความเชื่อมั่น 95% อยู่ระหว่าง +0.178 ถึง +0.425 °C

---

### Câu 5: Em giải thích thế nào về sự phân hóa mùa (RQ2) tại Đà Nẵng?
* **Trả lời bằng Tiếng Việt:**
  > "Thưa Thầy, Đà Nẵng có sự phân hóa mùa sâu sắc:
  > - **Về lượng mưa:** Kiểm định Mann-Whitney U cho p < 0.001, kích thước hiệu ứng Cliff's delta đạt 0.508 (mức lớn). Trung vị lượng mưa mùa mưa bão (4.61 mm/ngày) gấp 9.4 lần mùa khô (0.49 mm/ngày).
  > - **Về bức xạ:** Mùa khô (5.28 MJ/m²/ngày) cao hơn mùa mưa (3.84 MJ/m²/ngày) trung bình +1.44 MJ/m²/ngày với độ lớn hiệu ứng Cohen's d = 0.838 (hiệu ứng rất lớn).
  > - **Về nhiệt độ:** Mùa khô cao hơn mùa mưa trung bình +0.90 °C (Cohen's d = 0.300)."
* 🇹🇭 **คำอธิบายภาษาไทย:**
  > บอกว่าฤดูฝนในดานังฝนตกหนักกระจุกตัวมาก ค่า Median ฝนฤดูฝนสูงกว่าฤดูแล้งถึง 9.4 เท่า (Cliff's delta = 0.508 เป็น Large effect) ส่วนฤดูแล้งแดดแรงกว่าอย่างมาก ค่าพลังงานแสงแดดสูงกว่าชัดเจน (Cohen's d = 0.838)

---

### Câu 6: Trong ma trận tương quan, gió thổi mạnh tương quan nghịch với nhiệt độ (rho = -0.627). Có phải gió là nguyên nhân làm giảm nhiệt độ không?
* **Trả lời bằng Tiếng Việt:**
  > "Thưa Thầy, KHÔNG PHẢI ạ! Đây chính là điểm em làm rõ ở sơ đồ nhân quả Causal DAG (Hình 5b) để phân định giữa **Tương quan (Correlation)** và **Nhân quả (Causation)**. Tốc độ gió và nhiệt độ thấp đều là hệ quả đồng thời của một Biến gây nhiễu vĩ mô (Confounder), đó là **Hệ thống gió mùa Đông Bắc**. Khi không khí lạnh tràn về miền Trung, nó vừa mang nhiệt độ thấp, vừa có gradien áp suất cao gây gió mạnh. Tương quan âm giữa chúng là tương quan giả mạo do biến gây nhiễu chi phối, chứ không phải gió gây ra lạnh."
* 🇹🇭 **คำอธิบายภาษาไทย:**
  > นี่คือคำถามเด็ด! ถ้าอาจารย์ถามว่า "ลมแรงทำให้หนาวใช่ไหม?" ให้ตอบทันทีว่า "ไม่ใช่ครับ! มันเป็นแค่ Correlation แต่ไม่ใช่ Causation เพราะมีตัวแปรกวน (Confounder) คือ 'มรสุมตะวันออกเฉียงเหนือ' ที่พัดเอาทั้งความหนาวและลมแรงเข้ามาพร้อมกันในฤดูหนาว" อาจารย์จะประทับใจคำตอบนี้มาก

---

### Câu 7: Em đã làm gì để phòng chống hiện tượng p-hacking và bảo đảm liêm chính dữ liệu?
* **Trả lời bằng Tiếng Việt:**
  > "Thưa Thầy, em thực hiện 3 biện pháp liêm chính nghiêm ngặt:
  > 1. **Kiểm soát đa kiểm định:** Khi tính ma trận tương quan giữa 7 biến số (21 cặp so sánh), em áp dụng thuật toán điều chỉnh False Discovery Rate (FDR) theo Benjamini-Hochberg và hiệu chỉnh Bonferroni để loại trừ dương tính giả.
  > 2. **Tránh HARKing:** Ba câu hỏi nghiên cứu và giả thuyết được cố định từ trước khi chạy dữ liệu, không sửa đổi giả thuyết theo kết quả tính toán.
  > 3. **Mã băm SHA-256:** Toàn bộ tệp thô được niêm phong mã băm tại `checksums.sha256` để bất kỳ ai cũng có thể đối chiếu tính nguyên bản."
* 🇹🇭 **คำอธิบายภาษาไทย:**
  > ตอบว่า "เราป้องกัน p-hacking โดยใช้การปรับค่า p-value แบบ Benjamini-Hochberg FDR เพื่อป้องกันข้อผิดพลาดจากการทดสอบหลายตัวแปร (Multiple testing), ตั้งสมมติฐานไว้ล่วงหน้าก่อนรันโค้ด, และใช้ SHA-256 ยืนยันความโปร่งใสของข้อมูล"

---

### Câu 8: Kế hoạch Quản lý Dữ liệu (DMP) của em gồm những nội dung chính nào?
* **Trả lời bằng Tiếng Việt:**
  > "Thưa Thầy, tệp DMP (2 trang) của em được xây dựng theo chuẩn quốc tế gồm 5 phần chính:
  > 1. Thu thập dữ liệu và nguồn gốc MERRA-2/CERES từ NASA.
  > 2. Tiêu chuẩn siêu dữ liệu Schema.org và Từ điển dữ liệu (`data_dictionary.csv`).
  > 3. Đạo đức nghiên cứu, dữ liệu phi cá nhân và giấy phép mở Public Domain.
  > 4. Chiến lược lưu trữ 3-2-1 phòng ngừa mất mát dữ liệu.
  > 5. Khả năng tương tác và quy trình tái lập độc lập 100% bằng Jupyter Notebook."
* 🇹🇭 **คำอธิบายภาษาไทย:**
  > อธิบายว่าเอกสาร DMP 2 หน้าสรุปการจัดการข้อมูล 5 ด้าน: แหล่งที่มา, มาตรฐาน Metadata, จริยธรรมและลิขสิทธิ์, แผนสำรองข้อมูล 3-2-1, และขั้นตอนการรันซ้ำด้วย Python

---

### Câu 9: Người khác muốn kiểm tra lại bài của em thì làm như thế nào?
* **Trả lời bằng Tiếng Việt:**
  > "Thưa Thầy, người khác có thể tái lập toàn bộ bài của em chỉ qua 3 bước đơn giản:
  > 1. Cài đặt thư viện: `pip install -r products/requirements.txt`.
  > 2. Kiểm tra mã băm SHA-256 của tệp `data/raw/nasa_power_danang_2001_2025_raw.csv` để xác nhận dữ liệu gốc không bị chỉnh sửa.
  > 3. Mở tệp `notebooks/01_danang_climate_fair_analysis.ipynb` hoặc chạy lệnh `python src/analyze_climate.py`. Trong vài giây, toàn bộ 5 biểu đồ 300 DPI và các bảng số liệu thống kê sẽ được tái tạo tự động chính xác 100%."
* 🇹🇭 **คำอธิบายภาษาไทย:**
  > บอกว่าเปิดไฟล์ Jupyter Notebook แล้วกด Run All ได้เลย หรือพิมพ์คำสั่ง `python src/analyze_climate.py` กราฟและสถิติทั้งหมดจะรันขึ้นมาใหม่ตรงกัน 100%

---

### Câu 10: Nghiên cứu này có ý nghĩa thực tiễn gì cho thành phố Đà Nẵng?
* **Trả lời bằng Tiếng Việt:**
  > "Thưa Thầy, nghiên cứu mang lại 2 giá trị thực tiễn quan trọng:
  > 1. **Về quy hoạch đô thị và thoát nước:** Lượng mưa cực đoan phân hóa mạnh (với 753 ngày vượt ngưỡng 20.00 mm/ngày, đỉnh 386.08 mm ngày 12/06/2025 và 369.44 mm ngày 14/10/2022) đòi hỏi hệ thống thoát nước Đà Nẵng phải thiết kế theo phân vị cao (95th–99th percentile) thay vì giá trị trung bình để chống ngập úng lịch sử.
  > 2. **Về thích ứng nhiệt độ:** Mức ấm lên +0.302 °C giữa hai thập kỷ đòi hỏi thành phố cần gia tăng không gian xanh đô thị, sử dụng vật liệu xây dựng phản xạ nhiệt để giảm hiệu ứng đảo nhiệt đô thị (UHI)."
* 🇹🇭 **คำอธิบายภาษาไทย:**
  > สรุปประโยชน์ของงาน: ให้ข้อมูลตัวเลขจริงแก่เทศบาลเมืองดานังในการวางแผนระบบระบายน้ำรับมือน้ำท่วมหนักในฤดูมรสุม และการออกแบบผังเมืองเพิ่มพื้นที่สีเขียวเพื่อลดความร้อนในตัวเมือง
