#!/usr/bin/env python3
"""
Build script for Wanmei Card Map.
Reads attraction data and boundary GeoJSON, injects into HTML template.

Usage:
    python scripts/build_map.py
"""

import json, sys, os

sys.stdout.reconfigure(encoding='utf-8')

# Project root (parent of scripts/)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with open(os.path.join(ROOT, 'data', 'attractions.json'), 'r', encoding='utf-8') as f:
    spots = json.load(f)['geocoded']

with open(os.path.join(ROOT, 'data', 'anhui_boundary.json'), 'r', encoding='utf-8') as f:
    anhui_geo = json.load(f)

must_visit = ['天柱山景区', '天堂寨景区', '西递', '八里河旅游区', '琅琊山景区']

js_spots = []
removed = 0
for s in spots:
    rt = str(s.get('resType', ''))
    grade = s.get('gradeType') or '未评级'
    if rt == '1' and grade in ('AAA', 'AA', 'A'):
        removed += 1
        continue

    js_spots.append({
        'name': s['name'],
        'lat': s['geo_lat'],
        'lon': s['geo_lon'],
        'price': int(s['price']) if s['price'] else 0,
        'city': (s.get('cityName') or '').replace(' ', ''),
        'area': (s.get('areaName') or '').replace(' ', '').replace('\u3000', ''),
        'addr': s.get('address', ''),
        'openTime': s.get('openTime', '') or '',
        'phone': s.get('contactMobile', '') or '',
        'labels': s.get('labelIds', '') or '',
        'pic': s.get('picUrl', '') or '',
        'grade': grade,
        'intro': (s.get('introduction') or '')[:150],
        'resType': int(rt) if rt.isdigit() else 1,
    })

with open(os.path.join(ROOT, 'scripts', 'template.html'), 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('__SPOTS_DATA__', json.dumps(js_spots, ensure_ascii=False))
html = html.replace('__ANHUI_GEOJSON__', json.dumps(anhui_geo, ensure_ascii=False))
html = html.replace('__MUST_VISIT__', json.dumps(must_visit, ensure_ascii=False))

out_path = os.path.join(ROOT, 'index.html')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(html)

print(f'Done: {os.path.getsize(out_path):,} bytes')
print(f'Spots: {len(js_spots)} (removed {removed} 3A scenic spots)')
