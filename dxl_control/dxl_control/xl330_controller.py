import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from dynamixel_sdk import PortHandler, PacketHandler, COMM_SUCCESS
import time
from serial.tools.list_ports import comports

## Control Table for Protocol 2.0
ADDR_OPERATING_MODE = 11
ADDR_TORQUE_ENABLE = 64
ADDR_PROFILE_VELOCITY = 112
ADDR_GOAL_POSITION = 116
ADDR_PRESENT_POSITION = 132
EXTENDED_POSITION_MODE = 4

class Motors(Node):
    def __init__(self):
        super().__init__('xl330_controller')
        self.declare_parameter('port_name', 'auto')
        self.declare_parameter('baud_rate', 57600)
        self.declare_parameter('motor_ids', [0, 1, 2])
        self.declare_parameter('feet_step', 200)
        self.declare_parameter('head_step', 512)
        self.declare_parameter('profile_velocity', 200)

        port_name = self.get_parameter('port_name').value
        baud_rate = self.get_parameter('baud_rate').value
        self.ids = list(self.get_parameter('motor_ids').value)
        drive = self.get_parameter('feet_step').value
        head = self.get_parameter('head_step').value
        speed = self.get_parameter('profile_velocity').value


        # Initialize PortHandler and PacketHandler

        self.pk = PacketHandler(2.0)
        if port_name == 'auto':
            port_name = self.find_port(baud_rate)
        self.port = PortHandler(port_name)

        # Open port
        if not self.port.openPort():
            self.get_logger().error(f"Failed to open the port: {port_name}")
            return
        # Set baudrate
        if not self.port.setBaudRate(baud_rate):
            self.get_logger().error(f"Failed to set baudrate: {baud_rate}")
            return
        
        for i in self.ids:
            self.pk.write1ByteTxRx(self.port, i, ADDR_TORQUE_ENABLE, 0)
            self.pk.write1ByteTxRx(self.port, i, ADDR_OPERATING_MODE, EXTENDED_POSITION_MODE)
            self.pk.write4ByteTxRx(self.port, i, ADDR_PROFILE_VELOCITY, speed)
            self.pk.write1ByteTxRx(self.port, i, ADDR_TORQUE_ENABLE, 1)

        self.goal = self.present()
        self.center = self.goal[2]

        self.last_drive = (0, 0)

        self.cmds = {'forward' : lambda: self.move(-drive, + drive,0), 
                     'backward' : lambda: self.move(+drive, -drive,0), 
                     'left' : lambda: self.move(-drive, -drive, -head), 
                     'right' : lambda: self.move(+drive, +drive, +head),
                     'stop' : lambda: self.head(0), 
                     'right_head' : lambda: self.head(+head),
                     'left_head' : lambda: self.head(-head),}

        self.create_subscription(String, 'motion_cmd', self.on_cmd, 1)

    def find_port(self, baud_rate):
        found = []
        for device in comports():
            if device.vid != 0x0403:
                continue
            port = PortHandler(device.device)

            try:
                if port.setBaudRate(baud_rate):
                    if all(self.pk.ping(port, i)[1:] == (COMM_SUCCESS, 0) for i in self.ids):
                        found.append(device.device)
            except OSError as e:
                self.get_logger().warn(f"{device.device}: {e}")
            finally:
                if port.is_open:
                    port.closePort()
        if len(found) != 1:
            raise RuntimeError("Could not find exactly one robot.")
        return found[0]

    def present(self):
        ## gwt present positions of motors and return as list
        out = []
        for i in self.ids:
            v = self.pk.read4ByteTxRx(self.port, i, ADDR_PRESENT_POSITION)[0]
            if v >= (1<< 31):
                signed = v - (1 << 32)
            else:
                signed = v
            out.append(signed)
        return out

    def move(self, d0, d1, d2):
        ## Move motors by changing the motor goals and writing to motors.
        
        #if hold or (d0, d1) != self.last_drive:
            #self.goal = self.present()
        
        self.last_drive = (d0, d1)
        #if hold:
            #self.goal[2] = self.center
        #else:
        self.goal[0] += d0
        self.goal[1] += d1
        self.goal[2] = self.center + d2
            
        for n in range(3):
            self.pk.write4ByteTxRx(self.port, self.ids[n], ADDR_GOAL_POSITION, self.goal[n] & 0xFFFFFFFF)

    def head(self, d2):
        self.goal[2] = self.center + d2
        self.pk.write4ByteTxRx(self.port, self.ids[2], ADDR_GOAL_POSITION, self.goal[2] & 0xFFFFFFFF)

    def on_cmd(self, msg):
        ## takes in command messages and runs the action
        action = self.cmds.get(msg.data.strip().lower())
        if  action:
            action()
        else:
            self.get_logger().warn(f"Unknown command: {msg.data}")

def main():
    rclpy.init()
    node = Motors()
    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass
    finally:
        for i in node.ids:
            node.pk.write1ByteTxRx(node.port, i, ADDR_TORQUE_ENABLE, 0)
        node.port.closePort()

if __name__ == '__main__':
    main()
