cmake_minimum_required(VERSION 3.0.2)
project(yoloe_ros)

find_package(catkin REQUIRED COMPONENTS rospy sensor_msgs cv_bridge)

catkin_package()

catkin_install_python(PROGRAMS src/test_yoloe_ros.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
# install(PROGRAMS
#   src/pub_img.py
#   src/test_yoloe_ros.py
#   DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
# )
