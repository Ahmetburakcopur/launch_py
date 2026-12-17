# Iki Kaplumbaga Launch Dosyasi

kt1 ve kt2 namespace leri altinda iki turtlesim_node ve daire_param dugumunu baslatan ROS 2 launch dosyasi.

## Derleme
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash

## Calistirma
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=2.5 hiz2:=1.5

## RQT Graph
![rqt_graph](rqt_graph.png)
