# Week 03 Study Log

日期：2026-05-25 至 2026-05-31

本周投入时间：待确认

说明：本次自动化未找到 `roadmap/phase1_8_week_plan.md`，改用当前仓库中的 `roadmap/three_month_stage_plan.md`、`roadmap/three_month_plan.md` 和现有 `notes/`、`exercises/`、`outputs/` 文件判断本周进度。当前线程中可见的最近一周学习对话有限，无法确认的内容均标为“待确认”。

## 本周完成任务

- 完成并整理 Week 03 PyTorch 相关练习脚本：
  - `exercises/week03_tensor_basics.py`
  - `exercises/week03_dataset_dataloader_preview.py`
  - `exercises/week03_annotation_dataset_preview.py`
  - `exercises/week03_minimal_training_preview.py`
- `week03_tensor_basics.py` 已包含 tensor 创建、`shape` / `dtype` / `device` 查看、基础统计运算、NumPy 到 Tensor 转换、图片维度 `H,W,C -> C,H,W`、像素归一化 `0-255 -> 0-1` 和 batch shape 预览。
- `week03_dataset_dataloader_preview.py` 已用假图片和假标签实现 `Dataset` / `DataLoader` 的 batch 预览。
- `week03_annotation_dataset_preview.py` 已把 `sample_annotations_week02.json` 接入 `Dataset`，返回假图片 tensor、目标对象列表、类别列表、bbox tensor 和目标数量。
- `week03_minimal_training_preview.py` 已提前预演最小训练闭环：`Dataset -> DataLoader -> model -> loss -> backward -> optimizer.step()`，训练 2 个 epoch 并打印 loss。
- 本周输出中已有标注可视化和类别统计图，包括 `outputs/week03_class_counts.png`、`outputs/week03_json_3boxes.jpg`、`outputs/week03_json_boxes.jpg`、`outputs/week03_blank.jpg`。
- 文献候选记录 `notes/bev_paper_candidates.md` 当前可确认包含 LSS 和 BEVFormer 两条记录；本周是否新增 2-3 个候选项目：待确认。

## 学会的概念

- Tensor 的基础属性：`shape`、`dtype`、`device`。
- Tensor 的基础统计操作：`mean()`、`sum()`、`max()`、`min()`。
- NumPy 数组与 PyTorch Tensor 的转换。
- 图像 tensor 维度顺序：普通图像数组常见为 `H,W,C`，PyTorch 模型输入常见为 `C,H,W`。
- 图像像素归一化：把 `uint8` 的 `0-255` 转成 `float` 的 `0-1`。
- batch 的基本形状：示例中为 `[batch_size, channels, height, width]`，如 `[4, 3, 224, 224]`。
- `Dataset` 负责按索引取一条样本，`DataLoader` 负责打包 batch 和 shuffle。
- JSON 标注可以转换为模型可用的数据结构：类别列表、bbox tensor、目标数量。
- 最小训练循环包含 forward、loss、backward、optimizer step。

## 产出的脚本 / 图片 / 表格 / 笔记

- 脚本：
  - `exercises/week03_tensor_basics.py`
  - `exercises/week03_dataset_dataloader_preview.py`
  - `exercises/week03_annotation_dataset_preview.py`
  - `exercises/week03_minimal_training_preview.py`
  - `exercises/week02_visualize_annotations.py` 本周仍对应 Week 03 输出图生成逻辑。
- 图片：
  - `outputs/week03_class_counts.png`
  - `outputs/week03_json_3boxes.jpg`
  - `outputs/week03_json_boxes.jpg`
  - `outputs/week03_blank.jpg`
- 数据：
  - `sample_annotations_week02.json`，包含 5 张示例图片记录和 car、pedestrian、cyclist、bus、truck、motorcycle、traffic_light 等类别。
- 笔记：
  - `notes/bev_paper_candidates.md`，可确认包含 LSS 与 BEVFormer 候选记录。
  - `notes/bev_idea_matrix.md` 未在仓库中找到，仍为待完成或待确认。

## 遇到的报错与解决方式

- 报错：本次自动化尝试读取 `roadmap/phase1_8_week_plan.md` 时文件不存在。
  - 处理：改读仓库中实际存在的 `roadmap/three_month_stage_plan.md`、`roadmap/three_month_plan.md`、`roadmap/bev_paper_track.md`，并按其中的 2026-05-25 至 2026-05-31 Week 03 任务总结。
- 报错：本次自动化尝试运行 Week 03 Python 脚本时，`python` / Python Manager 报 `PermissionError: [WinError 5] 拒绝访问: 'C:\\Users\\...\\AppData\\Local\\Python'`。
  - 处理：没有把脚本运行结果写成已验证通过；本日志仅根据脚本内容和文件产出确认完成情况。
  - 建议：下次学习前检查 Python 解释器权限或改用明确可访问的虚拟环境解释器，例如项目内 `.venv`。
- 代码注意点：`week03_minimal_training_preview.py` 中每个 batch 内连续调用了两次 `optimizer.zero_grad()`，第二次在 `loss.backward()` 前不会破坏训练，但属于重复操作；后续整理时保留一次即可。
- 代码注意点：`week03_annotation_dataset_preview.py` 变量名使用 `object`，会遮蔽 Python 内置名；后续可改成 `objects`，提升可读性。
- 运行验证状态：待确认。当前自动化环境未能实际执行脚本。

## 仍不清楚的问题

- 本周实际投入时间：待确认。
- Week 03 四个脚本是否已在用户本机正常运行并看到输出：待确认。
- `notes/bev_paper_candidates.md` 本周是否补充了 LSS / BEVFormer 方法图回顾之外的新候选项目：待确认。
- 是否已经完成 LSS 和 BEVFormer 各 5-8 句话的方法图回顾：待确认。
- `notes/bev_idea_matrix.md` 尚未找到，初步 idea 矩阵是否已经在其他文件中记录：待确认。
- 最小训练脚本是否需要保存 loss 曲线：待确认；当前 Week 03 只看到 loss 打印预演脚本，未看到 `outputs/week04_loss_curve.png`。

## 下周计划调整建议

- Week 04 优先把最小训练闭环整理成正式脚本 `exercises/week04_minimal_training_loop.py`，保留清晰的 forward、loss、backward、optimizer step 顺序。
- 先修复或绕过 Python Manager 权限问题，确保 Week 03 四个脚本和 Week 04 训练脚本都能独立运行。
- 若 Matplotlib 可用，保存 `outputs/week04_loss_curve.png`；如果环境仍不稳定，先保留可复现的控制台 loss 记录。
- 补齐 `notes/bev_paper_candidates.md`：至少确认 LSS、BEVFormer 和 1 个新增候选项目都有任务、输入、输出、数据集、代码/权重、复现难度和卡点记录。
- 新建 `notes/bev_idea_matrix.md`，先写 2-3 个粗粒度 idea，不急着定最终创新点，但每个 idea 至少对应文献依据或明确失败案例。
- Week 04 的重点应从纯基础概念转向“训练闭环 + LSS 精读 + idea 矩阵初版”，避免继续停留在 tensor / DataLoader 的重复练习。
