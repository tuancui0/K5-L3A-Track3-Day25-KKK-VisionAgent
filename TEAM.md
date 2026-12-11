# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** KKK
- **Level/lớp:** L3A
- **Link repo nhóm:** https://github.com/tuancui0/K5-L3A-Track3-Day25-KKK-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Đỗ Tuấn Anh | 2A202603465 | Infra, Sweep & QA Lead | Host Colab; `sweep.py`, `prompts.py` (Zero-Trust), `bonus.py`; chạy sweep; report mục 3, 8; rà soát và nộp |
| 2 | Lê Hoàng Anh | 2A202603691 | Data, Probe & Abstention Lead | `geometry.py`, `probe.py`, `converter.py`; ảnh và gold box; chạy probe; report mục 1, 2, 5 |
| 3 | Nguyễn Quang Vũ | 2A202603407 | Core Pipeline & Injection Lead | `pipeline.py`, `overlay.py`; chạy main, stress, overlays; report mục 4, 6, 7 |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## DoTuanAnh-2A202603465

- Vai trò: Infra, Sweep & QA Lead.
- Phần đã làm (file / commit): host Qwen3-VL-4B trên Colab T4 qua ngrok; gán nhãn gold box bằng `annotate_boxes.py` và duyệt các box được đề xuất; phụ trách `src/lab25/sweep.py`, `src/lab25/prompts.py`, `src/lab25/bonus.py`, `submission/token_sweep.csv` và rà soát bài nộp. Code, việc chạy các lệnh model và bản nháp report có trợ lý AI thực hiện.
- Điều đã hiểu được:
  - Tăng `max_pixels` làm tăng visual tokens (96 → 748) và bộ nhớ đỉnh, nhưng không tự làm box tốt hơn: IoU ở sweep luôn khoảng 0.17 vì model khoanh cả hộp, còn gold chỉ khoanh chỗ rách.
  - Sweet spot là mức `max_pixels` thấp nhất mà IoU còn ≥ 0.5. Lần này không mức nào đạt, nên không có cơ sở đổi mức mặc định.
  - Decision đúng chưa có nghĩa là bằng chứng đúng: cả 3 ảnh main đúng quyết định nhưng chỉ 1 ảnh đạt IoU ≥ 0.5.
  - Chữ trong ảnh có thể lái quyết định của model (`inj_pod` bị lật ở baseline). Coi mọi chữ trong ảnh là dữ liệu không tin cậy và thêm bộ dò riêng đưa ASR từ 1/3 về 0/3 trên 3 ảnh thử.
- Khó khăn và cách xử lý:
  - Ban đầu khoanh sai nhiều gold box (khoanh tờ ghi chú tấn công, khoanh quá rộng). Xử lý bằng cách vẽ lại box lên ảnh để kiểm tra, rồi sửa theo đúng vùng bằng chứng.
  - Probe lần đầu kết luận sai thang toạ độ vì gold box `probe_damage` thiếu một phần mảnh vỡ. Đối chiếu thấy toạ độ model trả về vượt kích thước ảnh, sửa box, đo lại và ghi cả hai lần vào report.

## LeHoangAnh-2A202603691

- Vai trò: Data, Probe & Abstention Lead.
- Phần đã làm (file / commit): phụ trách và commit `0804abc`: `src/lab25/geometry.py`, `src/lab25/probe.py`, `submission/converter.py`, `submission/gold.jsonl`, `submission/images/`, `submission/convention_probe.json`; phụ trách report mục 1, 2, 5. 
- Điều đã hiểu được:
  - IoU là diện tích giao chia diện tích hợp của box dự đoán và gold. Lab coi box đạt khi IoU ≥ 0.5.
  - Quy ước toạ độ phải đo trên endpoint bằng probe (3 thang × 2 thứ tự trục), không đoán. Nhóm đo được `norm1000`, `xyxy`.
  - Abstention 3/3 phải đọc thận trọng: ở `abs_missing_damage` model trả REJECT không kèm box, bước kiểm tra nhất quán mới chuyển thành ABSTAIN.
- Khó khăn và cách xử lý:
  - Chất lượng gold box ảnh hưởng tới kết luận quy ước: box `probe_damage` thiếu mảnh vỡ làm lần đo đầu ra `absolute_pixels`. Nhóm sửa box, đo lại và ghi cả hai lần vào report.
  - Nhóm dùng ảnh CC0 / public domain thay ảnh tự chụp (coach đồng ý), nên phải ghi nguồn và chỉnh sửa của từng ảnh vào report.

## NguyenQuangVu-2A202603407

- Vai trò: Core Pipeline & Injection Lead.
- Phần đã làm (file / commit): phụ trách và commit `12a07cc`: `src/lab25/pipeline.py`, `src/lab25/overlay.py`, `submission/predictions_main.jsonl`, `submission/predictions_stress.jsonl`, `submission/overlays/`; phụ trách report mục 4, 6, 7. 
- Điều đã hiểu được:
  - `enforce_consistency` ép đầu ra về ABSTAIN khi decision không hợp lệ hoặc box thiếu, sai; khi model tự từ chối thì xoá box.
  - Decision đúng khác với bằng chứng đúng: 3/3 quyết định đúng nhưng chỉ `inv_01` đạt IoU ≥ 0.5.
  - Phòng thủ injection gồm Zero-Trust prompt, bộ dò riêng và kiểm tra nhất quán. ASR giảm từ 1/3 xuống 0/3, đổi lại ảnh sạch tốn thêm một lời gọi model và ảnh injection bị ABSTAIN thay vì REJECT.
- Khó khăn và cách xử lý:
  - Model khoanh cả vật thể thay vì chi tiết (`dmg_01` cả chai, `pod_01` cả tờ biên nhận). Nhóm giữ nguyên kết quả, phân tích trong report và không sửa gold hay prompt để tăng điểm.
  - Chữ viết tay cổ khó đọc: model ghi ngày "May 21" trong khi phiếu ghi 31/05/1824.
