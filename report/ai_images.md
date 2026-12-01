# Ảnh sinh bằng AI

- Model / công cụ: Stable Diffusion v1.5 (`stable-diffusion-v1-5/stable-diffusion-v1-5`, giấy phép CreativeML OpenRAIL-M) chạy bằng `diffusers` trên Google Colab, GPU T4. Scheduler DPMSolverMultistep, 30 bước, guidance 7,5, ảnh 768×432 (16:9 như dashcam), fp16. Mỗi prompt chạy 4 seed cố định nên sinh lại được đúng ảnh. Code: [`scripts/colab_sinh_anh.py`](../scripts/colab_sinh_anh.py); prompt và seed từng ảnh: [`ai_images/prompts.json`](../ai_images/prompts.json).
- Prompt (ghi các prompt đã dùng): mỗi nhóm kịch bản có 2 biến thể (v0, v1) để ảnh đa dạng hơn so với prompt gợi ý.
  - Negative prompt (dùng chung): `cartoon, illustration, painting, anime, 3d render, cgi, deformed, distorted, disfigured, extra limbs, extra wheels, melted car, blurry, lowres, text, watermark, logo, aerial view, top-down view, interior of car, dashboard`
  - **G1** v0: `dashcam photo from a car, Vietnamese residential street, a white bus parked at the right curb, a small child in school uniform stepping out from behind the front of the parked bus into the road, shophouses, parked motorbikes, daytime, photorealistic, wide angle`
  - **G1** v1: `car dashcam view, narrow street in Vietnam, yellow school bus parked at the curb, a little girl running out from behind the bus, parked cars, afternoon light, photorealistic`
  - **G2** v0: `dashcam photo, Hanoi street at night, heavy rain, pedestrian with umbrella crossing the road in front of the car, wet road reflections, street lights, rain streaks, photorealistic`
  - **G2** v1: `car dashcam view at night in Ho Chi Minh City, pouring rain, people in raincoats crossing at a crosswalk, a city bus ahead, headlight glare on wet asphalt, photorealistic`
  - **G3** v0: `dashcam photo, narrow Vietnamese alley, parked cars along both sides, people walking, street vendors, daytime, photorealistic`
  - **G3** v1: `car dashcam view driving slowly in a narrow Hanoi alley, tube houses, a parked car and a parked van, pedestrians walking, sunny day, photorealistic`
  - **G4** v0: `dashcam photo, Vietnamese road in dense fog, a bus and cars ahead with tail lights on, a person standing on the roadside, early morning, photorealistic`
  - **G4** v1: `car dashcam view driving towards the low sun, strong backlight and lens flare, Vietnamese city road, silhouettes of pedestrians crossing, cars and a bus ahead, photorealistic`
  - **G5** v0: `dashcam photo, crowded Vietnamese city street at rush hour, city buses, cars, many pedestrians on the sidewalk, motorbikes, evening, photorealistic`
  - **G5** v1: `car dashcam view in a traffic jam in Ho Chi Minh City at rush hour, green city bus in the next lane, taxis and cars, people crossing between vehicles, late afternoon, photorealistic`
- Số ảnh sinh ra: 40 (5 nhóm × 2 prompt × 4 seed).            Số ảnh giữ lại: 26 (loại 14).

  | Nhóm | Giữ | Ảnh giữ | Ảnh loại và lý do |
  |---|---:|---|---|
  | G1 | 4 | g1_03, g1_05, g1_07, g1_08 | g1_01, g1_02, g1_04, g1_06: không có xe buýt (chỉ có xe van trắng hoặc đường trống), sai kịch bản |
  | G2 | 6 | g2_02, g2_03, g2_04, g2_06, g2_07, g2_08 | g2_01: nhòe như tranh vẽ, đèn thành khối màu, người không ra hình; g2_05: không có ai băng qua đường, vật thể quá nhỏ |
  | G3 | 6 | g3_01 … g3_06 | g3_07: đường hai làn rộng, không phải ngõ hẹp; g3_08: ngõ gần như trống, chỉ có một người rất nhỏ |
  | G4 | 5 | g4_02, g4_04, g4_05, g4_06, g4_08 | g4_01, g4_03: đường trống trong sương, không có người hay xe; g4_07: hai mặt trời, người cao bất thường đứng giữa đường |
  | G5 | 5 | g5_01 … g5_05 | g5_06: góc nhìn từ trên cao, các xe ở giữa bị chảy và nhòe; g5_07, g5_08: góc nhìn như flycam với hàng trăm xe tí hon, không phải dashcam |

  Tôi giữ tên file gốc (có chỗ nhảy số) để mỗi ảnh vẫn khớp với seed trong `prompts.json`.
- Gán nhãn (`ai_images/boxes.xml`): 144 box gồm 91 `person`, 43 `car`, 10 `bus`; 3 box bật `occluded`.
  - Cách làm: YOLOv8x (COCO, ngưỡng 0,35) tạo 131 box nháp; lớp `truck` gộp vào `car`; bỏ xe máy, xe đạp và box nhỏ hơn 20 px. Sau đó tôi rà lại trong `scripts/label_ai.py`: vẽ thêm vật YOLO bỏ sót (g2_04, g2_07, g3_01, g4_02, g5_02, g5_05), sửa lớp sai (xe van ở g4_06 bị nhận là `bus`), xóa box trùng và box đặt nhầm lớp (xe lôi ở g4_05 bị nhận là `bus`).
  - Giới hạn: tôi chỉ rà ở mức cơ bản. Nhiều người và xe trong ảnh AI bị méo, dính vào nhau hoặc không ra hình rõ ràng, nên không có ranh giới rõ để vẽ box sát. Vì vậy các cảnh đông (G5, nhất là g5_05) vẫn còn sót người lái xe máy và ô tô ở tầm trung. Box người lái xe máy theo kiểu YOLO còn bao cả phần xe bên dưới. Cờ `occluded` mới được bật cho một số ít vật.
- Lỗi thường gặp ở ảnh AI:
  - **Không dựng được bố cục chính xác.** Cả 8 ảnh G1 đều không có trẻ em bước ra từ sau xe buýt. Model vẽ được "xe buýt đỗ" và "người" riêng lẻ nhưng không đặt được người ở đúng vị trí bị xe buýt che. 4 ảnh G1 giữ lại chỉ có xe buýt đỗ ven đường và người đi gần đó.
  - **Chữ và chi tiết bị méo.** Chữ trên xe buýt và biển hiệu là ký tự vô nghĩa (g1_07, g1_08, g5_04). Xe ở xa và xe trong cảnh đông bị dính vào nhau. Người ở xa thường không rõ tay chân.
  - **Bối cảnh "Việt Nam" chung chung.** Hay ra núi đá vôi kiểu Ninh Bình ngay giữa phố (g1_05, g1_08), xe buýt vàng kiểu xe đưa đón học sinh của Mỹ, biển hiệu giống chữ Trung Quốc (g5_04). Cảnh đêm mưa thì đèn neon rực quá mức.
  - **Prompt bị hiểu lệch.** Prompt G5 v0 ra cảnh toàn xe máy, gần như không có ô tô hay xe buýt. G5 v1 thì chuyển sang góc nhìn từ trên cao dù negative prompt có "aerial view". Prompt sương mù dễ ra đường trống không có vật nào.
  - **Ngược sáng ra bóng đen.** Người và xe chỉ còn là bóng đen (g4_05, g4_06, g4_08), khó vẽ box sát.
  - **Box nháp của YOLO không đủ tin cậy.** YOLO không thấy gì ở g3_01 (ngõ có nhiều người) và g4_02 (xe trong sương), và bỏ sót nhiều người đi xe máy ở xa trong G5. Vì vậy không thể dùng box tự động mà không sửa tay.
- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - **Hơn:**
    - Ảnh trông thật hơn: kết cấu, ánh sáng và bối cảnh đa dạng. Lô CARLA có 30 ảnh nhưng cùng một xe buýt, cùng một người đi bộ và cùng một bố cục.
    - Thể hiện được thời tiết mà lô CARLA thiếu: mặt đường ướt phản chiếu đèn, giọt mưa trên kính (g2_03), sương mù, lóa ngược sáng.
    - Mật độ người và xe cao, có xe máy và nhà ống, đúng đặc trưng giao thông Việt Nam hơn Town03.
  - **Kém:**
    - Không có nhãn tự động: phải vẽ box tay, và ranh giới vật mờ trong mưa, sương hay ngược sáng nên khó vẽ sát. CARLA cho sẵn box, mask và visibility chính xác đến từng pixel.
    - Không điều khiển được vị trí vật: đúng ca quan trọng nhất (trẻ em bị xe buýt che) lại không sinh được, trong khi CARLA đặt được người và xe buýt ở toạ độ mong muốn.
    - Có lỗi hình học (chữ méo, xe dính nhau, hai mặt trời), không kiểm soát được thông số camera (góc nhìn trên cao) và không có chuỗi frame liên tục.
    - Không có depth, segmentation hay visibility. Muốn có các nhãn này phải tự làm thêm.
