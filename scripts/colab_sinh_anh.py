# Sinh ảnh AI cho Day 17 trên Google Colab (Runtime -> Change runtime type -> T4 GPU).
# Dán toàn bộ file này vào MỘT ô code và chạy. Xong sẽ có ai_gen.zip trong thanh Files.
#
# - 5 nhóm kịch bản (G1..G5), mỗi nhóm 2 biến thể prompt x 4 seed = 8 ảnh, tổng 40 ảnh.
#   Sinh dư để loại ảnh hỏng, sau đó giữ 20-30 ảnh.
# - prompts.json ghi lại model, prompt, negative prompt, seed của từng ảnh.
# - detections.json: box nháp của YOLOv8x (COCO) cho person / car (gồm truck) / bus,
#   chỉ để gán nhãn nhanh hơn; mọi box đều phải được người xem và sửa lại.

import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "diffusers", "transformers",
                "accelerate", "ultralytics"], check=True)

import json, os, shutil, torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler

MODEL = "stable-diffusion-v1-5/stable-diffusion-v1-5"
W, H, STEPS, CFG = 768, 432, 30, 7.5
NEG = ("cartoon, illustration, painting, anime, 3d render, cgi, deformed, distorted, disfigured, "
       "extra limbs, extra wheels, melted car, blurry, lowres, text, watermark, logo, "
       "aerial view, top-down view, interior of car, dashboard")

PROMPTS = {
    "g1": [  # Trẻ em xuất hiện từ sau xe buýt đang đỗ
        "dashcam photo from a car, Vietnamese residential street, a white bus parked at the right curb, "
        "a small child in school uniform stepping out from behind the front of the parked bus into the road, "
        "shophouses, parked motorbikes, daytime, photorealistic, wide angle",
        "car dashcam view, narrow street in Vietnam, yellow school bus parked at the curb, "
        "a little girl running out from behind the bus, parked cars, afternoon light, photorealistic",
    ],
    "g2": [  # Đêm mưa, người băng qua đường
        "dashcam photo, Hanoi street at night, heavy rain, pedestrian with umbrella crossing the road "
        "in front of the car, wet road reflections, street lights, rain streaks, photorealistic",
        "car dashcam view at night in Ho Chi Minh City, pouring rain, people in raincoats crossing at a "
        "crosswalk, a city bus ahead, headlight glare on wet asphalt, photorealistic",
    ],
    "g3": [  # Ngõ hẹp ban ngày, nhiều người và xe đỗ
        "dashcam photo, narrow Vietnamese alley, parked cars along both sides, people walking, "
        "street vendors, daytime, photorealistic",
        "car dashcam view driving slowly in a narrow Hanoi alley, tube houses, a parked car and a parked "
        "van, pedestrians walking, sunny day, photorealistic",
    ],
    "g4": [  # Sương mù hoặc ngược sáng
        "dashcam photo, Vietnamese road in dense fog, a bus and cars ahead with tail lights on, "
        "a person standing on the roadside, early morning, photorealistic",
        "car dashcam view driving towards the low sun, strong backlight and lens flare, Vietnamese city "
        "road, silhouettes of pedestrians crossing, cars and a bus ahead, photorealistic",
    ],
    "g5": [  # Giờ tan tầm đông đúc
        "dashcam photo, crowded Vietnamese city street at rush hour, city buses, cars, many pedestrians "
        "on the sidewalk, motorbikes, evening, photorealistic",
        "car dashcam view in a traffic jam in Ho Chi Minh City at rush hour, green city bus in the next "
        "lane, taxis and cars, people crossing between vehicles, late afternoon, photorealistic",
    ],
}
SEEDS_PER_PROMPT = 4

pipe = StableDiffusionPipeline.from_pretrained(MODEL, torch_dtype=torch.float16).to("cuda")
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)

out = "ai_gen"
shutil.rmtree(out, ignore_errors=True)
os.makedirs(out)
log = {"model": MODEL, "scheduler": "DPMSolverMultistep", "steps": STEPS, "guidance": CFG,
       "size": [W, H], "negative_prompt": NEG, "images": []}
for group, prompts in PROMPTS.items():
    n = 0
    for v, prompt in enumerate(prompts):
        for k in range(SEEDS_PER_PROMPT):
            n += 1
            seed = 1000 * (int(group[1]) * 10 + v) + k
            result = pipe(prompt, negative_prompt=NEG, width=W, height=H, num_inference_steps=STEPS,
                          guidance_scale=CFG, generator=torch.Generator("cuda").manual_seed(seed))
            name = f"{group}_{n:02d}.png"
            result.images[0].save(f"{out}/{name}")
            flagged = bool(result.nsfw_content_detected and result.nsfw_content_detected[0])
            log["images"].append({"file": name, "group": group, "variant": v, "prompt": prompt,
                                  "seed": seed, "safety_blacked_out": flagged})
            print(name, "seed", seed, "(bị che đen bởi safety checker)" if flagged else "")
json.dump(log, open(f"{out}/prompts.json", "w"), ensure_ascii=False, indent=1)

del pipe
torch.cuda.empty_cache()

# Box nháp bằng YOLOv8x. COCO: 0 person, 2 car, 5 bus, 7 truck (-> car). Không lấy xe máy, xe đạp.
from ultralytics import YOLO
COCO = {0: "person", 2: "car", 5: "bus", 7: "car"}
det = YOLO("yolov8x.pt")
boxes = {}
for item in log["images"]:
    r = det(f"{out}/{item['file']}", conf=0.35, verbose=False)[0]
    rows = []
    for (x1, y1, x2, y2), c, p in zip(r.boxes.xyxy.tolist(), r.boxes.cls.tolist(), r.boxes.conf.tolist()):
        if int(c) in COCO and x2 - x1 >= 20 and y2 - y1 >= 20:
            rows.append({"label": COCO[int(c)], "xyxy": [round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1)],
                         "conf": round(p, 3)})
    boxes[item["file"]] = rows
json.dump(boxes, open(f"{out}/detections.json", "w"), indent=1)

shutil.make_archive("ai_gen", "zip", ".", out)
print("Xong. Tải ai_gen.zip ở thanh Files bên trái.")
