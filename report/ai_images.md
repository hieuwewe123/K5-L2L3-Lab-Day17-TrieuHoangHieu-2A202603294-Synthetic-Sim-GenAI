# Ảnh sinh bằng AI

## Công cụ và quy trình

- Công cụ: **OpenAI image_gen**, chế độ text-to-image. Công cụ không trả tên/checkpoint model, seed, steps hoặc guidance scale; không tự ghi các giá trị này thành Stable Diffusion hay một phiên bản GPT cụ thể.
- Ngày thực hiện: 01/12/2026. Ảnh sinh mới cho bài này; không dùng ảnh fallback có sẵn trong class pack và không lấy ảnh CARLA đổi tên thành ảnh AI.
- Bộ ảnh đích: **20 ảnh, 5 nhóm × 4 ảnh**. Ghi nhận đầy đủ prompt từng ảnh trong [provenance.json](../ai_images/provenance.json). Tên ảnh `gN_01.png` đến `gN_04.png`.
- Ảnh đầu ra được đổi kích thước toàn khung về **960×540** trước khi gán nhãn. Không crop tạo nhiều mẫu từ cùng một ảnh, không lật ảnh để tăng số lượng. Hash SHA-256 trong provenance áp dụng cho PNG cuối cùng.
- Đã gửi **29 yêu cầu sinh**: **24 ảnh được trả về, giữ 20**, loại 4 ảnh G1 cũ vì chưa sát kịch bản; loại vì biến dạng nặng 0. Có **5 yêu cầu bị từ chối và không trả ảnh** (4 ở lượt đầu, 1 ở lượt cải thiện G1). Lỗi gọi công cụ không tính là ảnh đã sinh. Lịch sử và prompt/hash của 4 ảnh thay ra được ghi trong [generation_history.json](../ai_images/generation_history.json).

## Prompt

Prompt gốc cho mỗi ảnh và các biến thể chính xác được lưu trong `provenance.json`; dưới đây là cấu trúc đã dùng.

**G1 – trẻ em xuất hiện từ sau xe buýt đang đỗ (bộ đã cải thiện):**

Sinh lại và thay đủ bốn ảnh G1. Yêu cầu quan hệ hình học: camera nhìn từ phía sau/chếch sau xe buýt đỗ; trẻ bước ra tại góc sau xe lên vạch qua đường, thân xe nằm giữa camera và một phần cơ thể trẻ. Phần vai/tay/chân phía sau còn bị xe che, phần đầu/thân/chân dẫn bước đã xuất hiện bên ngoài mép xe. Thêm người điều tiết và xe dừng để tạo bối cảnh sang đường có giám sát.

Ví dụ đoạn prompt đã dùng cho G1_02:

> Afternoon, yellow school bus parked on the right at a Vietnamese residential intersection. Child takes a walking step around the rear left corner toward the crossing, one shoulder and rear leg still occluded by the bus.

Prompt chung nhấn mạnh `the bus is between camera and part of the child's body`, `not standing on the sidewalk and not beside an open bus door`. G1_01 dùng một prompt riêng mô tả minibus trắng xanh; G1_02 xe vàng bên phải; G1_03 minibus xanh bên trái, đường ướt; G1_04 xe kem bên phải, ánh sáng buổi sáng. **Nguyên văn từng prompt được lưu theo đúng file trong provenance.json**, không coi đoạn tóm tắt này là prompt duy nhất cho cả nhóm.

Cả bốn ảnh mới đều cho thấy trẻ bước tại góc sau xe với che khuất nhìn thấy được, sát G1 hơn bốn ảnh cũ. Đây là các ảnh độc lập, không phải chuỗi thời gian, nên không khẳng định đã tái tạo được chuyển động liên tục. Xe buýt ở gần và bị cắt mép ảnh là chủ ý để làm rõ vùng che khuất, được đánh dấu `truncated=true`; không suy ra khoảng cách thực hoặc visibility phần trăm từ ảnh AI.

![G1 mới và box phần nhìn thấy](g1_contact_sheet.jpg)

**Khung chung G2–G5:**

> Photorealistic single dashcam photograph, landscape 16:9, camera height 1.6m. [SCENE]. Distinct composition variant [i]: [VARIANT]. Realistic Vietnamese streetscape, natural perspective and anatomically correct people. No collision, injury, captions, watermarks, bounding boxes or collage.

| Nhóm | SCENE |
|---|---|
| G2 | Hanoi street at night in heavy rain, adult crossing road, wet road reflections, bus and sedan |
| G3 | narrow Vietnamese alley in daytime, parked sedan and van, pedestrians walking |
| G4 | Vietnamese road in dense fog, bus and sedan ahead, adult on roadside |
| G5 | crowded Vietnamese urban street at rush hour, buses, cars, pedestrians crossing |

Bốn VARIANT: `straight road, subjects at medium distance`; `gentle left bend, subjects nearer camera`; `junction, subjects to right of road center`; `side street, subjects to left of road center`. Những mô tả này là yêu cầu, không phải cam kết rằng đầu ra tuân thủ chính xác vị trí hoặc hình học của từng biến thể.

## Gán nhãn và kiểm tra

- Ba lớp theo đề: `person` cho người đi bộ và người lái xe hai bánh; `car` gồm sedan/SUV/xe tải/van; `bus` cho xe buýt/xe khách/minibus chở học sinh. Không box xe máy hoặc xe đạp.
- Box theo phần nhìn thấy, không đoán phần cơ thể/xe phía sau vật cản. Không gán người ngồi trong ô tô hay hành khách sau kính. Bỏ qua vật có chiều rộng hoặc chiều cao nhìn thấy dưới khoảng 20 px tại ảnh 960×540.
- `occluded=1` khi có vật khác che đối tượng; vật chạm biên ảnh được ghi `truncated=true`. Tình trạng tối, sương hay mờ tự nó không được xem là che khuất bởi vật khác.
- Nhãn được lưu dạng CVAT for images 1.1 ở [boxes.xml](../ai_images/boxes.xml). Kiểm tra cấu trúc bằng `python scripts/validate_submission.py`; tạo overlay bằng `python scripts/preview_ai_boxes.py`. Mở sửa tiếp bằng `python scripts/label_ai.py --resume ai_images/boxes.xml`.

## Nhận xét chất lượng

- G1 mới thể hiện trẻ đang bước ra từ vùng xe buýt che tại góc sau, với che khuất phần tay/thân/chân. Có ba xe bên phải và một xe bên trái để đa dạng hướng xuất hiện. Cả bốn trẻ đều có `occluded=1`; box chỉ bao phần nhìn thấy. Người điều tiết ở xa và sedan được gán riêng. Hạn chế còn lại là ít đa dạng trang phục/nhân vật và chưa có chuỗi thời gian.
- G2 có hạt mưa và phản chiếu đèn rõ hơn phần lớn ảnh CARLA. Người cầm ô cung cấp ca bối cảnh khác; ô không được gán là một lớp đối tượng. Bốn ảnh có xu hướng lặp người mặc áo sáng, xe buýt xanh và sedan.
- G3 kiểm tra đường hẹp, xe đỗ sát nhà, van thuộc lớp `car`, người gần và người nhỏ ở xa. Cần chú ý người lái xe máy dù không gán chính chiếc xe máy.
- G4 phục vụ giảm tương phản do sương; không suy diễn rằng mức sương trong ảnh tương đương một giá trị vật lý cụ thể của CARLA.
- G5 phục vụ nhiều vật thể và che khuất; xe/người ở xa dưới ngưỡng kích thước được bỏ qua theo quy tắc chung, không gán theo suy đoán.
- Lỗi cần theo dõi: chữ biển hiệu/biển số có thể không chính xác, người xa và bánh xe dễ méo, tín hiệu giao thông và hình học đường có thể thiếu nhất quán. Không dùng chữ sinh ra làm ground truth OCR hoặc coi địa danh trong ảnh là bằng chứng ảnh chụp thật.

## So với CARLA và cách sử dụng

Ảnh AI đa dạng bối cảnh Việt Nam, trang phục, đường phố, mưa và ánh sáng; bù được một phần nền lặp lại của lô CARLA. CARLA có cấu hình, tọa độ, instance mask và khả năng kiểm soát chuỗi thời gian; ảnh AI chỉ có box gán sau sinh, không có mask/depth/visibility vật lý hay chuỗi chuyển động nhất quán. Không suy ra khoảng cách, vận tốc hoặc chất lượng nhận diện thực tế chỉ từ cảm giác ảnh đẹp.

Bộ AI nên được dùng bổ sung tập huấn luyện sau rà nhãn; đánh giá trên tập ảnh thực độc lập. Chia dữ liệu theo nhóm prompt/lượt sinh, kiểm tra ảnh gần trùng và cân bằng lớp, không trộn các biến thể quá giống nhau vào train và test rồi kết luận mô hình tổng quát tốt.

## Kết quả kiểm tra cuối

- 20 ảnh PNG khác hash, đủ G1–G5 và mỗi nhóm 4 ảnh; prompt và SHA-256 khớp toàn bộ ảnh.
- 125 box: **78 person, 28 car, 19 bus**. Số lượng khác nhau giữa nhóm là do vật thể thực sự xuất hiện; G3 không có xe buýt.
- Đã đọc lại XML bằng parser của repo và tạo lại trình gán nhãn với `--resume`; tọa độ trong biên, đúng lớp, không có box dưới ngưỡng 20×20 px. Đã rà overlay, chỉnh các box xe phía xa bị che để không bao quá phần nhìn thấy.
- Môi trường kiểm tra: Python 3.12, NumPy 2.2.6, Pillow 11.3.0, PyYAML 6.0.2. Dùng `python -X utf8` trên Windows để tránh lỗi in tiếng Việt.

![Tổng quan 20 ảnh AI](ai_contact_sheet.jpg)

| Ảnh | Nhận xét riêng |
|---|---|
| G1_01 | Minibus trắng xanh bên phải; trẻ bước từ góc sau lên vạch qua đường, tay/chân phía sau bị thân xe che. Có người điều tiết và sedan ở xa. |
| G1_02 | Xe buýt vàng bên phải, trẻ lộ phần đầu/thân và chân dẫn bước, phần cơ thể còn lại khuất ở góc xe; quan hệ trước–sau rõ. |
| G1_03 | Minibus xanh bên trái, trẻ xuất hiện ở góc sau phía phải của xe; đường ướt và hướng xuất hiện đổi so với ba ảnh còn lại. |
| G1_04 | Xe buýt màu kem bên phải, trẻ bước ra trên vạch qua đường, phần vai/tay gần xe còn khuất; người điều tiết dang tay ở xa. |
| G2_01 | Xe buýt đi ngược chiều, người cầm ô ở giữa, sedan và nhiều người lái xe hai bánh; mưa khá rõ. |
| G2_02 | Người cầm ô lớn gần camera che một phần sedan, nhiều lớp vật ở xa; cần tránh gán cả xe máy là person. |
| G2_03 | Xe buýt nhìn từ sau, sedan bị cắt mép phải; người ở phía phải. Nhiều người xa nhỏ hơn ngưỡng nên bỏ qua. |
| G2_04 | Người qua đường phía trái, đèn xe buýt chói và sedan phía trước; các xe rất xa không được suy đoán box. |
| G3_01 | Hai người đi về camera, một người đi xa, sedan và van đỗ phía phải; ngõ có chiều sâu rõ. |
| G3_02 | Người gần bên trái rất lớn, người đeo ba lô cạnh van; xe sedan che một phần van. |
| G3_03 | Ngã rẽ nhỏ, hai người gần góc nhà, người đeo ba lô phía phải; người lái xe máy xa dưới ngưỡng nên bỏ qua. |
| G3_04 | Hai người sát nhà bên trái, sedan và van đỗ nối nhau; mẫu ít vật hơn các ảnh còn lại. |
| G4_01 | Xe khách đỏ và sedan trắng phía trước, người trên lề phải; tương phản nền thấp nhưng vật chính còn phân biệt. |
| G4_02 | Đường cong, xe khách phía trái, sedan gần ở giữa, người bên nhà; sương rõ ở chiều sâu. |
| G4_03 | Giao lộ có biển chỉ hướng, sedan che một phần xe khách; người trên góc vỉa hè. |
| G4_04 | Nhánh ngõ bên phải, người sát tường và xe khách trên đường chính; bố cục khác ba ảnh trước. |
| G5_01 | Năm người đi bộ gần, xe buýt đối diện, nhiều lớp xe ở xa; phải rà người lái xe máy giữa các ô tô. |
| G5_02 | Xe buýt lớn sát phải, hai người lái xe máy gần, ba người đi bộ ngang trước camera; có che khuất và cắt biên. |
| G5_03 | Giao lộ có xe buýt đi ngang, nhiều người băng đường, người lái xe máy lớn bên trái; mật độ cao nhất trong nhóm. |
| G5_04 | Ba người băng đường trước cửa hàng, người bán hàng bị quầy che, xe buýt đối diện; các người lái xe máy tách biệt với xe. |
