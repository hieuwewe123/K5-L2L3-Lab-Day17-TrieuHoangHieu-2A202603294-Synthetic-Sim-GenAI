"""Tạo ảnh xem nhanh box từ bộ nhãn CVAT đã lưu (không thay nhãn)."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from PIL import Image, ImageDraw
from simkit.cvat import parse_xml
from simkit.labels import ROAD
root = Path(__file__).resolve().parents[1]
paths = sorted((root / 'ai_images').glob('g*.png'))
sizes = {p.name: Image.open(p).size for p in paths}
boxes = parse_xml(root / 'ai_images/boxes.xml', 'Day17-ai-images', sizes, ROAD)
out = root / 'out/ai_overlays'
out.mkdir(parents=True, exist_ok=True)
colors = {'person': '#ff5050', 'car': '#00bfff', 'bus': '#ffc900'}
for p in paths:
    im = Image.open(p).convert('RGB')
    draw = ImageDraw.Draw(im)
    for box in boxes[p.name]:
        bounds = box['bounds']
        color = colors[box['label']]
        draw.rectangle(bounds, outline=color, width=2)
        draw.text((bounds[0]+2, max(0,bounds[1]-12)), box['label']+(' occ' if box['occluded']=='1' else ''), fill=color, stroke_width=1, stroke_fill='black')
    im.save(out / p.name)
print(f'{len(paths)} overlays: {out}')
