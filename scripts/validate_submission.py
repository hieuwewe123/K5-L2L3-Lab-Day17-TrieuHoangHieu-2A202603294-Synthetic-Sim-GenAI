"""Kiểm tra bộ bài nộp: python scripts/validate_submission.py."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from PIL import Image
from simkit.cvat import parse_xml
from simkit.labels import ROAD

ROOT = Path(__file__).resolve().parents[1]

def main():
    errors = []
    review = (ROOT / 'report/carla_review.md').read_text(encoding='utf-8')
    names = re.findall(r'^## \d+\. (\S+\.png)', review, re.M)
    if len(names) != 30 or len(set(names)) != 30:
        errors.append('Review phải có đúng 30 ảnh riêng biệt.')
    for label in ('Hiện trạng', 'Nhận xét nhãn', 'Cần cải thiện kịch bản'):
        entries = re.findall(rf'^- {label}:\s*(.*)$', review, re.M)
        if len(entries) != 30 or any(not entry.strip() for entry in entries):
            errors.append(f'Thiếu nội dung: {label}')
    for name in names:
        for folder in ('data/class_pack/road/qc/rgb', 'labels_carla/overlay'):
            if not (ROOT / folder / name).is_file():
                errors.append(f'Thiếu {folder}/{name}')
    images, groups = {}, Counter()
    for path in sorted((ROOT / 'ai_images').iterdir()):
        if path.suffix.lower() not in {'.png', '.jpg', '.jpeg', '.webp'}:
            continue
        with Image.open(path) as im:
            im.load()
            images[path.name] = im.size
        match = re.fullmatch(r'g([1-5])_\d+\.(png|jpg|jpeg|webp)', path.name)
        if match:
            groups[match[1]] += 1
        else:
            errors.append(f'Tên ảnh chưa theo nhóm: {path.name}')
    if not 20 <= len(images) <= 30:
        errors.append(f'Cần 20–30 ảnh AI, hiện có {len(images)}.')
    for group in '12345':
        if groups[group] < 4:
            errors.append(f'G{group} cần ít nhất 4 ảnh, hiện có {groups[group]}.')
    provenance = ROOT / 'ai_images/provenance.json'
    if not provenance.is_file():
        errors.append('Thiếu provenance.json ghi prompt và nguồn sinh ảnh.')
    else:
        records = json.loads(provenance.read_text(encoding='utf-8-sig'))
        if len(records) != len(images) or {r['file'] for r in records} != set(images):
            errors.append('Provenance không khớp danh sách ảnh.')
        hashes = set()
        for record in records:
            filename = record['file']
            if filename not in images:
                continue
            digest = hashlib.sha256((ROOT / 'ai_images' / filename).read_bytes()).hexdigest()
            if digest != record.get('sha256') or not record.get('prompt', '').strip():
                errors.append(f'{filename}: thiếu/sai hash hoặc prompt.')
            if digest in hashes:
                errors.append(f'{filename}: nội dung ảnh trùng hoàn toàn.')
            hashes.add(digest)
    xml = ROOT / 'ai_images/boxes.xml'
    if not xml.is_file():
        errors.append('Thiếu ai_images/boxes.xml.')
    elif images:
        try:
            labels = parse_xml(xml, 'Day17-ai-images', images, ROAD)
            for name, boxes in labels.items():
                if not boxes:
                    errors.append(f'{name}: chưa có box; cần rà ảnh.')
                for box in boxes:
                    x, y, r, b = box['bounds']
                    if min(r-x, b-y) < 20:
                        errors.append(f'{name}: box dưới ngưỡng 20×20 px.')
            print('Số box theo lớp:', dict(Counter(b['label'] for a in labels.values() for b in a)))
        except (ValueError, TypeError, KeyError) as exc:
            errors.append(f'XML không hợp lệ: {exc}')
    ai_report = (ROOT / 'report/ai_images.md').read_text(encoding='utf-8')
    if len(ai_report.strip()) < 1000:
        errors.append('Report AI chưa đủ model, prompt, số lượng và nhận xét.')
    print(f'CARLA: {len(names)} ảnh; AI: {len(images)} ảnh; nhóm: {dict(groups)}')
    if errors:
        print('\n'.join('LỖI: '+error for error in errors))
        return 1
    print('ĐẠT kiểm tra cấu trúc. Vẫn cần kiểm tra trực quan box và nội dung trước khi nộp.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
