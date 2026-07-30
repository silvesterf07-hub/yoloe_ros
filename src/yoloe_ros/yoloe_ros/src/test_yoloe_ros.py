#!/usr/bin/env python3

import rospy
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
from ultralytics import YOLOE
from yolov8_ros_msgs.msg import BoundingBox, BoundingBoxes

class YOLOENode:
    def __init__(self):
        # ---------- 参数 ----------
        self.model_path = rospy.get_param('~model_path', '/home/qiy/py/yoloE/src/yoloe_ros/yoloe_ros/weights/yoloe-v8s-seg.pt')
        # 类别列表：从参数中读取，可以是 "person, bus" 或 ["person", "bus"]
        # classes_param = rospy.get_param('~classes', ['person'])
        classes_param = rospy.get_param('~classes', ['black clothe person'])
        if isinstance(classes_param, str):
            # 如果是字符串则按逗号分隔
            self.classes = [c.strip() for c in classes_param.split(',')]
        else:
            self.classes = list(classes_param)

        # self.camera_topic = rospy.get_param('~camera_topic', '/camera/image_raw')
        self.camera_topic = rospy.get_param('~camera_topic', '/static_image')
        self.publish_image = rospy.get_param('~publish_image', True)

        # ---------- 加载模型 ----------
        rospy.loginfo(f'Loading YOLOE model from {self.model_path}')
        self.model = YOLOE(self.model_path)
        self.model.set_classes(self.classes)
        rospy.loginfo(f'Classes set to: {self.classes}')

        # ---------- ROS 工具 ----------
        self.bridge = CvBridge()

        # ---------- 发布者 ----------
        self.image_pub = rospy.Publisher('detection_image', Image, queue_size=10)
        self.bbox_pub = rospy.Publisher('detection_boxes', BoundingBoxes, queue_size=10)

        # ---------- 订阅摄像头 ----------
        rospy.Subscriber(self.camera_topic, Image, self.callback)
        rospy.loginfo(f'Subscribed to {self.camera_topic}, ready to detect')

    def callback(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        except Exception as e:
            rospy.logerr(f'Image conversion error: {e}')
            return

        # 推理
        results = self.model(cv_image, verbose=False)
        result = results[0]

        boxes = result.boxes
        annotated_image = cv_image.copy()

        # 构建 BoundingBoxes 消息
        bboxes_msg = BoundingBoxes()
        bboxes_msg.header = msg.header
        bboxes_msg.image_header = msg.header

        if boxes is not None and len(boxes) > 0:
            # 绘制带框的图像（不画掩膜）
            annotated_image = result.plot(masks=False)

            for box in boxes:
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
                conf = float(box.conf[0].cpu().numpy())
                cls_id = int(box.cls[0].cpu().numpy())

                bbox = BoundingBox()
                bbox.probability = conf
                bbox.xmin = x1
                bbox.ymin = y1
                bbox.xmax = x2
                bbox.ymax = y2
                bbox.Class = str(cls_id)

                bboxes_msg.bounding_boxes.append(bbox)

            # 发布检测框数组
            self.bbox_pub.publish(bboxes_msg)

        # 发布带检测框的图像
        if self.publish_image:
            try:
                img_msg = self.bridge.cv2_to_imgmsg(annotated_image, 'bgr8')
                img_msg.header = msg.header
                self.image_pub.publish(img_msg)
            except Exception as e:
                rospy.logerr(f'Image publish error: {e}')

if __name__ == '__main__':
    rospy.init_node('yoloe_node')
    node = YOLOENode()
    rospy.spin()