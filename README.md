# Team5_FinalProject

Link to presentation: https://docs.google.com/presentation/d/1O_AsvTARA2AShjXeZWNzkEAzP1lJRONnrl5_xk5jrPM/edit?usp=sharing


HARDWARE

In order to utilize this code, a robot dog or similar must be created. The CAD and STL files for the dog are provided in the Physical_Dog folder. M2 screws connect the wheels and flange to the motor head while M2.5 screws connect the motor bodies to the dog body. The feet have holes designed to fit these casters: https://www.amazon.com/dp/B081QKS4S2?ref=ppx_yo2ov_dt_b_fed_asin_title. The dog works best if a few rubber bands are added to each wheel to increase traction.

Dynamixel XL330 motors are utilized. The motor IDs for these motors must be set using the Dynamixel Wizard Program. The head motor must have ID 2 and the driving motors IDs 0 and 1. Further instructions on how to change motor IDs and daisy chain the motors are here: https://robotis.us/blogs/robotis-ir-pr-blog/robotis-ir-pr-blog-the-ultimate-dynamixel-daisy-chaining-guide?srsltid=AY6E960hEyYcoiyTZNecibY8z9TDMBKqSAfmtFIUqJns8kVZymAHzKIF

The head motor must be connected to a U2D2 PHB which is then wired to a U2D2. The PHB must connected to a 5 Volt power supply. The U2D2 must be USB connected to your device. The wire between the head motor and PHB should be extended in order to allow a comfortable leash between the dog and your device.


UBUNTU & ROS2 SETUP

Additionally, you must be able to run Ubuntu and ROS2 on your device. Ubuntu 24.04 and ROS2 Jazzy were utilized in the creation and testing of this code so that is recommended.
Dual Boot Ubuntu 24.04 with Windows 11 Tutorial: https://www.youtube.com/watch?v=O9XgfRm6a84
Install ROS2 Jazzy Tutorial: https://www.youtube.com/watch?v=CSsp7LcBD-Y

Additionally, you must give ROS permissions to access your USB ports by running in terminal:

ls /dev/tty*
sudo usermod -aG dialout $USER

Dynamixel packages will need to be installed by running in terminal:

sudo apt update
sudo apt install ros-jazzy-dynamixel-hardware-interface ros-jazzy-dynamixel-interfaces ros-jazzy-ros2-control ros-jazzy-ros2-controllers ros-jazzy-dynamixel-sdk ros-jazzy-joy
sudo usermod -aG dialout $USER

Then reboot your computer.

The XBOX controller should be for an XBOX One or newer. Using an appropriate usb cable, plug the controller in to a port on your laptop. Tap the power button to make sure the controller is on (the XBOX logo in the center of the gamepad should be lit up).

Install the controller and build tools:
sudo apt install ros-jazzy-joy python3-colcon-common-extensions python3-serial


LAUNCHING PACKAGE

From the Team5_FinalProject folder build and launch:

source /opt/ros/jazzy/setup.bash
colcon build --packages-select dxl_control --symlink-install
source install/setup.bash
ros2 launch dxl_control motors.launch.py

