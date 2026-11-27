import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist
from std_msgs.msg import String

class TwistCommander(Node):

    def __init__(self):
        super().__init__('twist_commander')
        self.subscription = self.create_subscription(Twist,'/cmd_vel', self.twist_callback, 5)
        self.publisher = self.create_publisher(String, '/motion_cmd', 5)
        self.previous_command = None
        self.get_logger().info('Twist Commander done')
    def twist_callback(self, msg):
        y = msg.angular.z
        x = msg.linear.x
        command = self.Decoder(x, y)

        if command == None:
            return
        
        try:
            output = String()
            output.data = command
            self.publisher.publish(output)
        except:
            pass
    def Decoder(self, x, y):
        if abs(y) > 0.1 or abs(x) > 0.1:
            if abs(x) >= abs(y) and x > 0:
                command = "forward"
            elif abs(x) >= abs(y) and x < 0:
                command = "backward"
            if abs(y) >= abs(x) and y > 0:
                command = "left"
            elif abs(y) >= abs(x) and y < 0:
                command ="right"
        else:
            command = "stop"

        if command != self.previous_command:
            self.previous_command = command
            return command
        return None
    
def main():
    rclpy.init(args=None)
    node = TwistCommander()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
    