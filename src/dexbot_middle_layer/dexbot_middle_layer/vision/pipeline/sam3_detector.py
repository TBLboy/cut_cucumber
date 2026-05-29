"""
SAM3 Detector - 真实模型实现
============================

使用 transformers 库的 Sam3Model + Sam3Processor 进行文本提示分割。
模型从本地路径加载，不从网络下载。

Author: Dexrob Team
Date: 2026-02
"""

import os
import numpy as np
import logging
import time

logger = logging.getLogger(__name__)


class SAM3Detector:
    """
    SAM3 (Segment Anything Model 3) 检测器。

    使用 transformers 库加载本地 SAM3 模型，支持文本提示分割。
    自动检测 GPU 可用性，优先使用 CUDA 推理。
    """

    def __init__(self, model_path=None):
        """
        初始化 SAM3 检测器。

        Args:
            model_path (str): 本地模型目录路径，如 /home/tbl/Project/models/sam3/
        """
        self.model_path = model_path
        self.is_initialized = False
        self.model = None
        self.processor = None
        self.device = None

        if not model_path:
            logger.error('未提供 model_path，SAM3Detector 初始化失败')
            return

        model_path = self._resolve_model_dir(model_path)
        self.model_path = model_path

        try:
            import torch
            from transformers import Sam3Model, Sam3Processor

            # 选择推理设备
            if torch.cuda.is_available():
                self.device = 'cuda'
                logger.info(f'使用 GPU 推理: {torch.cuda.get_device_name(0)}')
            else:
                self.device = 'cpu'
                logger.warning('未检测到 GPU，fallback 到 CPU 推理，速度会较慢')

            # 从本地路径加载模型和处理器
            logger.info(f'正在从本地路径加载 SAM3 模型: {model_path}')
            t0 = time.time()
            self.processor = Sam3Processor.from_pretrained(model_path, local_files_only=True)
            self.model = Sam3Model.from_pretrained(model_path, local_files_only=True).to(self.device)
            self.model.eval()
            elapsed = time.time() - t0
            logger.info(f'SAM3 模型加载完成，耗时 {elapsed:.1f}s，设备: {self.device}')

            self.is_initialized = True

        except ImportError as e:
            msg = str(e)
            logger.error(f'缺少依赖或版本不兼容，无法加载 SAM3（与 model_path 无关）: {e}')
            if 'Resampling' in msg or 'PIL' in msg:
                logger.error(
                    '当前 Pillow 过旧，transformers 无法加载视觉模块；请执行: '
                    'pip install -U "Pillow>=9.1.0"'
                )
            elif 'Sam3Model' in msg or 'Could not import module' in msg:
                logger.error(
                    '若已安装 transformers/torch，仍报 Sam3Model：请升级 Pillow，'
                    '并确认 transformers 版本支持 SAM3（见官方说明）。'
                )
        except Exception as e:
            logger.error(f'SAM3 模型加载失败: {e}')

    @staticmethod
    def _resolve_model_dir(model_path: str) -> str:
        """from_pretrained 需要 HF 目录；若误传 .pt 文件则改用其所在目录。"""
        path = os.path.expanduser(model_path)
        if os.path.isfile(path) and path.endswith('.pt'):
            parent = os.path.dirname(path)
            logger.warning(
                'model_path 指向权重文件 %s，已改为模型目录 %s',
                path,
                parent,
            )
            return parent
        return path

    def segment_with_text(self, image, text_prompt='object', threshold=0.5, only_max_mask=False):
        """
        使用文本提示分割图像中的目标。

        Args:
            image (np.ndarray): 输入 BGR 图像 (H, W, 3)
            text_prompt (str): 文本提示，描述要分割的目标
            threshold (float): 检测置信度阈值
            only_max_mask (bool): 是否只返回置信度最高的检测结果

        Returns:
            tuple: (masks, labels, boxes, scores)
                - masks: list of binary masks, each shape (H, W), dtype uint8, 值为 0 或 255
                - labels: list of str
                - boxes: list of [x1, y1, x2, y2]
                - scores: list of float
        """
        detections = self.detect(image, text_prompt, threshold)

        if only_max_mask and detections:
            max_det = max(detections, key=lambda d: d['confidence'])
            detections = [max_det]

        masks = [d['mask'] for d in detections]
        labels = [d['label'] for d in detections]
        boxes = [d['bbox'] for d in detections]
        scores = [d['confidence'] for d in detections]

        return masks, labels, boxes, scores

    def detect(self, image, text_prompt='object', threshold=0.5):
        """
        使用文本提示检测图像中的目标。

        Args:
            image (np.ndarray): 输入 BGR 图像 (H, W, 3)
            text_prompt (str): 文本提示
            threshold (float): 检测置信度阈值

        Returns:
            list: 检测结果列表，每个元素包含:
                - bbox: [x1, y1, x2, y2] 边界框
                - mask: 二值 mask, shape (H, W), dtype uint8, 值为 0 或 255
                - confidence: 置信度
                - label: 标签字符串
        """
        if not self.is_initialized:
            logger.error('SAM3Detector 未初始化，无法执行检测')
            return []

        if image is None:
            logger.warning('输入图像为空')
            return []

        if image.ndim != 3 or image.shape[2] != 3:
            logger.error(f'图像格式错误，期望 (H, W, 3)，实际 {image.shape}')
            return []

        try:
            import torch
            from PIL import Image

            h, w = image.shape[:2]

            # BGR → RGB → PIL Image
            rgb_image = image[:, :, ::-1]
            pil_image = Image.fromarray(rgb_image)

            # 预处理：文本提示 + 图像
            inputs = self.processor(images=pil_image, text=text_prompt, return_tensors='pt').to(self.device)

            # 推理
            t0 = time.time()
            with torch.no_grad():
                outputs = self.model(**inputs)
            elapsed = time.time() - t0
            logger.debug(f'SAM3 推理耗时: {elapsed * 1000:.1f}ms')

            # 后处理：获取实例分割结果
            results = self.processor.post_process_instance_segmentation(
                outputs,
                threshold=threshold,
                mask_threshold=0.5,
                target_sizes=inputs.get('original_sizes').tolist()
            )[0]

            # 解析结果
            detections = []
            pred_masks = results.get('masks', None)      # 可能是 tensor
            pred_boxes = results.get('boxes', None)       # xyxy 格式
            pred_scores = results.get('scores', None)

            if pred_masks is None or len(pred_masks) == 0:
                logger.debug(f'未检测到目标 (text_prompt="{text_prompt}", threshold={threshold})')
                return []

            num_detections = len(pred_masks)
            for i in range(num_detections):
                # 置信度
                score = float(pred_scores[i]) if pred_scores is not None else 1.0
                if score < threshold:
                    continue

                # mask: 转为 uint8, 值为 0 或 255
                mask_tensor = pred_masks[i]
                if hasattr(mask_tensor, 'cpu'):
                    mask_np = mask_tensor.cpu().numpy()
                else:
                    mask_np = np.array(mask_tensor)
                # 确保是二值 mask
                binary_mask = (mask_np > 0.5).astype(np.uint8) * 255

                # 如果 mask 尺寸与原图不一致，resize 到原图尺寸
                if binary_mask.shape[:2] != (h, w):
                    import cv2
                    binary_mask = cv2.resize(binary_mask, (w, h), interpolation=cv2.INTER_NEAREST)

                # bbox: 转为 int list [x1, y1, x2, y2]
                if pred_boxes is not None and i < len(pred_boxes):
                    box = pred_boxes[i]
                    if hasattr(box, 'cpu'):
                        box = box.cpu().numpy()
                    bbox = [int(box[0]), int(box[1]), int(box[2]), int(box[3])]
                else:
                    # 从 mask 计算 bbox
                    bbox = self._mask_to_bbox(binary_mask)

                # 裁剪 bbox 到图像范围内
                bbox = [
                    max(0, min(bbox[0], w - 1)),
                    max(0, min(bbox[1], h - 1)),
                    max(0, min(bbox[2], w)),
                    max(0, min(bbox[3], h)),
                ]

                detection = {
                    'bbox': bbox,
                    'mask': binary_mask,
                    'confidence': score,
                    'label': text_prompt,
                }
                detections.append(detection)

            logger.debug(f'检测到 {len(detections)} 个目标 (text_prompt="{text_prompt}")')
            return detections

        except Exception as e:
            logger.error(f'SAM3 检测过程出错: {e}', exc_info=True)
            return []

    def segment(self, image, boxes):
        """
        使用边界框分割图像中的目标。

        Args:
            image (np.ndarray): 输入 BGR 图像 (H, W, 3)
            boxes (list): 边界框列表，每个为 [x1, y1, x2, y2]

        Returns:
            list: 分割 mask 列表，每个 shape (H, W), dtype uint8, 值为 0 或 255
        """
        if not self.is_initialized:
            logger.error('SAM3Detector 未初始化，无法执行分割')
            return []

        if image is None or not boxes:
            logger.warning('输入图像或 boxes 为空')
            return []

        try:
            import torch
            from PIL import Image

            h, w = image.shape[:2]

            # BGR → RGB → PIL Image
            rgb_image = image[:, :, ::-1]
            pil_image = Image.fromarray(rgb_image)

            # 使用 box prompt 进行分割
            inputs = self.processor(images=pil_image, input_boxes=[boxes], return_tensors='pt').to(self.device)

            with torch.no_grad():
                outputs = self.model(**inputs)

            # 后处理
            pred_masks = self.processor.post_process_masks(
                outputs.pred_masks,
                inputs.get('original_sizes'),
                inputs.get('reshaped_input_sizes'),
            )

            masks = []
            # pred_masks[0] 对应第一张图片的所有 box 的 mask
            batch_masks = pred_masks[0]
            for i in range(len(boxes)):
                if i < len(batch_masks):
                    mask_tensor = batch_masks[i]
                    if hasattr(mask_tensor, 'cpu'):
                        mask_np = mask_tensor.cpu().numpy()
                    else:
                        mask_np = np.array(mask_tensor)
                    # 如果有多个 mask 通道，取第一个
                    if mask_np.ndim == 3:
                        mask_np = mask_np[0]
                    binary_mask = (mask_np > 0.5).astype(np.uint8) * 255
                    if binary_mask.shape[:2] != (h, w):
                        import cv2
                        binary_mask = cv2.resize(binary_mask, (w, h), interpolation=cv2.INTER_NEAREST)
                    masks.append(binary_mask)
                else:
                    # fallback: 空 mask
                    masks.append(np.zeros((h, w), dtype=np.uint8))

            logger.debug(f'box prompt 分割完成，生成 {len(masks)} 个 mask')
            return masks

        except Exception as e:
            logger.error(f'SAM3 box prompt 分割出错: {e}', exc_info=True)
            return []

    def get_visualization(self, image, detections):
        """
        在图像上可视化检测结果。

        Args:
            image (np.ndarray): 输入图像 (BGR 或 RGB)
            detections (list): detect() 返回的检测结果列表

        Returns:
            np.ndarray: 叠加了检测结果的可视化图像
        """
        import cv2

        viz_image = image.copy()

        # 为不同目标分配不同颜色
        colors = [
            (0, 255, 0), (255, 0, 0), (0, 0, 255),
            (255, 255, 0), (0, 255, 255), (255, 0, 255),
            (128, 255, 0), (0, 128, 255), (255, 128, 0),
        ]

        for idx, det in enumerate(detections):
            bbox = det['bbox']
            confidence = det['confidence']
            label = det['label']
            color = colors[idx % len(colors)]

            # 绘制边界框
            cv2.rectangle(viz_image, (bbox[0], bbox[1]), (bbox[2], bbox[3]), color, 2)

            # 绘制标签
            text = f'{label}: {confidence:.2f}'
            cv2.putText(viz_image, text, (bbox[0], bbox[1] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

            # 半透明叠加 mask
            if 'mask' in det:
                mask = det['mask']
                colored_mask = np.zeros_like(image)
                colored_mask[mask > 0] = color
                viz_image = cv2.addWeighted(viz_image, 0.7, colored_mask, 0.3, 0)

        return viz_image

    @staticmethod
    def _mask_to_bbox(mask):
        """从二值 mask 计算边界框 [x1, y1, x2, y2]。"""
        ys, xs = np.where(mask > 0)
        if len(xs) == 0:
            return [0, 0, 0, 0]
        return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
