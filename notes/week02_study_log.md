# Week 02 Study Log

## 第二天记录

今天完成了示例标注扩展：

- 新增图片：`000003.jpg`、`000004.jpg`、`000005.jpg`。
- 新增类别：`bus`、`truck`、`motorcycle`、`traffic_light`。
- 每张新增图片至少包含 2 个目标。

今天理解：

- `SAMPLE_ANNOTATIONS` 是 Python 脚本里的示例标注数据。
- `sample_annotations_week02.json` 是脚本运行后生成的 JSON 标注文件。
- 脚本实际统计的是 JSON 文件里的 `objects` 列表。
- 每个目标包含 `class` 和 `bbox`，其中 `bbox` 当前使用 `[x1, y1, x2, y2]` 格式。

注意事项：

- 原来的 `sample_annotations.json` 如果已经存在，脚本不会自动覆盖它。
- 本周改用 `sample_annotations_week02.json`，避免旧文件影响新增类别统计。
