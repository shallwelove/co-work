# 皖美生活数字旅游年卡 - 精选景区交互地图

安徽省「皖美生活数字旅游年卡」景区数据可视化项目。通过逆向小程序 API 获取景区数据，生成可离线使用的交互式地图。

## 在线预览

启用 GitHub Pages 后，访问：`https://<username>.github.io/wanmei-card-map/`

## 功能特性

- 高德中文底图 + 安徽省 16 地市行政边界
- 74 个精选景区标记（门票 > 50 元，剔除 3A 及以下）
- 按 5A / 4A / 其他分类筛选
- 必打卡 Top5 推荐（常驻标注）
- 景点聚合 + 弹窗详情（图片、营业时间、电话）
- 完全自包含 HTML，无需服务器

## 项目结构

```
├── index.html              # 主地图文件（可直接浏览器打开）
├── data/
│   ├── attractions.json    # 景区数据（含坐标）
│   └── anhui_boundary.json # 安徽省地市边界 GeoJSON
├── scripts/
│   ├── template.html       # 地图 HTML 模板
│   └── build_map.py        # 数据注入构建脚本
├── LICENSE
└── README.md
```

## 本地使用

直接用浏览器打开 `index.html` 即可。

## 重新构建

修改 `data/attractions.json` 后，运行：

```bash
python scripts/build_map.py
```

## 数据来源

- 景区数据：皖美生活数字旅游年卡小程序 API
- 行政边界：[DataV.GeoAtlas](https://geo.datav.aliyun.com/)
- 地图瓦片：高德地图 / OpenStreetMap

## License

MIT
