# Week 04 Training Loop Notes

日期：2026-06-01

## 运行记录

命令：

```powershell
python exercises/week04_minimal_training_loop.py
```

环境：

- Conda/env prompt: `bev_torch`
- 工作目录：`C:\Users\韩梓扬\Documents\New project 4`

## 当前脚本配置

- 脚本：`exercises/week04_minimal_training_loop.py`
- 随机种子：`torch.manual_seed(42)`
- 数据：20 张假图像，形状为 `3 x 224 x 224`
- 标签：3 类分类标签，取值范围为 `0-2`
- batch size：4
- epoch：3
- 模型：`nn.Flatten()` + `nn.Linear(3 * 224 * 224, 3)`
- loss：`nn.CrossEntropyLoss()`
- optimizer：`torch.optim.Adam(model.parameters(), lr=0.01)`

## Loss 输出

| Epoch | Average loss |
| --- | ---: |
| 1 | 383.1483 |
| 2 | 272.5197 |
| 3 | 118.1611 |

观察：

- loss 从 383.1483 降到 118.1611，说明脚本中的 forward、loss、backward 和 optimizer step 已经连通。
- 当前数据是随机假图像和随机标签，loss 下降只能说明训练循环能更新参数，不能说明模型学到了真实视觉规律。

## 今日验收解释

- 输入：每个 batch 是 4 张假图像，形状为 `[4, 3, 224, 224]`。
- 标签：每张图像对应一个类别编号，范围是 0、1、2。
- 模型输出：每张图像输出 3 个类别分数，所以 batch 输出形状应为 `[4, 3]`。
- loss 比较的是模型输出的类别分数和真实标签之间的差异。
- 训练循环顺序是：forward -> loss -> zero_grad -> backward -> optimizer step。

## 2026-06-01 补充学习任务：训练机制实验

原来的 `week04_minimal_training_loop.py` 和 `week03_minimal_training_preview.py` 学习增量较小，主要只是把预演脚本整理成正式脚本。今天补充一个机制实验脚本：

- 脚本：`exercises/week04_training_mechanics.py`
- 输出：`outputs/week04_training_mechanics_results.csv`

运行命令：

```powershell
python exercises/week04_training_mechanics.py
```

这个脚本要观察 4 件事：

- 正常训练时，loss 是否下降。
- 不执行 `optimizer.step()` 时，参数不更新，loss 应该很难真正下降。
- learning rate 从 `0.001` 到 `0.1` 时，loss 下降速度和稳定性有什么变化。
- batch size 从 `4` 到 `16` 时，每个 epoch 的 batch 数量如何变化。

重点理解：

- `loss.backward()` 负责计算梯度。
- `optimizer.step()` 负责用梯度更新参数。
- 有梯度但不 step，参数不会被更新。
- learning rate 控制每次参数更新的步子大小。
- batch size 控制每次用多少样本估计一次梯度。
