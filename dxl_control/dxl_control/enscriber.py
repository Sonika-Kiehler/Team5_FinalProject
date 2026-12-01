import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Joy
from std_msgs.msg import String

class JoyCommander(Node):

    def __init__(self):
        super().__init__('joy_commander')
        self.declare_parameter('axis_linear', 1)
        self.declare_parameter('axis_angular', 0)
        self.declare_parameter('left_trigger', 2)
        self.declare_parameter('right_trigger', 5)
        self.declare_parameter('enable_buttons', [4, 5])

        self.axis_linear = self.get_parameter('axis_linear').value
        self.axis_angular = self.get_parameter('axis_angular').value
        self.left_trigger = self.get_parameter('left_trigger').value
        self.right_trigger = self.get_parameter('right_trigger').value
        self.enable_buttons = self.get_parameter('enable_buttons').value
        self.subscription = self.create_subscription(Joy,'/joy', self.joy_callback, 1)
        self.publisher = self.create_publisher(String, '/motion_cmd', 1)
        self.previous_command = None
        self.get_logger().info('Joy Commander done')
    def joy_callback(self, msg):
        y = msg.axes[self.axis_angular]
        x = msg.axes[self.axis_linear]
        head = (msg.axes[self.right_trigger] -msg.axes[self.left_trigger])/2
        if not any(msg.buttons[i] for i in self.enable_buttons):
            
            x = y = head = 0
        command = self.Decoder(x, y, head)

        if command == None:
            return
        
        try:
            output = String()
            output.data = command
            self.publisher.publish(output)
        except:
            pass
    def Decoder(self, x, y, head):
        if abs(y) > 0.1 or abs(x) > 0.1:
            if abs(x) >= abs(y) and x > 0:
                command = "forward"
            elif abs(x) >= abs(y) and x < 0:
                command = "backward"
            elif abs(y) >= abs(x) and y > 0:
                command = "left"
            elif abs(y) >= abs(x) and y < 0:
                command ="right"
        elif head > 0.1:
            command = "left_head"
        elif head < -0.1:
            command = "right_head"
        else:
            command = "stop"
        if command != self.previous_command:
            self.previous_command = command
            return command
        if command == self.previous_command:
            if command in ("forward", "backward", "left", "right"):
                return command
        return None
    
def main():
    rclpy.init(args=None)
    node = JoyCommander()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
    
