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
        rs = msg.angular.y
        command = self.Decoder(x, y, rs)

        if command == None:
            return
        
        try:
            output = String()
            output.data = command
            self.publisher.publish(output)
        except:
            pass
    def Decoder(self, x, y, rs):
        if abs(y) > 0.1 or abs(x) > 0.1:
            if abs(x) >= abs(y) and x > 0:
                command = "forward"
            elif abs(x) >= abs(y) and x < 0:
                command = "backward"
            if abs(y) >= abs(x) and y > 0:
                command = "left"
            elif abs(y) >= abs(x) and y < 0:
                command ="right"
        elif rs > 0.1:
            command = "left_head"
        elif rs < -0.1:
            command = "right_head"
        else:
            command = "stop"
        if command != self.previous_command:
            self.previous_command = command
            return command
        if command == self.previous_command:
            if command == "forward" or command == "backward":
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
    