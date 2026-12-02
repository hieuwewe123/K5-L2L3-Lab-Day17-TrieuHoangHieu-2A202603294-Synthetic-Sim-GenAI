# Checklist

**Mở 08:00 ngày 01/12/2026 · Đóng 12:00 ngày 02/12/2026.**

## Chuẩn bị
- [x] Clone repo fork và cài `requirements.txt` trong `.venv` Python 3.12 (cần xác nhận public khi nộp)
- [x] Đọc `SCENARIO.md`

## Phần 1 · CARLA (50 điểm)
- [x] Đủ 30 ảnh, mỗi ảnh có **Hiện trạng**, **Nhận xét nhãn** và **Cần cải thiện kịch bản**
- [x] Nhận xét riêng theo từng ảnh, có đối chiếu với kịch bản S-01
- [x] Tổng kết cả lô: 3 vấn đề lặp lại, tình huống còn thiếu, đề xuất lần chạy sau

## Phần 2 · Ảnh AI (50 điểm)
- [x] 20–30 ảnh trong `ai_images/`, đủ 5 nhóm, mỗi nhóm ít nhất 4 ảnh
- [x] Gán box `person`, `car`, `bus`; có `ai_images/boxes.xml`
- [x] `report/ai_images.md`: model, prompt, số ảnh sinh và giữ, lỗi thường gặp, so với CARLA

## Nộp
- [ ] `git push`, mở repo trên GitHub thấy đủ file
- [ ] Repo **public**, không có token hay thông tin cá nhân
- [ ] Dán link repo lên LMS trước hạn

## Kiểm tra tại máy

- 20 ảnh AI, mỗi nhóm 4 ảnh; 125 box (78 person / 28 car / 19 bus).
- `python -X utf8 scripts/validate_submission.py`: đạt.
- `python -X utf8 scripts/label_ai.py --resume ai_images/boxes.xml`: đọc lại đủ 20 ảnh.
- G1 đã thay đủ 4 ảnh: trẻ bước ra ở góc sau xe buýt và bị thân xe che một phần; đã gán lại box và occluded.
- Chưa commit/push hoặc nộp LMS; các mục nộp bên trên để trống.
