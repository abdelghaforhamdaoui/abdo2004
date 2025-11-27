import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/abdelghafour/ros2_ws/src/fleet_manager/install/fleet_manager'
