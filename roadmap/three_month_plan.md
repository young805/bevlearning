# 3 个月 BEV 感知论文产出压缩计划

默认每周投入 20-30 小时。这个计划的目标不是先系统学完深度学习，而是 **快速补最小基础、尽早跑通 baseline、边复现边找问题、实验和写作并行**。如果每周只能投入 10 小时左右，3 个月目标风险很高，应优先保证 baseline 复现和实验记录，不要同时追求过多论文和复杂创新。

## 总体节奏

- 第 1 个月（2026-05-11 至 2026-06-07）：完成 Python/JSON/图像/Tensor/Dataset/DataLoader/最小训练循环，建立 5 篇 BEV 候选记录。
- 第 2 个月（2026-06-08 至 2026-07-05）：跑通 CNN 或 2D 感知 demo，完成自动驾驶数据样例读取/可视化，确定并开始配置 BEV baseline。
- 第 3 个月（2026-07-06 至 2026-08-02）：固定一个 BEV baseline，完成小规模复现、一个轻量改进、主实验/消融/可视化和论文初稿。

三阶段具体任务见 `roadmap/three_month_stage_plan.md`。每个阶段内部已经拆成 4 个自然周执行块；后续按实际进度滚动更新周任务，不再单独维护旧的按周阶段计划。

## 第 1 个月：基础闭环和 BEV 预热

目标：具备运行 PyTorch 小脚本、读标注、做图像 tensor 处理、理解 Dataset/DataLoader 和最小训练循环的能力。

学习内容：

- Python：函数、列表、字典、JSON/CSV、文件路径。
- Numpy/OpenCV/Matplotlib：图片数组、画框、类别统计图。
- PyTorch：Tensor、图片维度 `H,W,C -> C,H,W`、Dataset、DataLoader、`nn.Module`、loss、optimizer、训练循环。
- 视觉基础：分类、检测、bbox、IoU、NMS、mAP 的用途。
- BEV 预热：camera-only BEV、LiDAR BEV、BEV segmentation、3D detection、occupancy 的任务差异。

任务：

- 完成 `exercises/week01_python_basics.py`、`exercises/week02_annotation_stats.py` 和第三周 PyTorch 预演脚本。
- 写出一个最小 PyTorch 分类训练脚本，能打印 loss；第 4 周将其整理为带实验记录的正式训练闭环，并尽量保存 loss 曲线。
- 扫描 8-10 篇 BEV/3D 感知候选，粗读保留 5 篇，更新 `notes/bev_paper_candidates.md`。
- 建立 `notes/bev_idea_matrix.md`，记录候选论文的问题、方法、局限、可复用点和可能 idea；第 4 周末至少形成初版。
- 初步筛出 2 个可复现 baseline 候选：1 个首选、1 个备用。

验收：

- 能解释 Tensor、Dataset、DataLoader、batch size 和训练循环四步。
- 能把 JSON 标注转成模型可用的数据结构雏形。
- 能说明 BEV 感知常见输入、输出和任务。

## 第 2 个月：视觉 demo、自动驾驶数据和 baseline 确定

目标：承接第 4 周的训练闭环、候选表、idea 矩阵和 baseline 初筛，从“学基础”切换到“为论文选任务和跑 baseline”。

学习内容：

- CNN、2D 检测或语义分割 demo，只学够跑通和看结果。
- 自动驾驶数据集：优先了解 nuScenes，其次 KITTI；先看样例和可视化，不急着全量训练。
- 坐标系基础：相机坐标、车辆坐标、BEV 平面、投影概念。
- 评价指标：IoU、mAP、mIoU、NDS 先理解用途，不追求公式推导。

任务：

- 跑通一个 CNN、YOLO、torchvision detection 或语义分割 demo，并保存交通场景可视化结果和失败/不确定案例。
- 跑通一个自动驾驶数据样例读取或官方可视化；如果数据下载受限，至少完成 demo 数据或 README 级别的数据结构记录。
- 累计完成 10-12 篇候选论文/项目记录，其中至少 5 个是 BEV 或 3D 感知相关。
- 完成 3 篇累计精读笔记：LSS、BEVFormer/首选 baseline、idea 相关论文。
- 确定论文任务，优先从以下三类选一个：
  - BEV segmentation / map segmentation。
  - camera-only BEV 3D detection。
  - BEV 鲁棒性、域适应或失败案例分析。
- 开始配置首选 BEV baseline，并设定备用路线；如果首选路线连续 2 天无实质进展，切换备用路线。

验收：

- 有 1 个可运行的视觉 demo 和至少 5 张可视化结果。
- 有 1 个自动驾驶数据读取、可视化或数据结构记录。
- 有首选 BEV baseline、备用 baseline、环境卡点和预计实验路径。
- 有初版论文题目和问题定义。
- 有 1 个主线 idea 和 1 个备用 idea，且每个 idea 至少有 2-3 篇论文或明确失败案例支撑。

## 第 3 个月：baseline 复现、小改进和论文初稿

目标：固定一个 baseline，完成可重复的小规模实验、一个可控改进和论文初稿。

推荐选择：

- 如果 GPU/环境顺利：优先尝试 LSS、BEVDet、BEVFormer 或轻量 BEV segmentation 的可复现实现。
- 如果环境复杂：先做官方 demo/小规模验证，再围绕鲁棒性、数据增强、失败案例分析做可控实验。
- 如果 BEV baseline 一直卡住：转向 2D 检测/分割或 BEV 数据可视化上的鲁棒性分析，不把 3 个月全部耗在环境上。

任务：

- 完成 baseline 的数据准备、环境配置、demo 推理或小规模验证；如果 2026-07-12 前仍没有 demo/推理/验证结果，切换备用路线。
- 记录训练/推理命令、配置文件、指标、日志、可视化结果。
- 实现一个轻量改进或实验变量，例如：
  - 遮挡、夜间、雨雾、小目标的数据增强。
  - loss reweighting 或 hard case mining。
  - 道路区域 mask、车道结构或复杂路口先验。
  - 轻量 backbone / BEV encoder 替换。
- 完成至少 3 组实验或分析：baseline、改进方法、一个消融版本或场景分组对比。
- 补读 4-6 篇相关工作，完成 `notes/related_work_groups.md` 和 `notes/final_idea_evidence.md`。
- 写论文初稿：摘要、引言、相关工作、方法、实验设置、初步结果。

验收：

- 有一套可重复运行的 baseline 或可解释的 fallback 实验流程。
- 有至少 10 张可视化结果图。
- 有主实验表、消融表或场景分组结果。
- 有完整论文初稿的主体框架。
- 有 5 篇左右精读/重点阅读支撑最终 idea，15 篇左右候选/相关论文记录支撑 related work。

## 3 个月路线的关键取舍

- 基础只学到能支撑任务，不系统学习所有深度学习内容。
- 论文阅读服务于 baseline 选择、idea 形成、实验设计和写作；不追求数量堆叠，但创新点必须有文献证据链。
- 第 2 个月必须开始 baseline 环境评估，不能等到最后一个月。
- 第 3 个月只固定一个主 baseline 和一个备用路线，不频繁换框架。
- Occupancy 不作为第一篇论文默认主线，除非第 2 个月已经顺利跑通相关代码。

## 风险控制

- 如果 2026-06-21 前还没有明确 baseline 候选，立刻降低目标到轻量 BEV segmentation、2D 检测鲁棒性或数据可视化分析。
- 如果 2026-07-12 前 BEV baseline 还没有 demo/推理结果，切换备用 baseline，不继续无限排环境。
- 如果创新点不明显，优先把场景划分、失败案例、消融和可视化做扎实。
- 如果训练成本过高，优先使用预训练权重、小数据验证、推理分析和可控变量实验。

## 最推荐的第一篇论文路线

题目方向：

- 面向复杂交通场景的 camera-only BEV 感知鲁棒性研究。

技术路线：

- 选择一个可复现 BEV baseline。
- 按交通场景划分困难样本：遮挡、小目标、远距离、复杂路口、夜间或雨雾。
- 设计一个轻量改进：数据增强、loss reweighting、道路区域先验或困难样本训练策略。
- 用主实验、消融实验、场景分组实验证明有效。

这个方向比直接做大模型或端到端驾驶更适合第一篇论文，也更容易发挥交通工程背景。
