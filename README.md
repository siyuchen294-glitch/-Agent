# LiquidBridge Agent

液桥拉伸断裂实验自动化分析框架 —— 基于多 Agent 协作的流体力学实验数据处理流水线。

## 项目结构

```
LiquidBridge_Agent/
├── main.py              # 主入口，串联 Vision → Reasoning → Data 工作流
├── vision_agent.py       # 视觉感知模块：自适应 CLAHE + Otsu 自动阈值
├── requirements.txt      # Python 依赖
├── output/               # 分析报告输出目录
└── README.md
```

## 工作流

```
实验帧图像 → [Vision Agent] → 结构化几何数据
                              ↓
                       [Reasoning Agent] → 断裂临界判断
                              ↓
                        [Data Agent] → JSON 实验报告
```

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 演示模式（无真实图像）

```bash
python main.py
```

使用模拟的液桥变细序列数据，验证流水线逻辑。

### 真实模式

```bash
python main.py frame_001.jpg frame_002.jpg frame_003.jpg
```

传入实际实验照片路径，自动完成边缘提取、直径计算和断裂预判。

## 依赖

- Python 3.9+
- OpenCV (`opencv-python`)
- NumPy
- Matplotlib
