# Team5_FinalProject

Link to presentation: https://docs.google.com/presentation/d/1O_AsvTARA2AShjXeZWNzkEAzP1lJRONnrl5_xk5jrPM/edit?usp=sharing

In order to utilize this code, a robot dog or similar must be created. The CAD file for the dog is provided. Dynamixel XL330 motors are utilized. The motor IDs for these motors must be set using the Dynamixel Wizard Program. The head motor must have ID 2 and the driving motors IDs 0 and 1. M2 screws connect the wheels and flange to the motor head while M2.5 screws connect the motor bodies to the dog body.

Additionally, you must be able to run Ubuntu and ROS2 on your device. Ubuntu 24.04 and ROS2 Jazzy were utilized in the creation and testing of this code so that is recommended.

HOW TO UBUNTU AND JAZZY!!!!! ADD HERE!!!!!

Additionally, you must give ROS permissions to access your USB ports by running in terminal:

ls /dev/tty*
sudo usermod -aG dialout $USER

Dynamixel packages will need to be installed by running in terminal:

sudo apt update
sudo apt install ros-jazzy-dynamixel-hardware-interface ros-jazzy-dynamixel-interfaces ros-jazzy-ros2-control ros-jazzy-ros2-controllers ros-jazzy-dynamixel-sdk
sudo usermod -aG dialout $USER

Then reboot your computer.

HOW TO SET UP WHATEVER XBOX NEEDS!!!!

HOW TO START PROGRAM!!!!


