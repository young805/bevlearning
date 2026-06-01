# 数据集和开源项目清单

## 入门数据集

- MNIST / Fashion-MNIST：练 PyTorch 训练循环。
- CIFAR-10：练 CNN 分类。
- BDD100K：交通场景 2D 检测、分割、车道线等任务。
- Cityscapes：城市道路语义分割。

## 自动驾驶 3D 数据集

- KITTI：适合入门 3D 检测和点云可视化。
- nuScenes：多相机、多 LiDAR、Radar，适合 BEV 和融合感知。
- Waymo Open Dataset：大规模自动驾驶感知数据，任务丰富。
- Argoverse：城市道路、3D tracking、motion forecasting。

## 建议优先复现的项目类型

先从轻量项目开始，不要一开始挑战超大系统。

- 图像分类：PyTorch 官方 tutorial。
- 2D 检测：YOLO 系列官方或主流实现。
- 语义分割：MMSegmentation 示例。
- 3D 检测：OpenPCDet 示例。
- BEV 感知：选择有清晰 README、预训练权重和 demo 的项目。
- 多模态融合：确认数据下载、配置和 GPU 需求后再开始。

## 项目筛选标准

优先选择：

- README 清楚。
- 有预训练权重。
- issue 较活跃。
- 支持小规模 demo。
- 依赖版本明确。

谨慎选择：

- 多年未维护。
- 只能在特定 CUDA 版本运行。
- 没有数据准备说明。
- 训练资源要求远超自己的设备。
