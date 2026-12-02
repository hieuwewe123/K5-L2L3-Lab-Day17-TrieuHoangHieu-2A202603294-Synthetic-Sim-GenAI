# Report review lô ảnh CARLA

Đối chiếu RGB, overlay và `labels_carla/objects.json` của đủ 30 ảnh với [S-01](../SCENARIO.md). Tọa độ box dưới đây là [x, y, rộng, cao] theo ảnh gốc 960×540. Visibility là giá trị nhãn cung cấp, không phải điểm tin cậy tự chấm. Không dùng `road/qc/v1.json` cũ.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Giao lộ rộng, nhà cao tầng bên trái; người ở giữa đường phía trước hông xe buýt. Trời tối nhưng đường khá sáng, mưa khó nhận ra. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [224, 73, 579, 242], visibility=0.986; person id=3: box [528, 208, 42, 128], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Thêm mưa 70 và đèn xe đối diện; lấy chuỗi người từ khuất sau đầu xe đến bước ra giữa đường.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Xe buýt sát tường đá bên phải và vỉa hè bên trái; tán cây phủ góc xe, người ở gần bánh trước. Có phản sáng trên đường nhưng không thấy mưa rõ. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [96, 52, 659, 271], visibility=0.938; person id=3: box [620, 207, 48, 145], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Dịch xe khỏi mép vỉa hè, kiểm tra va chạm cây; thêm frame người còn khuất một nửa.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư thoáng với nhiều cột đèn, người nhỏ hơn các ảnh cận cảnh và bước trên vạch vàng. Chỉ thấy một xe buýt, chưa có giao thông đông. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [133, 75, 569, 240], visibility=0.987; person id=3: box [394, 210, 40, 120], visibility=0.999. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Thêm 5–10 xe trong vùng camera và thay khoảng cách người 8/15/25 m.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Cây bên trái chắn một phần xe buýt; người đứng gần bánh sau, xe đỏ xuất hiện ở đường bên phải. Nền tối, có mặt đường phản sáng. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [175, 86, 533, 230], visibility=0.926; person id=3: box [264, 200, 44, 123], visibility=1.000; car id=16: box [774, 227, 129, 39], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Dịch vị trí cây/camera để tạo ba mức che khuất, cho xe đỏ tiến vào cùng giao lộ.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt rất lớn gần sát mép trái, người ở giữa ảnh; thấy khe sáng và một phần xe khác dưới gầm. Phối cảnh bánh xe tạo cảm giác xe không tiếp đất. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [20, 25, 713, 316], visibility=0.987; person id=3: box [409, 205, 46, 156], visibility=0.999; car id=4: box [444, 295, 77, 5], visibility=0.012. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Các box 4 có một cạnh dưới 20 px: lọc khỏi tập detection theo ngưỡng của bài, vẫn lưu nhãn gốc để truy vết. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Hạ xe về đúng mặt đường, bật vật lý và đợi ổn định; tăng khoảng cách camera để không sát mép.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Đường cong có đảo lát gạch và chậu cây bên trái; người trước nửa đầu xe buýt, hậu cảnh là nhà và hàng rào. Mặt đường tương đối sáng. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [180, 69, 628, 255], visibility=0.985; person id=3: box [560, 208, 44, 138], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Thay hướng băng qua theo đường cong, thêm người từ sau chậu cây và giảm sáng nền.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Có trụ cầu lớn bên phải, sedan bên trái bị cắt ở rìa ảnh; người vẫn lộ toàn thân trước xe buýt. Mặt đường có vệt đỏ phản chiếu. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [265, 88, 554, 228], visibility=0.986; person id=3: box [500, 211, 38, 119], visibility=1.000; car id=7: box [428, 283, 82, 18], visibility=0.183; car id=12: box [0, 233, 207, 71], visibility=0.935. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Các box 7 có một cạnh dưới 20 px: lọc khỏi tập detection theo ngưỡng của bài, vẫn lưu nhãn gốc để truy vết. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Giữ ca xe sát biên, thêm chuỗi người di chuyển qua trụ; đổi màu xe và hướng đèn phanh.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Trong hầm có tường gạch trắng sáng bên phải, người cạnh bánh sau xe buýt; đường bóng rõ nhưng ánh sáng hầm làm cảnh khá sáng. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [190, 68, 606, 260], visibility=0.986; car id=2: box [240, 286, 38, 9], visibility=0.031; person id=3: box [272, 208, 49, 138], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Các box 2 có một cạnh dưới 20 px: lọc khỏi tập detection theo ngưỡng của bài, vẫn lưu nhãn gốc để truy vết. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Tách nhóm trong hầm khỏi nhóm mưa ngoài trời; đặt người bước ra từ cạnh trụ thay vì luôn lộ toàn thân.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Xe buýt ở trước tòa nhà trắng và cột gạch bên phải; người đang đi trước nửa đầu xe. Bánh trước và gầm trông thiếu tiếp xúc với mặt đường. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [107, 52, 614, 275], visibility=0.988; person id=3: box [506, 209, 43, 133], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Kiểm tra z của xe và bóng tiếp xúc; thêm xe con từ nhánh đường bên trái.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong với bãi cỏ và cây bên phải; người chồng lên vùng bánh sau theo góc nhìn. Xe buýt chắn gần hết bề ngang đường. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [122, 67, 604, 255], visibility=0.980; person id=3: box [318, 210, 45, 129], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Đổi góc xe buýt sang 60/75/90 độ và lấy thêm frame người mới ló khỏi xe.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường thẳng có cây thưa và tường gạch, xe buýt nhỏ hơn ảnh cận; người đi ở phần phải giữa ảnh. Lô vẫn lặp lại cùng kiểu xe và nhân vật. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [157, 78, 544, 239], visibility=0.989; person id=3: box [479, 212, 38, 115], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Đổi blueprint người, trang phục và tốc độ 0.8/1.4/2.0 m/s; thêm nền khu dân cư khác.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt chiếm gần toàn chiều ngang, người sát bánh sau và vạch vàng kép; nhà nhiều tầng bên phải. Khoảng trống dưới thân xe khá rõ. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [46, 32, 680, 302], visibility=0.978; person id=3: box [242, 204, 52, 146], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Kiểm tra độ cao spawn và tiếp xúc bánh; thêm trẻ em/nhóm người bằng blueprint phù hợp nếu có.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Xe buýt phía trước tường đá, đèn chiếu thành đốm sáng lớn trên tường; người ở giữa làn phải, xe nhỏ chỉ lộ mảnh bên trái/gầm. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [242, 94, 533, 216], visibility=0.989; car id=2: box [256, 284, 80, 6], visibility=0.028; person id=3: box [513, 221, 36, 113], visibility=1.000; car id=17: box [222, 235, 23, 29], visibility=0.265. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Các box 2 có một cạnh dưới 20 px: lọc khỏi tập detection theo ngưỡng của bài, vẫn lưu nhãn gốc để truy vết. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Giảm chói tường, đổi góc đèn và thêm frame xe con không bị xe buýt che gần hết.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Người đi ở giữa đường, sedan đỏ bên phải gần mép ảnh; tường đá và đèn đường lặp với nhiều frame khác. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [130, 66, 615, 263], visibility=0.987; person id=3: box [354, 208, 48, 140], visibility=1.000; car id=14: box [779, 227, 181, 59], visibility=0.968. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Thêm chuyển động xe đỏ qua giao lộ, đa dạng seed và vị trí camera thay vì chỉ đổi nền gần nhau.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Người sát đầu xe buýt phía phải, tường đá gần phía sau. Đường vắng, phản sáng nhẹ; chưa thể hiện rõ người bất ngờ xuất hiện từ chỗ khuất. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [175, 86, 564, 230], visibility=0.981; person id=3: box [650, 211, 38, 122], visibility=0.999. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Cho người bắt đầu sau đầu xe rồi lấy mẫu theo thời gian 0.2–0.5 s.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Có hai người: người chính trước bánh đầu xe và người áo xanh đứng gần vỉa hè phải. Đây là ca đa người rõ hơn phần lớn lô. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [142, 61, 629, 271], visibility=0.978; person id=3: box [604, 207, 48, 145], visibility=0.999; person id=7: box [759, 187, 53, 187], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Cho người áo xanh tham gia băng đường ở thời điểm khác; thêm ca hai người che nhau.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Người ở phía bánh sau bên trái, xe buýt lớn và hơi nghiêng theo mặt đường; có tường gạch và cây. Gầm sáng tạo cảm giác xe nổi. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [139, 39, 656, 298], visibility=0.984; person id=3: box [278, 206, 53, 148], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Ổn định vật lý trước chụp, thay độ dốc mặt đường và kiểm tra bóng dưới bánh.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Người ở nửa phải trên vạch làn, xe buýt rất lớn trước hàng rào và cây. Bánh/gầm cho cảm giác thiếu tải trọng, đường phản sáng mạnh. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [102, 46, 726, 292], visibility=0.986; person id=3: box [530, 205, 52, 163], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Sửa tiếp đất, đổi cự ly xe 10/12/18 m và tăng mưa để thử giảm tương phản.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Giao lộ rộng có đèn tín hiệu đỏ và nhà thấp bên trái, người nhìn nghiêng khá mảnh ở trung tâm. Không có hàng xe chờ đèn. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [215, 80, 582, 237], visibility=0.988; person id=3: box [501, 210, 27, 126], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Thêm xe chờ đèn và người băng qua tại vạch; thay pha đèn để tạo nhiều ngữ cảnh.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới cầu vượt với kết cấu thép và trụ bên phải; người ở gần đầu xe buýt. Ánh sáng mặt đường mạnh dù là cảnh tối. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [150, 63, 594, 258], visibility=0.986; person id=3: box [583, 209, 41, 128], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Giảm đèn khu vực, tạo ca chuyển tiếp sáng–tối dưới cầu và xe con từ phía sau trụ.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Có sedan bên trái bị xe buýt che một phần, người cạnh bánh sau; đường bóng, nhiều cột đèn nhưng mật độ nhìn thấy vẫn thấp. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [161, 60, 687, 271], visibility=0.985; car id=2: box [307, 294, 6, 2], visibility=0.001; person id=3: box [255, 206, 54, 154], visibility=1.000; car id=4: box [49, 234, 129, 77], visibility=0.580. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Các box 2 có một cạnh dưới 20 px: lọc khỏi tập detection theo ngưỡng của bài, vẫn lưu nhãn gốc để truy vết. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Giữ ca sedan bị che vừa phải, thêm xe ở làn đối diện và thay nhân vật chính.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trong hầm, trụ lớn bên trái che đuôi xe buýt; người bên phải vẫn thấy toàn thân. Tường trắng và đèn trần chiếu khá sáng. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [230, 74, 552, 249], visibility=0.862; person id=3: box [574, 208, 44, 137], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Lấy chuỗi người tiến đến mép trụ, cân bằng ảnh hầm và ngoài trời có mưa.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Dưới cầu có nhiều dầm thép, nhà mặt phố bên phải; người ở trung tâm trước thân xe. Bánh xe và khoảng sáng dưới gầm thiếu tự nhiên. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [159, 51, 683, 282], visibility=0.984; person id=3: box [485, 206, 49, 153], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Sửa tiếp đất, đổi góc nhìn trước xe thay vì luôn nhìn ngang và thêm xe con.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Trụ cầu lớn che vùng giữa xe buýt và che gần hết người; RGB rất tối tại vị trí người, trong khi overlay vẫn tô hình người rõ. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [109, 59, 628, 274], visibility=0.660; person id=3: box [304, 207, 53, 150], visibility=1.000. Nhãn người id=3 ghi visibility=1.000 nhưng RGB bị trụ che gần hết; mask người tô lên vị trí trụ là dấu hiệu nhãn không phản ánh che khuất tĩnh. Cần rà lại, không dùng như ca người nhìn thấy hoàn toàn. Box xe đi qua trụ có thể hợp lệ vì bao các phần rời nhau, nhưng mask phải loại phần trụ. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Kiểm tra đồng bộ RGB–instance và phép tính visibility với vật thể tĩnh; chụp thêm lúc người bước khỏi trụ.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Người đi trên vạch qua đường, xe buýt tối hơn và có xe đỏ lộ bên phải phía sau. Cảnh băng đường rõ nhưng người vẫn là nhân vật lặp. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [145, 69, 547, 248], visibility=0.987; car id=2: box [294, 283, 3, 3], visibility=0.002; person id=3: box [538, 211, 33, 117], visibility=1.000; car id=6: box [664, 235, 57, 36], visibility=0.457. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Các box 2 có một cạnh dưới 20 px: lọc khỏi tập detection theo ngưỡng của bài, vẫn lưu nhãn gốc để truy vết. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Đa dạng người và pha bước chân trên vạch, thêm ánh đèn ngược và mưa lớn.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới cầu có đèn vàng, người ở trước giữa thân xe; một xe rất nhỏ ở nền bên trái. Xe buýt lớn, đường phản sáng rõ. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [211, 52, 654, 279], visibility=0.987; person id=3: box [482, 209, 48, 146], visibility=1.000; car id=4: box [113, 230, 9, 4], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Các box 4 có một cạnh dưới 20 px: lọc khỏi tập detection theo ngưỡng của bài, vẫn lưu nhãn gốc để truy vết. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Thêm phương tiện ở khoảng cách trung bình thay vì chỉ vật nhỏ xa; chỉnh gầm xe.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Trong vùng tối sát trụ/tường bên trái, xe buýt bị che phần đuôi; người khó phân biệt khỏi nền tối dù box hiển thị rõ. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [342, 78, 492, 243], visibility=0.797; person id=3: box [383, 209, 29, 131], visibility=1.000. Người id=3 nằm trong vùng rất tối cạnh vật cản; visibility=1.000 không có nghĩa là dễ nhận diện trong RGB. Cần soi kỹ mask quanh mép trụ trước khi giữ làm ground truth. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Tăng ánh sáng cục bộ vừa đủ cho người, kiểm tra mask với trụ tĩnh và thêm frame người ra vùng sáng.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Có người chính sát đầu xe và người thứ hai nhỏ hơn bên phải trước tòa nhà. Hai người tách nhau rõ; mặt đường khá sáng. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [97, 61, 670, 274], visibility=0.980; person id=3: box [665, 206, 53, 152], visibility=1.000; person id=29: box [904, 207, 40, 92], visibility=0.999. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Cho người thứ hai di chuyển gần làn xe và thay trang phục, bổ sung giao thông ở hậu cảnh.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Người đứng gần bánh sau trước vạch vàng, nền là giao lộ với đèn đường; xe buýt che gần hết đường phía trước. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [227, 75, 598, 245], visibility=0.982; person id=3: box [404, 209, 40, 131], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Thêm người chỉ lộ đầu/vai sau xe, giảm tốc độ lấy mẫu để tránh nhiều tư thế giống nhau.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Xe buýt trước tường đá sáng bên phải, người ở trước bánh đầu; một mảnh xe con lộ dưới phía trái xe buýt. Đạt thành phần xe buýt chắn đường và người băng ngang của S-01; mức mưa yêu cầu chưa thể xác nhận chỉ từ ảnh.
- Nhận xét nhãn: bus id=1: box [275, 89, 539, 226], visibility=0.985; car id=2: box [295, 278, 81, 11], visibility=0.094; person id=3: box [599, 211, 38, 117], visibility=1.000. Box người và đường bao mask trên overlay nhìn chung theo phần thân nhìn thấy; box xe bao cả vùng trống quanh thân nên cần xem mask để đánh giá sát vật. Các box 2 có một cạnh dưới 20 px: lọc khỏi tập detection theo ngưỡng của bài, vẫn lưu nhãn gốc để truy vết. Đối tượng bbox=null không được coi là vật nhìn thấy hay thêm box suy đoán.
- Cần cải thiện kịch bản: Giữ ca che khuất nặng để phân tích, đồng thời thêm sedan lộ trên 50% và mưa nhìn thấy rõ.

## Tổng kết cả lô

- **Ba vấn đề lặp lại:** (1) Nhiều xe buýt có khoảng hở/bóng tiếp xúc bất thường dưới bánh, cần kiểm tra spawn z và vật lý; đây là nhận xét thị giác, chưa xác định được nguyên nhân trong simulator. (2) Người chính, mẫu xe và bố cục xe chắn ngang lặp nhiều; người thường đã lộ toàn thân nên ít frame thể hiện quá trình xuất hiện từ chỗ khuất. (3) Đường phản sáng nhưng vệt mưa khó thấy; ảnh dưới hầm/cầu sáng mạnh, mật độ phương tiện nhìn thấy thường chỉ một xe buýt và ít xe con.
- **Tình huống còn thiếu:** Trẻ em, nhiều người đi cùng nhau, người cầm ô/áo mưa, che khuất 25/50/75%, người ở xa, sương dày/ngược sáng, ngõ Việt Nam, giờ cao điểm. Hai ảnh có thêm người là `8a6f0943` và `e04b23dc`, chưa đủ đa dạng. Số xe/người tối đa trong cấu hình không đồng nghĩa số vật xuất hiện trong camera.
- **Chất lượng nhãn:** Không suy diễn từ box null thành vật bị bỏ sót. Các mảnh xe mỏng 2–18 px nên lọc theo kích thước nhìn thấy. `ba18d40f` cần ưu tiên kiểm tra: visibility người bằng 1 nhưng trụ che người trên RGB. Mask tô qua vật cản tĩnh có thể làm chỉ số visibility sai; cần đối chiếu pipeline render, không chỉ tin số JSON. Chưa thấy bằng chứng rõ để kết luận thiếu một vật lớn ngoài các lớp đã ghi; hành khách phía sau kính không được tự thêm như người đi bộ.
- **Lần chạy sau:** Giữ cấu hình S-01 làm baseline rồi thay từng yếu tố: mưa 42/70/90, mặt trời −8/−15 độ, sương 12/40/70; cự ly xe 10/12/18 m, hướng xe 60/75/90 độ. Đặt bánh tiếp đất, đợi mô phỏng ổn định; đồng bộ timestamp RGB/instance và kiểm tra che khuất bởi trụ, cây. Thay blueprint, tốc độ người 0.8/1.4/2.0 m/s, thời điểm bắt đầu và seed. Lấy chuỗi trước–đang–sau khi người xuất hiện, bổ sung 5–10 xe có thể thấy trong camera thay vì chỉ tăng số xe toàn bản đồ.
- **Kiểm soát dữ liệu:** Giữ nhãn mô phỏng nguyên bản; tạo danh sách loại/lọc riêng. Chia train/validation/test theo lượt chạy hoặc seed, tránh đưa frame gần nhau vào các tập khác nhau. Theo dõi phân bố lớp, kích thước box, mức che khuất và độ sáng trước khi tăng số lượng.
