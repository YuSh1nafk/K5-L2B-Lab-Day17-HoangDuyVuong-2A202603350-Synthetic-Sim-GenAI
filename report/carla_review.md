# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Đêm, đèn đường sáng; mặt đường chỉ hơi ẩm, có vài mảng tối nhưng không thấy hạt mưa hay vũng nước, chưa ra "đêm mưa". Phố rộng có tòa nhà nhiều tầng bên trái, nhà ở bên phải. Xe buýt nằm vuông góc chắn ngang cả hai chiều, đè lên vạch vàng đôi, trông không thật vì không có lý do để xe buýt đỗ như vậy. Người đi bộ đi giữa đường ngay trước thân xe, đúng ý băng qua đường. Không thấy xe con phía trước hay xe nào khác.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 (vis 1,00) box sát vật, mask khớp đường viền; box bus rộng thêm khoảng 30 px bên phải vì tính cả gương chiếu hậu. Frame có 11 xe con và 3 người khác nhưng đều bị che hoàn toàn (bbox null), lọc đúng. Không thấy vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Đặt xe buýt dừng sát lề trong làn của nó (hoặc chỉ chéo một phần ra làn) thay vì chắn ngang cả đường; đưa một vài trong 11 xe vào tầm nhìn camera; tăng mưa lên khoảng 70–80 và độ ướt mặt đường.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Đêm, đèn đường; mặt đường có vệt phản chiếu đèn nhưng không thấy mưa rơi. Đuôi xe buýt đè lên vỉa hè, một cây trên vỉa hè xuyên thẳng qua thân xe (gốc cây nằm dưới gầm, tán cây trùm lên cửa sổ), sai vật lý. Đầu xe sát tường đá bên phải. Người đi bộ đứng sát bánh trước chứ chưa ra giữa đường. Không có xe nào khác.
- Nhận xét nhãn: Bus #1 vis 0,94: phần "bị che" là tán cây đang xuyên qua xe, nên con số này phản ánh lỗi đặt vật chứ không phải che khuất thật. Person #3 (vis 1,00) box sát. Frame có 29 xe con và 10 người khác đều bị che hoàn toàn, lọc đúng. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Bật kiểm tra va chạm khi spawn xe buýt (không đè lên cây, vỉa hè, tường) và loại ảnh này khỏi lô huấn luyện; đặt người đi bộ cách đầu xe 1–2 m trên lòng đường để đúng ca băng qua đường.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Đêm, đèn đường sáng đều; mặt đường chỉ hơi ẩm, không thấy vệt mưa hay vũng nước nên chưa ra "đêm mưa" (mưa 42). Ngã tư rộng, trống trơn: chỉ có xe buýt nằm ngang chắn cả hai chiều, đè lên vạch vàng đôi, và một người đi bộ đi giữa đường ngay trước thân xe. Không thấy xe con phía trước hay xe khác nào, trái với mật độ tối đa 40 xe của S-01.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 (vis 1,00) sát vật; box bus rộng hơn thân xe khoảng 30 px ở bên phải vì tính cả gương chiếu hậu. Cả 5 xe con trong frame đều bị che hoàn toàn (bbox null), lọc đúng. Không thấy vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Đặt xe buýt dừng ở làn sát lề thay vì chắn ngang ngã tư; tăng mật độ xe để ngã tư có xe chờ đèn; tăng lượng mưa lên khoảng 70–80 và độ ướt mặt đường để thấy phản chiếu đèn.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đêm, đèn đường và tường nhà phía sau sáng; đường khô, không thấy mưa. Xe buýt đỗ chéo, đuôi đè lên vỉa hè, phía trước có một cây trồng trên vỉa hè che phần đuôi. Người đi bộ đứng sát mép vỉa hè cạnh bánh sau, chưa thực sự băng qua đường. Bên phải có một xe con màu đỏ đang chạy, là ảnh hiếm hoi có xe khác.
- Nhận xét nhãn: Bus #1 vis 0,93 do thân cây che phần đuôi; mask cắt đúng chỗ thân cây. Person #3 và car #16 (vis 1,00) box sát. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Đặt người đi bộ ở giữa làn trước xe buýt cho đúng kịch bản băng qua đường; đưa xe buýt xuống lòng đường thay vì đè lên vỉa hè. Giữ kiểu che khuất bởi cây vì đây là ca che khuất tự nhiên hiếm trong lô.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt ở rất gần (box rộng 713 px, khoảng 74% chiều ngang ảnh), gần hơn mức 10–12 m của kịch bản. Bánh trước đè lên mép vỉa hè lát gạch, có chậu hoa. Đường khô, không thấy mưa. Người đi bộ đứng giữa đường trước xe buýt. Phía sau đầu xe có một vật màu đỏ trông như xe đang đỗ.
- Nhận xét nhãn: Bus #1 và person #3 box sát. Car #4 chỉ là dải 77×5 px lộ ra dưới gầm xe buýt (vis 0,012), nên lọc. Vật màu đỏ sau đầu xe buýt không có nhãn: nếu đó là xe thì đang thiếu nhãn, cần kiểm tra lại.
- Cần cải thiện kịch bản: Giữ khoảng cách xe buýt trong 10–12 m như kịch bản; thêm quy tắc đặt xe buýt không chạm vỉa hè; bật mưa thật sự (mưa 70+, mặt đường ướt).

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Đêm, ánh sáng khá tối và đều, khu dân cư có nhà mái đỏ và hàng rào. Mặt đường có vài mảng ướt nhưng không thấy mưa rơi. Xe buýt nằm ngang qua lòng đường cong, người đi bộ đi trước cửa xe. Không có xe nào khác.
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,00) box sát; box bus rộng thêm bên phải vì gương. Hai xe khác bị che hoàn toàn, lọc đúng. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Thêm xe con chạy ở làn đối diện hoặc xe đỗ ven đường để có nền giao thông; thêm hạt mưa và tăng độ ướt.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Đêm, đèn đường; có vệt đỏ phản chiếu đèn sau trên mặt đường, mưa nhẹ, không rõ. Xe buýt chắn ngang, người đi bộ ở trước. Bên trái có một chiếc Tesla đỗ bên kia dải phân cách, nhà gạch bên phải.
- Nhận xét nhãn: Car #12 (Tesla, vis 0,94) và person #3 box sát. Car #7 chỉ lộ một dải 82×18 px dưới gầm xe buýt (vis 0,18), quá ít thông tin, nên lọc. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Cho xe con phía trước lộ một phần ra ngoài xe buýt (lệch sang một làn) để có ca che khuất từng phần thật sự, thay vì chỉ lộ dưới gầm.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Cảnh nằm trong hầm hoặc bãi đỗ ngầm: cột bê tông, tường gạch trắng, đèn huỳnh quang. Không thể có mưa nên sai kịch bản đêm mưa, nhưng sàn lại ướt bóng như ngoài trời. Đuôi xe buýt xuyên vào cột bê tông, trông không thật. Người đi bộ đứng ở đuôi xe.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 box sát; mask không trừ phần đuôi nằm trong cột vì cột đang xuyên qua xe. Car #2 chỉ còn dải 38×9 px dưới gầm (vis 0,03), nên lọc.
- Cần cải thiện kịch bản: Loại các điểm spawn nằm trong hầm hoặc bãi đỗ khi chạy kịch bản mưa; bật kiểm tra va chạm khi đặt xe buýt để không xuyên vào cột. Nên loại ảnh này khỏi lô huấn luyện.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Đêm, khu nhà tường gạch men trắng; mặt đường có vài vũng phản chiếu đèn. Đầu xe buýt chạm vào góc tòa nhà, bánh trước sát vỉa hè. Người đi bộ đứng ngay trước bánh trước. Không có xe nào khác.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 (vis 1,00) box sát. Bốn người đi bộ khác bị che hoàn toàn, lọc đúng. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Lùi vị trí xe buýt khỏi tòa nhà vài mét; thêm xe đỗ dọc đường để cảnh có mật độ.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Khu dân cư ngoại ô có cỏ, cây và nhà gỗ, đường cong; trời tối, đèn đường sáng. Đường khô, không thấy mưa. Xe buýt nằm ngang chắn đường, đầu xe gần mép cỏ; người đi bộ ở trước bánh sau. Không có xe nào khác.
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,00) box sát. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Khu ngoại ô như thế này hợp hơn với ca trẻ em chạy ra từ sau xe buýt đỗ: nên thêm người đi bộ nhỏ (trẻ em) và đặt xe buýt đỗ dọc lề thay vì chắn ngang.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường rộng hai chiều, tường gạch và cây lá vàng bên phải. Mặt đường hơi bóng nhưng không thấy mưa. Xe buýt nằm ngang, bánh trước gần lề; người đi bộ ở trước nửa phải xe. Đây là một trong 4 ảnh chỉ có 3 đối tượng (bus, người, một xe bị che): đường hoàn toàn vắng.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 (vis 1,00) box sát. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Kiểm tra lại cấu hình mật độ: frame này gần như không có xe nào được spawn, trái với tối đa 40 xe. Nên đặt mật độ tối thiểu (ví dụ ít nhất 10 xe trong bán kính 50 m).

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt ở rất gần, đuôi xe sát mép trái ảnh, vượt mức 10–12 m. Nhà nhiều tầng có cửa cuốn bên phải. Đường hơi ướt, không thấy mưa rơi. Người đi bộ đứng trước bánh sau, đè lên vạch vàng đôi. Không có xe khác.
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,00) box sát; bus gần bị cắt ở mép trái nhưng vẫn trọn. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Giới hạn khoảng cách xe buýt trong 10–12 m; thêm xe đỗ trước các cửa cuốn bên phải để có che khuất.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Mặt đường có phản chiếu đèn khá rõ, gần với cảm giác mưa nhất trong lô dù không thấy hạt mưa. Đầu xe buýt xuyên vào tường đá bên phải, gương chiếu hậu nằm trong tường. Người đi bộ ở trước bánh trước. Có xe nhỏ ở xa phía sau đuôi xe buýt.
- Nhận xét nhãn: Bus #1 và person #3 box sát. Car #17 (23×29 px, vis 0,27) ở xa sau đuôi xe buýt: vừa đủ cỡ nhưng bị che nhiều, có thể giữ với cờ occluded hoặc lọc. Car #2 chỉ là dải 80×6 px dưới gầm (vis 0,03), nên lọc.
- Cần cải thiện kịch bản: Kiểm tra va chạm khi đặt xe buýt để không xuyên tường; giữ độ ướt mặt đường như ảnh này cho toàn lô.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Đêm, mặt đường khô; bên phải có một xe thể thao màu đỏ bật đèn pha ở làn khác. Xe buýt nằm ngang, đầu xe sát tường; người đi bộ ở trước nửa trái xe. Cảnh có một xe khác thấy rõ, đa dạng hơn phần lớn lô.
- Nhận xét nhãn: Bus #1, person #3 và car #14 (vis 0,97) box sát; box car #14 bị cắt ở mép phải ảnh nhưng vẫn đúng phần nhìn thấy. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Thêm mưa để đèn pha xe đỏ tạo lóa và phản chiếu trên mặt đường, đúng chất đêm mưa hơn.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Tường đá cao bên phải, cây bên trái; mặt đường có mảng ướt. Đầu xe buýt sát tường đá. Người đi bộ đứng sát bánh trước, gần như chạm vào xe, chứ không ở giữa đường. Không có xe nào khác dù có tới 30 xe trong danh sách (đều bị che).
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,00) box sát. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Đặt người đi bộ cách đầu xe buýt khoảng 1–2 m để có ca người ló ra từ đầu xe; đưa vài xe trong 30 xe vào tầm nhìn camera.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Khu phố có công viên, ghế đá, thùng rác. Ngoài người đi bộ chính còn có một phụ nữ áo xanh đứng trên vỉa hè bên phải, thấy rõ. Bánh trước xe buýt đè lên vỉa hè. Đường khô, không thấy mưa.
- Nhận xét nhãn: Bus #1 (vis 0,98), person #3 và person #7 (vis 1,00) box sát. Hai người khác bị che hoàn toàn, lọc đúng. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Người thứ hai nên đứng khuất một phần sau xe buýt (vis khoảng 0,3–0,6) đúng mô tả "người khuất sau xe buýt" của S-01, thay vì đứng ngoài vỉa hè lộ hoàn toàn.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Đường rộng, cầu vượt bên trái, tường gạch bên phải; mặt đường có mảng ướt. Xe buýt ở gần, nằm hơi chéo; người đi bộ ở trước bánh sau. Chỉ có 3 đối tượng trong frame, đường vắng.
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,00) box sát. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Tăng mật độ xe và người đi bộ cho frame; dùng nhiều mẫu người đi bộ khác nhau vì người này giống hệt các ảnh khác.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Đường có mũi tên rẽ trên mặt đường, cây và hàng rào gỗ bên phải. Có vệt sáng phản chiếu trên mặt đường nhưng không thấy mưa. Xe buýt ở gần, nằm ngang; người đi bộ đi ở giữa đường trước xe, đúng tư thế băng qua. Không có xe khác.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 (vis 1,00) box sát. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Đổi mẫu người đi bộ (giới tính, trang phục, áo mưa hoặc ô) để tăng đa dạng; thêm xe đi ngược chiều.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có đèn tín hiệu đỏ, nhà gạch nhiều tầng; mặt đường có vũng nước. Xe buýt nằm trên vạch dừng giữa ngã tư; người đi bộ đi trước xe. Ngã tư đèn đỏ mà không có xe nào chờ, rất vắng.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 (vis 1,00) box sát; box person hơi hẹp (27 px) nhưng vẫn ôm đủ người. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Ở ngã tư có đèn đỏ nên spawn xe chờ ở các làn; đưa người đi bộ lên vạch qua đường cho hợp lý.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới gầm cầu cạn, nhà nhiều tầng bên phải. Đầu xe buýt xuyên vào trụ cầu bê tông. Mặt đường hơi bóng, ở dưới cầu nên khó có mưa. Người đi bộ đứng trước bánh trước. Không có xe khác.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 (vis 1,00) box sát. Vì trụ cầu xuyên qua đầu xe, mask bus vẫn tô cả phần lẽ ra bị trụ che. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Kiểm tra va chạm khi đặt xe buýt để không xuyên trụ cầu; tránh điểm spawn dưới gầm cầu khi kịch bản là mưa.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Đường rộng có cầu công nghiệp phía sau; mặt đường có vệt ướt và phản chiếu đèn pha. Bên trái có chiếc Tesla bật đèn pha, bị đuôi xe buýt che một phần. Người đi bộ ở trước bánh sau. Đây là ảnh có che khuất xe con từng phần đúng ý kịch bản.
- Nhận xét nhãn: Car #4 (vis 0,58) box đúng phần nhìn thấy, giữ và đánh dấu occluded. Car #2 chỉ có 6×2 px (vis 0,001), là nhãn rác, phải lọc. Bus #1 và person #3 box sát.
- Cần cải thiện kịch bản: Giữ cấu hình xe con lộ một phần bên cạnh xe buýt như ảnh này; nên có thêm frame tương tự cho người đi bộ (người ló ra nửa người từ đuôi xe buýt).

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trong hầm hoặc bãi đỗ ngầm: tường gạch trắng, đèn trần, cột bê tông lớn ở bên trái che đuôi xe buýt. Không thể có mưa nên sai kịch bản. Người đi bộ ở trước bánh trước. Ánh sáng hầm làm phần đuôi xe rất tối.
- Nhận xét nhãn: Bus #1 vis 0,86 do cột che, mask cắt đúng ở mép cột. Person #3 (vis 1,00) box sát. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Loại điểm spawn trong hầm cho kịch bản mưa; nếu muốn giữ ca che khuất bởi cột thì làm thành kịch bản riêng (bãi đỗ ngầm), không trộn vào S-01.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Dưới kết cấu cầu, hai bên có bồn cây, ghế đá và cửa kính. Mặt đường bóng, có phản chiếu đèn. Bánh trước xe buýt đè lên vỉa hè bên phải. Người đi bộ đi giữa đường trước xe. Chỉ có 3 đối tượng, đường vắng.
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,00) box sát. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Đặt xe buýt hoàn toàn trên lòng đường; thêm xe và người trên vỉa hè cho bối cảnh phố đông.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Bãi đỗ ngầm, ánh sáng rất tối. Cột bê tông xuyên thẳng qua giữa thân xe buýt, sai vật lý. Người đi bộ đứng trước cột nhưng trong bóng tối, gần như chỉ thấy bóng đen, rất khó nhận ra bằng mắt. Không có mưa, sai kịch bản.
- Nhận xét nhãn: Bus #1 vis 0,66 vì cột "che" giữa xe, nhưng thực chất là lỗi xuyên vật. Person #3 vis 1,00 vì không có gì che, nhưng độ tương phản cực thấp: có thể giữ làm ca khó (người trong bóng tối) nếu ảnh không bị loại vì lỗi xe buýt.
- Cần cải thiện kịch bản: Bắt buộc kiểm tra va chạm khi spawn xe buýt; loại ảnh này khỏi lô. Ca người trong bóng tối nên sinh lại ở ngoài đường, chỗ thiếu đèn.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Ảnh gần đúng S-01 nhất: trời tối hơn, có sương nhẹ, mặt đường ướt, có vạch qua đường. Người đi bộ đi trên vạch ngay trước xe buýt. Phía sau đầu xe có một xe con màu đỏ bật đèn pha, bị che một phần. Xe buýt vẫn nằm chắn ngang vạch qua đường.
- Nhận xét nhãn: Bus #1, person #3 box sát. Car #6 (vis 0,46) box đúng phần lộ ra ở đầu xe buýt, giữ và đánh dấu occluded. Car #2 chỉ có 3×3 px (vis 0,002), phải lọc.
- Cần cải thiện kịch bản: Lấy cấu hình ánh sáng và sương của ảnh này làm chuẩn cho cả lô; đặt xe buýt dừng trước vạch qua đường thay vì đè lên.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới đường ray trên cao; đường có vạch vàng đôi, mặt đường ướt. Bánh trước xe buýt đè lên vỉa hè. Người đi bộ ở trước nửa phải xe. Xa bên trái có một xe rất nhỏ.
- Nhận xét nhãn: Bus #1 (vis 0,99) và person #3 (vis 1,00) box sát. Car #4 chỉ 9×4 px, dưới ngưỡng khoảng 20×20 px, nên lọc dù vis 1,00.
- Cần cải thiện kịch bản: Thêm xe ở cự ly gần hơn (20–40 m) thay vì chỉ có xe rất xa; đặt xe buýt trên lòng đường.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Rất tối, có một khối tường lớn màu đen bên trái che gần hết đuôi xe buýt, đường hẹp giữa hai bức tường. Người đi bộ đứng ở đuôi xe, sát tường, trong bóng tối nên khó thấy. Mặt đường ướt, có đèn phản chiếu. Đầu xe buýt chạm tường bên phải.
- Nhận xét nhãn: Bus #1 vis 0,80 do tường che đuôi, mask cắt đúng mép tường. Person #3 vis 1,00 nhưng độ tương phản thấp, nên giữ làm ca khó. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Giữ ca này cho đa dạng ánh sáng; nên thêm vài frame người đi bộ bước ra khỏi bóng tối vào vùng có đèn.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Phố đô thị, nhà nhiều tầng bên phải. Ngoài người đi bộ chính đứng ở đầu xe buýt còn có một người đàn ông áo kẻ đứng trên vỉa hè bên phải. Xa bên trái có một vật màu vàng trông như xe nhỏ đang đỗ. Mặt đường hơi ướt.
- Nhận xét nhãn: Bus #1, person #3 và person #29 (vis 1,00) box sát. Vật màu vàng xa bên trái (khoảng 55×35 px) không có nhãn: nếu là xe thì đang thiếu nhãn, cần kiểm tra lại.
- Cần cải thiện kịch bản: Thêm người khuất một phần sau xe buýt như kịch bản; người trên vỉa hè nên đa dạng hơn (cầm ô, mặc áo mưa) cho đúng đêm mưa.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư có đèn tín hiệu vàng, cây và nhà xa. Đường khô, ánh sáng đều, không thấy mưa. Cột đèn tín hiệu đứng trước đầu xe buýt. Người đi bộ đi ở trước bánh sau. Không có xe khác ở ngã tư.
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,00) box sát; cột đèn chỉ che một dải hẹp ở đầu xe, mask cắt đúng. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Spawn xe chờ ở ngã tư; tăng mưa vì ảnh này gần như không có dấu hiệu thời tiết.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Tường đá cao bên phải với đèn rọi sáng, cột đèn và nhà bên trái. Mặt đường khô. Đầu xe buýt sát tường đá. Người đi bộ đi ở trước bánh trước. Không có xe nào khác thấy rõ.
- Nhận xét nhãn: Bus #1 (vis 0,98) và person #3 (vis 1,00) box sát. Car #2 chỉ lộ dải 81×11 px dưới gầm (vis 0,09), nên lọc. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Cho xe con phía trước (car #2) lệch làn để lộ ra một phần; tăng mưa và độ ướt mặt đường.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:
  1. **Không thấy mưa, mật độ giao thông gần như bằng 0.** Không ảnh nào thấy hạt mưa, lóa đèn hay giọt nước trên ống kính; mặt đường thường chỉ hơi ẩm (rõ nhất ở ảnh 13, 25). Danh sách mỗi frame có tới 30–40 đối tượng nhưng gần như tất cả bị che hoàn toàn: chỉ 5/30 ảnh (04, 07, 14, 21, 25) thấy rõ một xe con, và 2/30 ảnh (16, 28) thấy thêm một người. Ảnh 11, 17, 23, 24 chỉ có 3 đối tượng.
  2. **Đặt xe buýt sai vật lý và lặp một bố cục.** Cả 30 ảnh là cùng một xe buýt trắng, nằm vuông góc giữa khung hình, chắn ngang cả đường. Xe buýt đè lên vỉa hè (02, 04, 05, 16, 23, 26), chạm hoặc xuyên vào tường, cây, cột (02, 08, 13, 20, 24). Ba ảnh (08, 22, 24) nằm trong hầm hoặc bãi đỗ ngầm nên không thể có mưa. Đề xuất loại 02, 08, 22, 24.
  3. **Xe con phía trước và ca che khuất bị mất.** Car #2 (xe con phía trước theo kịch bản) bị xe buýt che ở cả 30 ảnh, vis cao nhất chỉ 0,094. Các nhãn xe chỉ lộ một dải dưới gầm xe buýt hoặc vài pixel (05, 07, 08, 13, 21, 25, 30, trong đó 21 và 25 chỉ 6×2 và 3×3 px), cùng xe quá nhỏ ở ảnh 26 (9×4 px), cần lọc bằng ngưỡng vis < 0,2 hoặc cạnh < 20 px. Người đi bộ chính luôn có vis ≥ 0,999, không có ảnh nào người bị che một phần.
- Tình huống còn thiếu:
  - Người đi bộ bị xe buýt che một phần (vis khoảng 0,3–0,7), ví dụ người ló ra nửa người từ đầu hoặc đuôi xe buýt, đúng ca nguy hiểm mà S-01 nhắm tới.
  - Xe con phía trước nhìn thấy được, lệch làn so với xe buýt.
  - Mưa to thật: hạt mưa, vũng nước, phản chiếu và lóa đèn pha xe ngược chiều.
  - Đa dạng người đi bộ: cả lô dùng cùng một mẫu người mặc đồ kaki; thiếu trẻ em, người già, người cầm ô hoặc mặc áo mưa, người đi nhóm, người chạy.
  - Xe buýt ở vị trí hợp lý (đỗ sát lề, dừng ở trạm, dừng trước vạch qua đường), nhìn chéo hoặc từ đầu/đuôi xe, không chỉ góc ngang.
  - Giao thông đông: ngã tư có xe chờ đèn (ảnh 19, 29 có đèn tín hiệu nhưng đường trống), xe đỗ ven đường.
- Đề xuất kịch bản cho lần chạy sau:
  - **Thời tiết:** mưa 75–85, độ ướt mặt đường 80+, vũng nước 40+, sương khoảng 20; lấy ánh sáng và sương của ảnh 25 làm chuẩn.
  - **Xe buýt:** spawn có kiểm tra va chạm, chỉ ở điểm trên lòng đường ngoài trời (loại hầm, bãi đỗ, gầm cầu); dừng sát lề hoặc ở trạm, góc lệch ngẫu nhiên 0–30° so với chiều đường thay vì luôn vuông góc; khoảng cách 8–15 m.
  - **Người đi bộ:** chọn ngẫu nhiên trong tất cả mẫu walker của CARLA (có trẻ em); vị trí người chính trải từ giữa đường đến 0,5–1 m trước đầu xe buýt, để có frame người vừa ló ra; ít nhất 30% frame có một người bị xe buýt che một phần.
  - **Giao thông:** đặt mật độ tối thiểu, ví dụ ít nhất 8 xe trong bán kính 50 m quanh camera; xe con phía trước lệch nửa làn để luôn lộ ra một phần.
  - **Nhãn:** tự động lọc đối tượng có vis < 0,2 hoặc box nhỏ hơn 20×20 px; gắn cờ occluded cho vis 0,2–0,8.
