"""
LiquidBridge Agent —— 液桥拉伸断裂实验自动化分析
串联 视觉感知 → 推理分析 → 数据沉淀 三个 Agent 的完整工作流。
"""

import json
import os
import sys
from pathlib import Path

from vision_agent import VisionAgent

# 断裂临界阈值（像素），可根据实际标定调整
CRITICAL_DIAMETER_PX = 125

# 输出目录
OUTPUT_DIR = Path(__file__).parent / "output"


def run_analysis(frame_paths: list[str], critical_threshold: int = CRITICAL_DIAMETER_PX):
    """
    对一组连续帧执行完整分析流水线。

    Args:
        frame_paths: 实验帧图像路径列表
        critical_threshold: 断裂临界直径阈值 (px)
    """
    vision = VisionAgent()
    experiment_data = []

    # === Phase 1: 视觉感知 ===
    print("\n[Vision Agent] 开始处理连续帧...")
    for frame in frame_paths:
        data, msg = vision.process_frame(frame)
        if data is None:
            print(f"  [跳过] {frame}: {msg}")
            continue
        experiment_data.append(data["diameter_px"])
        print(f"  {Path(frame).name} → 液桥直径: {data['diameter_px']} px")

    if not experiment_data:
        print("[Vision Agent] 无有效数据，终止分析。")
        return

    # === Phase 2: 推理分析 ===
    print("\n[Reasoning Agent] 分析时间序列数据...")
    min_diameter = min(experiment_data)
    max_diameter = max(experiment_data)
    avg_diameter = sum(experiment_data) / len(experiment_data)

    print(f"  最大直径: {max_diameter} px")
    print(f"  最小直径: {min_diameter} px")
    print(f"  平均直径: {avg_diameter:.1f} px")

    warning = False
    if min_diameter < critical_threshold:
        print(f"  ⚠️ 检测到液桥直径 ({min_diameter} px) 低于临界阈值 ({critical_threshold} px)")
        print("  ⚠️ 液桥即将达到断裂临界点！")
        warning = True

    # === Phase 3: 数据沉淀 ===
    print("\n[Data Agent] 生成实验报告...")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    report = {
        "experiment": "液桥拉伸断裂分析",
        "frame_count": len(frame_paths),
        "valid_frames": len(experiment_data),
        "max_diameter_px": max_diameter,
        "min_diameter_px": min_diameter,
        "avg_diameter_px": round(avg_diameter, 1),
        "critical_threshold_px": critical_threshold,
        "breakdown_warning": warning,
        "per_frame_data": experiment_data,
    }

    report_path = OUTPUT_DIR / "report.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"  报告已保存: {report_path.resolve()}")
    print("\n✅ 单次实验数据处理闭环完成。")
    return report


def demo():
    """无真实图片时的模拟演示。"""
    print("🚀 初始化流体力学实验数据自动化分析 Agent...")
    print("（演示模式：使用模拟数据）\n")

    vision = VisionAgent()
    simulated_frames = ["frame_001.jpg", "frame_002.jpg", "frame_003.jpg"]
    experiment_data = []

    print("[Vision Agent] 开始工作，处理连续帧...")
    for i, frame in enumerate(simulated_frames):
        diameter = 150 - i * 15  # 模拟液桥逐渐变细
        experiment_data.append(diameter)
        print(f"  {frame} → 当前液桥直径: {diameter} px")

    print("\n[Reasoning Agent] 接收时间序列数据，计算物理状态...")
    min_diameter = min(experiment_data)
    print(f"  识别到最小直径: {min_diameter} px")
    if min_diameter < CRITICAL_DIAMETER_PX:
        print(f"  ⚠️ 警告：检测到液桥即将达到断裂临界点！")

    print("\n[Data Agent] 生成实验报告...")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    report_path = OUTPUT_DIR / "report.json"
    report = {"demo": True, "diameters": experiment_data, "min": min_diameter}
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"  报告已保存: {report_path.resolve()}")
    print("\n✅ 单次实验数据处理闭环完成。")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        # 真实模式：传入图像路径
        frame_paths = sys.argv[1:]
        run_analysis(frame_paths)
    else:
        # 无参数时进入演示模式
        demo()
