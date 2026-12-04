import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist


class MyTeleopJoyNode(Node):

    def __init__(self):
        super().__init__('my_teleop_joy_node')

        self.joy_sub = self.create_subscription(
            Joy,
            '/joy',
            self.joy_callback,
            10
        )

        self.cmd_pub = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        self.get_logger().info('Teleoperation joystick started')

    def joy_callback(self, msg):
        cmd = Twist()

        if len(msg.axes) >= 2:
            cmd.linear.x = float(msg.axes[1]) * 2.0
            cmd.angular.z = float(msg.axes[0]) * 2.0

        self.cmd_pub.publish(cmd)


def main(args=None):
    rclpy.init(args=args)

    node = MyTeleopJoyNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
