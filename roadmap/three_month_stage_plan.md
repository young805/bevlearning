# 3 个月三阶段具体任务计划

目标：用 3 个月形成一篇 BEV 感知方向的论文初稿或完整阶段性论文材料。每个月作为一个阶段：第 1 阶段建立最小研究闭环，第 2 阶段确定 baseline 和 idea，第 3 阶段完成实验和写作。

默认投入：每周 20-30 小时。代码和文献阅读并行推进，文献阅读不是附属任务，而是支撑 baseline 选择、idea 形成、实验设计和论文写作的证据来源。

## 当前进度基线

截至 2026-05-27：

- 已完成 Python 基础、JSON/CSV 标注处理、bbox 面积、最大 bbox、IoU。
- 已完成 LSS 和 BEVFormer 粗读，并下载 PDF 到 `papers/`。
- 已完成 Numpy/OpenCV 可视化预演：白图生成、bbox 绘制、从 JSON 读取标注并画框。
- 已开始 PyTorch/Tensor 学习，`exercises/week03_tensor_basics.py` 已包含 tensor 创建、shape/dtype/device、基础运算、图片维度转换和 batch shape。
- 已完成 Dataset/DataLoader 假数据预演，`exercises/week03_dataset_dataloader_preview.py` 已能用假图片和假标签读取一个 batch。
- 后续第 1 阶段剩余任务应直接进入 JSON 标注 Dataset 化、最小训练循环和论文候选扩展，不再停留在纯基础概念。

## 阶段 1：基础闭环 + 文献粗读池（2026-05-11 至 2026-06-07）

阶段目标：

- 具备运行 PyTorch 小脚本、读标注、做图像 tensor 处理、写 Dataset/DataLoader、跑最小训练循环的能力。
- 建立 BEV 文献候选池，明确哪些任务、数据集和 baseline 值得继续。
- 形成 2-3 个初步 idea 方向，但不急着定最终创新点。

代码任务：

- 完成并整理：
  - `exercises/week01_python_basics.py`
  - `exercises/week02_annotation_stats.py`
  - `exercises/week03_tensor_basics.py`
  - `exercises/week03_dataset_dataloader_preview.py`
  - `exercises/week03_annotation_dataset_preview.py`
  - `exercises/week04_minimal_training_loop.py`
- 在第 3 周完成图片 tensor 处理：`H,W,C -> C,H,W`，像素 `0-255 -> 0-1`。
- 在第 3 周完成 Dataset/DataLoader 预演：假图片 + 假标签、JSON 标注 + 假图片 tensor。
- 在第 4 周完成最小训练循环：Dataset -> DataLoader -> model -> loss -> backward -> optimizer step。
- 保存至少 1 个 loss 打印记录；如果 Matplotlib 已熟悉，保存 `outputs/week04_loss_curve.png`。

文献阅读任务：

- 候选扫描：累计扫描 8-10 篇 BEV/3D 感知论文或项目，每篇 10-20 分钟。
- 粗读：保留 5 篇候选做粗读，每篇 30-60 分钟。
- 精读：完成 1 篇核心论文精读，优先 LSS。
- 必读/优先：
  - LSS：精读方法图、Lift/Splat/Shoot、输入输出、nuScenes、代码复现难点。
  - BEVFormer：粗读到框架层面，重点 BEV query、spatial cross-attention、temporal self-attention。
- 候选可选方向：
  - BEVDet / BEVDepth / BEVFusion / BEVSegmentation / Simple-BEV 类项目。
  - 轻量 camera-only BEV segmentation 或 map segmentation 项目。

文献产出：

- 更新 `notes/bev_paper_candidates.md`，每篇至少包含：任务、输入、输出、数据集、代码、预训练权重、复现难度、主要卡点。
- 新建或更新 `notes/bev_idea_matrix.md`，列出：
  - 论文/项目
  - 解决的问题
  - 核心方法
  - 数据集
  - 局限或失败场景
  - 可复用模块
  - 可能 idea
  - 需要的实验
  - 风险
- 阶段末必须有 2-3 个初步 idea，例如：
  - 面向遮挡/小目标的鲁棒训练。
  - 引入道路区域或车道结构先验。
  - 简化 BEV encoder 或做轻量化对比。
  - 针对夜间/雨雾/复杂路口做场景分组分析。

阶段 1 验收：

- 能解释 Tensor、Dataset、DataLoader、batch size 和训练循环四步。
- 能把 JSON 标注转换成模型数据结构雏形。
- 有 5 篇候选论文/项目粗读记录。
- 有 1 篇 LSS 精读笔记。
- 有 2-3 个由文献支撑的初步 idea，而不是凭空想法。

### 阶段 1 周执行拆分

#### 第 1 周：2026-05-11 至 2026-05-17，Python 基础和学习环境

代码任务：

- 完成 `exercises/week01_python_basics.py`。
- 练习 `list`、`dict`、`for`、`function`。
- 新增 `bus`、`truck`、`motorcycle` 三类并保存 CSV。

文献任务：

- 只做方向预热，不做重阅读。
- 明确 BEV、3D detection、segmentation、occupancy 这些词的大概含义。

产出：

- `traffic_class_counts_week01.csv` 或同类统计输出。
- 学会运行 Python 脚本和找到输出文件。

验收：

- 能解释列表、字典、循环、函数。
- 能独立运行脚本。

#### 第 2 周：2026-05-18 至 2026-05-24，JSON 标注、bbox、IoU 和入门论文粗读

代码任务：

- 完成 `exercises/week02_annotation_stats.py`。
- 扩展 `sample_annotations_week02.json`。
- 统计类别数量、平均 bbox 面积、最大 bbox 面积。
- 手写 IoU 函数。
- 完成 OpenCV bbox 绘制和 Matplotlib 类别统计图。

文献任务：

- 粗读 LSS 和 BEVFormer。
- 每篇记录：任务、输入、输出、数据集、代码、复现难度。

产出：

- `notes/bev_paper_candidates.md` 至少包含 LSS、BEVFormer。
- `outputs/week03_class_counts.png` 或同类类别统计图。
- bbox 可视化结果图。

验收：

- 能解释 bbox、面积、IoU。
- 能用 3-5 句话说清 LSS 和 BEVFormer 分别在做什么。

#### 第 3 周：2026-05-25 至 2026-05-31，Tensor、图片维度和 Dataset/DataLoader 预演

代码任务：

- 完成 `exercises/week03_tensor_basics.py`。
- 完成 `H,W,C -> C,H,W` 和像素 `0-255 -> 0-1`。
- 新建 `exercises/week03_dataset_dataloader_preview.py`：假图片 + 假标签。
- 新建 `exercises/week03_annotation_dataset_preview.py`：JSON 标注 + 假图片 tensor。
- 如果前三项已完成，提前做一个最小训练循环预演：Dataset -> DataLoader -> `nn.Flatten()` -> `nn.Linear()` -> loss。

当前完成项（截至 2026-05-27 晚）：

- `exercises/week03_tensor_basics.py` 已完成 Tensor 基础、图片维度转换和 batch shape。
- `exercises/week03_dataset_dataloader_preview.py` 已完成 Dataset/DataLoader 假数据预演。

第 3 周剩余安排：

- 2026-05-28：完成 `exercises/week03_annotation_dataset_preview.py`。读取 `sample_annotations_week02.json`，为每张记录生成假图片 tensor，同时返回目标数量、类别列表和 bbox tensor。重点把真实 JSON 标注接进 Dataset，不训练模型。
- 2026-05-29：提前预演最小训练循环。新建 `exercises/week03_minimal_training_preview.py`，用假图片和类别标签跑通 `DataLoader -> model -> loss -> backward -> optimizer.step()`，训练 1-2 个 epoch，只打印 loss。
- 2026-05-30：整理第三周脚本，确保 `week03_tensor_basics.py`、`week03_dataset_dataloader_preview.py`、`week03_annotation_dataset_preview.py`、`week03_minimal_training_preview.py` 都能独立运行。
- 2026-05-31：周日自动学习日志总结。只复盘本周代码、报错、概念和下周调整，不继续新增概念。

文献任务：

- 2026-05-28：回顾 LSS 方法图，只关注输入图片、Lift、Splat、Shoot、BEV 输出分别对应什么；用 5-8 句话补到 `notes/bev_paper_candidates.md`。
- 2026-05-29：回顾 BEVFormer 方法图，只关注多相机输入、BEV query、spatial cross-attention、temporal self-attention 和输出任务；用 5-8 句话补到 `notes/bev_paper_candidates.md`。
- 2026-05-30：扫描 2-3 个候选项目或论文 README，例如 BEVDet、BEVDepth、Simple-BEV、BEV segmentation 项目。每个只看 15-20 分钟，记录任务、输入、输出、数据集、是否有代码/权重、复现卡点。
- 2026-05-31：周日自动学习日志总结时，同步总结本周论文阅读进度；如果候选表没有补齐，至少保证 LSS、BEVFormer 和 1 个新增候选有记录。

产出：

- 三个第三周脚本都能运行。
- `notes/bev_paper_candidates.md` 增加 2-3 个候选。
- LSS 和 BEVFormer 的方法图回顾各有 5-8 句话，能和本周 Tensor/Dataset 学习联系起来。

验收：

- 能解释 Tensor、shape、dtype、batch size。
- 能解释 Dataset 是取一条数据，DataLoader 是打包 batch。
- 能解释 `H,W,C` 和 `C,H,W`。
- 能说出 LSS 和 BEVFormer 的输入、输出，以及它们为什么都需要把图像信息组织成 BEV 表征。

#### 第 4 周：2026-06-01 至 2026-06-07，阶段 1 收尾：训练闭环、LSS 精读和 idea 初筛

前提：第 3 周脚本已经在本机运行成功，因此本周不再把“修 Python 环境”作为主任务。第 4 周要把预演代码升级成可记录的小实验，并完成阶段 1 的文献与 idea 产出。

##### 2026-06-01：训练闭环骨架 + 训练机制实验

代码任务：

- 新建 `exercises/week04_minimal_training_loop.py`，把第 3 周最小训练预演升级成正式版本。
- 固定随机种子，构造假图像分类数据。
- 按清晰区块组织：Dataset、DataLoader、model、loss、optimizer、training loop。
- 训练 3 个 epoch，打印每个 epoch 的平均 loss。
- 新建 `notes/week04_training_loop_notes.md`，先记录 batch size、epoch、learning rate、loss 和运行命令。
- 补充 `exercises/week04_training_mechanics.py`，用可学习的合成图像数据观察梯度、参数更新、learning rate 和 batch size 的作用。
- 保存 `outputs/week04_training_mechanics_results.csv`，对比正常训练、不执行 `optimizer.step()`、不同 learning rate、不同 batch size 的结果。

验收：

- 脚本能独立运行，loss 每轮打印。
- 能说明当前假数据分类任务的输入、标签、模型输出维度。
- 能解释 `loss.backward()` 和 `optimizer.step()` 的区别。
- 能说明 learning rate 和 batch size 各自影响训练的哪个环节。

##### 2026-06-02：训练循环完善 + loss 曲线

代码任务：

- 在 `exercises/week04_minimal_training_loop.py` 中保存每个 epoch 的平均 loss。
- 用 Matplotlib 保存 `outputs/week04_loss_curve.png`。
- 清理训练循环：每个 batch 只保留一次 `optimizer.zero_grad()`，顺序为 forward -> loss -> zero_grad -> backward -> step。
- 在 `notes/week04_training_loop_notes.md` 写 8-10 行解释：forward、loss、zero_grad、backward、optimizer step、epoch、batch size。

验收：

- 有 loss 曲线图片或明确记录无法画图的原因。
- 能解释一轮训练如何从输入走到参数更新。

##### 2026-06-03：小实验对比：batch size 和 learning rate

代码任务：

- 做两组轻量对比：batch size 2 vs 4，learning rate 0.01 vs 0.001。
- 不追求模型效果，只观察 batch 数量、loss 变化和训练稳定性。
- 把对比结果写入 `notes/week04_training_loop_notes.md`，用小表格记录配置和观察。

验收：

- 能说明 batch size 改变后每个 epoch 的 batch 数为什么变化。
- 能初步说明 learning rate 过大或过小时 loss 变化可能有什么不同。

##### 2026-06-04：LSS 精读第一轮：方法图和核心流程

文献任务：

- 精读 LSS 方法图，重点回答：输入是什么，Lift 做什么，Splat 做什么，Shoot 做什么，输出是什么。
- 在 `notes/bev_paper_candidates.md` 中补齐 LSS：任务、输入、输出、数据集、代码/权重、复现难度、主要卡点。
- 在 `notes/week04_lss_deep_read.md` 写一个简单文字流程图：image encoder -> depth/frustum -> lift -> splat -> BEV -> shoot。

验收：

- 能用自己的话说明图像特征如何组织成 BEV。
- 能说清 LSS 和第 3-4 周 Dataset/训练循环学习之间的关系：数据如何进入模型、模型输出如何对应任务。

##### 2026-06-05：BEVFormer 回顾 + 候选 baseline 扫描

文献任务：

- 回顾 BEVFormer：BEV query、spatial cross-attention、temporal self-attention、输入输出任务。
- 扫描 3 个候选项目，优先 BEVDet、BEVDepth、Simple-BEV 或轻量 BEV segmentation 项目。
- 每个候选只记录：任务、输入、输出、数据集、是否有代码/权重、复现难度、保留或放弃理由。
- 更新 `notes/bev_paper_candidates.md`，累计至少 5 条候选记录。

验收：

- 候选表至少包含 LSS、BEVFormer 和 3 个新增候选。
- 能初步说出哪些候选更适合作为第 2 阶段 baseline。

##### 2026-06-06：idea 矩阵初版 + baseline 初筛

文献和研究任务：

- 新建 `notes/bev_idea_matrix.md`。
- 写 3 个候选 idea：
  - 复杂路口/遮挡场景鲁棒性。
  - 小目标或远距离目标增强。
  - 轻量化 BEV 或 BEV segmentation fallback。
- 每个 idea 必须记录：支撑论文、现有不足、可复用模块、需要实验、最大风险。
- 初筛 2 个 baseline：首选 1 个、备选 1 个，并说明选择理由。

验收：

- 至少 2 个 idea 有明确文献依据或明确失败场景支撑。
- 有首选 baseline 候选和备用 baseline 候选，不要求最终定稿。

##### 2026-06-07：阶段 1 收尾总结 + Week 05 准备

收尾任务：

- 更新 `notes/week04_study_log.md`。
- 整理阶段 1 已完成清单：Python、JSON、bbox、IoU、OpenCV 可视化、Tensor、Dataset/DataLoader、最小训练循环。
- 整理阶段 1 未完成或薄弱清单：论文候选数量、LSS 精读深度、idea 矩阵、baseline 选择。
- 为第 5 周确定视觉 demo 路线：简单 CNN、torchvision detection 或 YOLO 三选一。

验收：

- 第 4 周至少有：`exercises/week04_minimal_training_loop.py`、`outputs/week04_loss_curve.png` 或 loss 记录、`notes/week04_training_loop_notes.md`、`notes/week04_lss_deep_read.md`、更新后的 `notes/bev_paper_candidates.md`、`notes/bev_idea_matrix.md` 初版。
- 能说明训练循环四步：forward、loss、backward、optimizer step。
- 能说明 LSS 为什么要把图像特征变成 BEV。
- 初步 idea 有文献依据，不是空想。

## 阶段 2：视觉 demo + 数据样例 + baseline 定稿（2026-06-08 至 2026-07-05）

阶段 2 的输入来自第 4 周：已经有最小训练闭环、LSS 精读初稿、至少 5 条候选记录、`notes/bev_idea_matrix.md` 初版和首选/备用 baseline 初筛。阶段 2 不再重复基础训练循环，而是把能力迁移到真实视觉 demo、自动驾驶数据结构和 BEV baseline 决策。

阶段目标：

- 跑通一个视觉 demo，并建立可视化、失败案例和结果记录习惯。
- 跑通或清楚记录一个自动驾驶数据样例读取/可视化流程。
- 把第 4 周的 baseline 初筛推进为首选 baseline + 备用 baseline 的明确选择。
- 把 idea 矩阵从候选想法收敛为 1 个主线 idea + 1 个备用 idea，并写出问题定义。

阶段 2 验收：

- 有一个能运行的视觉 demo 或 2D 感知 demo，至少 5 张结果图。
- 有一个自动驾驶数据样例读取或可视化记录。
- `notes/bev_paper_candidates.md` 累计 10-12 条候选记录。
- 累计 3 篇精读/重点笔记：LSS、BEVFormer/首选 baseline、idea 相关论文。
- `notes/baseline_selection.md` 和 `notes/problem_definition.md` 完成。
- 固定首选 baseline、备用 baseline、主线 idea 和备用 idea。

### 阶段 2 周执行拆分

#### 第 5 周：2026-06-08 至 2026-06-14，视觉 demo 与失败案例记录

前提：第 4 周日已经三选一确定视觉 demo 路线。若没有确定，2026-06-08 上午必须先定：简单 CNN、torchvision detection、YOLO 或语义分割，优先选择最容易跑通且能保存可视化结果的路线。

代码任务：

- 新建 `exercises/week05_cnn_or_detection_demo.py`。
- 如果选择 CNN：补最小 `Conv2d`、feature map、pooling、stride、padding 概念块，再做小图像分类 demo。
- 如果选择 detection/segmentation：优先使用预训练模型或示例权重，先跑推理和可视化，不追求训练。
- 保存至少 5 张可视化结果到 `outputs/week05_demo/`。
- 新建 `notes/week05_demo_observations.md`，记录每张结果图的输入、输出、正确点、失败点或不确定点。

文献任务：

- 精读 BEVFormer 或首选 baseline 的框架部分，重点记录输入、输出、核心模块、数据集、代码/权重和复现风险。
- 新增 2-3 条候选扫描，优先补 camera-only BEV baseline 或 BEV segmentation fallback。

产出：

- `exercises/week05_cnn_or_detection_demo.py`。
- `outputs/week05_demo/` 下至少 5 张结果图。
- `notes/week05_demo_observations.md`。
- `notes/bev_paper_candidates.md` 累计至少 7-8 条候选记录。

验收：

- 能解释本周 demo 的输入、模型输出和可视化含义。
- 能列出至少 3 类失败或不确定情况，例如小目标、遮挡、误检、漏检、光照差。

#### 第 6 周：2026-06-15 至 2026-06-21，自动驾驶数据样例和 baseline 候选比较

代码任务：

- 了解 nuScenes 或 KITTI 的最小数据结构：样本、图像、多相机、标注、坐标系、时间戳。
- 优先跑通一个官方样例、项目 demo 数据读取或轻量可视化；如果数据下载受限，使用 README、demo 数据或已有样例文件做结构记录。
- 新建 `notes/autodrive_dataset_sample.md`，记录数据目录、关键字段、输入输出、可视化方式和卡点。
- 对比 3 个候选 baseline，至少包含首选候选、备用候选和一个 fallback：环境、数据、权重、显存、复现难度、是否适合当前算力。

文献任务：

- 粗读 2-3 篇与候选 baseline 直接相关的论文或 README。
- 在 `notes/baseline_selection.md` 建立第一版比较表，不急着最终定稿，但必须有排序。

产出：

- `notes/autodrive_dataset_sample.md`。
- `notes/baseline_selection.md` 初版。
- 候选表累计 8-10 条。

验收：

- 能说明自动驾驶数据和普通图片分类数据的区别。
- 到 2026-06-21 晚，必须有首选 baseline 和备用 baseline 的候选排序；如果没有，立即降级到轻量 BEV segmentation、2D 检测鲁棒性或数据可视化分析。

#### 第 7 周：2026-06-22 至 2026-06-28，首选 baseline 配置和 idea 收敛

代码任务：

- 开始配置首选 baseline 环境，记录 Python、CUDA、PyTorch、依赖版本和安装命令。
- 下载或准备最小数据、预训练权重或 demo 数据。
- 目标不是完整训练，而是跑通 demo、推理、配置加载或最小数据流中的至少一项。
- 如果首选 baseline 连续 2 天没有实质进展，立即记录卡点并切到备用 baseline。

文献任务：

- 精读与主线 idea 直接相关的一篇论文，例如鲁棒性、域适应、数据增强、轻量化或交通先验。
- 更新 `notes/bev_idea_matrix.md` 第二版：每个 idea 都要对应支撑论文、现有不足、可复用模块、所需实验和风险。

产出：

- `notes/baseline_setup_log.md`。
- `notes/bev_idea_matrix.md` 第二版。
- 主线 idea 和备用 idea 初步确定。

验收：

- 能说出首选 baseline 的输入、输出、数据集、权重需求和复现卡点。
- 能说明主线 idea 为什么有文献依据，以及需要什么实验来证明。

#### 第 8 周：2026-06-29 至 2026-07-05，baseline 选择定稿和问题定义

代码任务：

- 跑通首选 baseline 的 demo、推理、小规模验证或备用流程中的至少一项。
- 保存运行命令、日志、配置文件路径和结果图。
- 整理至少 5 个失败或不确定案例，优先围绕主线 idea 相关场景：遮挡、小目标、远距离、复杂路口、夜间/雨雾。

文献任务：

- 完成 `notes/baseline_selection.md`，明确首选 baseline、备用 baseline、放弃其他候选的原因。
- 完成 `notes/problem_definition.md`，写清研究任务、目标场景、当前方法不足、初步改进方向和评价指标。
- 候选记录累计达到 10-12 条，精读/重点笔记累计达到 3 篇。

产出：

- `notes/baseline_selection.md` 定稿。
- `notes/problem_definition.md` 初版。
- baseline demo/推理/验证记录。

验收：

- 固定首选 baseline 和备用 baseline。
- 固定 1 个主线 idea 和 1 个备用 idea。
- 明确第 3 阶段要做的 baseline、改进变量、消融和可视化。

## 阶段 3：baseline 复现 + 可控改进 + 论文初稿（2026-07-06 至 2026-08-02）

阶段 3 的输入来自第 8 周：baseline 已经定稿，问题定义和主线 idea 已经明确。阶段 3 不再大范围换方向，除非到 2026-07-12 仍没有 demo/推理/验证结果，此时必须切换备用路线。

阶段目标：

- 固定一个 baseline，完成可重复的 demo/推理/小规模验证流程。
- 基于主线 idea 实现一个轻量改进或可控实验变量。
- 完成主实验、消融或场景分组、失败案例可视化和论文主体初稿。

阶段 3 验收：

- 有可重复运行的 baseline 或清楚的 fallback 实验流程。
- 有至少 10 张可视化结果图。
- 有主实验表、消融表或场景分组结果。
- 有 `notes/related_work_groups.md` 和 `notes/final_idea_evidence.md`。
- 有论文主体初稿。

### 阶段 3 周执行拆分

#### 第 9 周：2026-07-06 至 2026-07-12，baseline 固定和可重复流程

代码任务：

- 固定主 baseline，不再频繁换框架。
- 整理环境、数据、权重、配置和运行命令。
- 跑通 demo、推理、小规模验证或备用实验流程。
- 保存至少 5 张结果图，并建立结果索引。

文献任务：

- 读当前 baseline 的实验设置、指标和消融部分。
- 整理 2-3 个最接近方法的差异，为后续相关工作和方法对比做准备。

产出：

- `notes/baseline_reproduction_plan.md`。
- `notes/experiment_log_week09.md`。
- baseline 可重复运行命令和 5 张结果图。

验收：

- 其他人按记录能复现你的 baseline 流程。
- 能说明 baseline 的输入、输出、loss、指标和主要配置。
- 如果 2026-07-12 前仍没有 demo/推理/验证结果，切换备用 baseline 或 fallback 实验路线。

#### 第 10 周：2026-07-13 至 2026-07-19，轻量改进和初步对比

代码任务：

- 实现一个轻量改进或实验变量，只选一个，不同时做多条线：
  - 遮挡/小目标/夜间/雨雾数据增强。
  - loss reweighting 或 hard case mining。
  - 道路区域 mask、车道结构或复杂路口先验。
  - 轻量 backbone / BEV encoder 替换。
  - 场景分组评价与失败案例分析。
- 跑 baseline vs 改进方法的初步对比。
- 记录指标、日志和可视化差异。

文献任务：

- 精读 1 篇与最终 idea 直接相关的论文。
- 更新 `notes/final_idea_evidence.md`：现有方法不足、你的改进点、需要证明的实验、风险和 fallback。

产出：

- 改进代码或配置。
- 初步对比结果。
- `notes/final_idea_evidence.md` 初版。

验收：

- 有 baseline 和改进方法的初步结果。
- 能解释改进点和文献证据之间的关系。

#### 第 11 周：2026-07-20 至 2026-07-26，消融、场景分组和相关工作

代码任务：

- 完成一个消融版本或场景分组实验。
- 按遮挡、小目标、远距离、复杂路口、夜间/雨雾中至少 2 类整理结果。
- 保存累计至少 10 张可视化结果。
- 整理失败案例：每个案例写清输入、模型输出、错误类型、可能原因。

文献任务：

- 补读 4-6 篇相关工作，服务于引言和相关工作。
- 完成 `notes/related_work_groups.md`，至少包含 baseline 类、鲁棒性/域适应类、交通先验类、轻量化/效率类。
- 梳理同类论文如何做消融、指标、可视化和失败案例。

产出：

- 消融表或场景分组结果。
- `notes/related_work_groups.md`。
- 失败案例分析。

验收：

- 有主实验、消融或场景分组的雏形。
- 能说明你的方法在哪类场景有效、在哪类场景无效或风险较高。

#### 第 12 周：2026-07-27 至 2026-08-02，论文主体初稿和补实验

代码任务：

- 补齐最关键的缺失实验或可视化。
- 整理最终命令、配置、结果路径和复现实验记录。
- 检查结果图、表格和失败案例是否能支撑论文主张。

文献任务：

- 完成 `notes/final_idea_evidence.md`。
- 将精读和相关工作分组转成论文相关工作段落。
- 检查每个创新点是否有文献或失败案例支撑。

写作任务：

- 完成论文主体初稿：
  - 摘要。
  - 引言。
  - 相关工作。
  - 方法。
  - 实验设置。
  - 初步结果。
- 同步整理下一轮补实验清单，不把不确定结果硬写成结论。

产出：

- 论文主体初稿。
- 最终实验记录。
- 最终结果图表清单。
- 下一步补实验列表。

验收：

- 有一份能给导师看的论文初稿。
- 有清楚的下一步补实验列表。
- 论文 idea、实验和文献证据链能对应起来。

## 三阶段文献阅读总量目标

- 候选扫描：约 18-24 篇论文或项目。
- 粗读记录：约 10-12 篇。
- 精读笔记：约 5 篇。
- 最终 idea 支撑：至少 2-3 篇直接相关论文 + baseline 实验或失败案例。

## 每周固定动作

- 周日自动总结学习日志。
- 每周至少更新一次 `notes/bev_paper_candidates.md` 或 `notes/bev_idea_matrix.md`。
- 每周至少记录 3 个报错、卡点或复现风险。
- 每周至少保留一个具体产出：脚本、图、表、论文笔记、idea 矩阵或实验日志。

## 不要做的事

- 不要只收藏论文不记录任务、方法、局限和复现风险。
- 不要没有文献支撑就定创新点。
- 不要为了读论文而中断代码闭环；文献阅读必须服务于 baseline、idea、实验或写作。
- 不要频繁更换 baseline；第 2 阶段末必须固定首选和备用路线。
