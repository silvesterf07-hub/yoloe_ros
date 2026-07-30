# YOLOE ROS

A ROS catkin workspace integrating [Ultralytics YOLOE](https://github.com/ultralytics/ultralytics) — an open-vocabulary, text-promptable object detection model — into ROS.

## Overview

This project provides a ROS node that subscribes to a camera image stream, runs YOLOE inference with user-defined text class prompts, and publishes the detected bounding boxes (and optionally annotated images) as standard ROS messages.

## Packages

| Package | Description |
|---|---|
| `yolov8_ros_msgs` | Custom ROS message definitions for detection results |
| `yoloe_ros` | Main ROS node for YOLOE inference |

## Quick Start

```bash
# Source your ROS environment
source /opt/ros/noetic/setup.bash
# or use your own ROS distro

# Build the workspace
catkin_make

# Source the workspace
source devel/setup.bash

# Run the node
rosrun yoloe_ros test_yoloe_ros.py
```

## ROS Parameters

| Parameter | Default | Description |
|---|---|---|
| `~model_path` | — | Path to YOLOE `.pt` weights file |
| `~classes` | `['black clothe person']` | Text prompts for classes to detect |
| `~camera_topic` | `/static_image` | Input image topic |
| `~publish_image` | `True` | Whether to publish annotated images |

## Published Topics

| Topic | Type | Description |
|---|---|---|
| `/detection_boxes` | `yolov8_ros_msgs/BoundingBoxes` | Detected bounding boxes |
| `/detection_image` | `sensor_msgs/Image` | Annotated image with drawn boxes |

## Subscribed Topics

| Topic | Type | Description |
|---|---|---|
| configurable via `~camera_topic` | `sensor_msgs/Image` | Input camera image stream |

## Dependencies

- ROS (rospy, sensor_msgs, cv_bridge, std_msgs)
- [ultralytics](https://github.com/ultralytics/ultralytics) (for YOLOE model)
- OpenCV (cv2)
