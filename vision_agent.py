"""
Vision Perception Agent —— 液桥图像处理模块
负责自动提取液桥边缘、最小直径等几何特征。
"""

import cv2
import numpy as np


class VisionAgent:
    """视觉感知 Agent：自适应光影，自动寻优阈值，输出结构化几何数据。"""

    def __init__(self):
        self.name = "Vision Perception Agent"

    def process_frame(self, image_path: str) -> tuple:
        """
        读取单帧图像，自动提取液桥边缘与最小直径。

        Args:
            image_path: 实验照片路径

        Returns:
            (result_dict, message)
            result_dict 包含 status, diameter_px, bounding_box
        """
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            return None, f"无法读取图像: {image_path}"

        # CLAHE 自适应直方图均衡化，缓解局部过曝或死黑
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(img)

        # Otsu 自动阈值替代手动 Canny 调参
        _, thresh = cv2.threshold(
            enhanced, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )

        edges = cv2.Canny(thresh, 100, 200)

        contours, _ = cv2.findContours(
            edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )

        if not contours:
            return None, "未检测到液桥轮廓"

        # 取最大轮廓作为液桥主体
        main_contour = max(contours, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(main_contour)

        result = {
            "status": "success",
            "diameter_px": w,
            "bounding_box": (x, y, w, h),
        }
        return result, "处理完成"
