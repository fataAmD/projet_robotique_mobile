import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist


class MyTeleopJoyNode(Node):

    def __init__(self):
        super().__init__('my_teleop_joy_node')

        # Paramètres : modifiables au lancement avec --ros-args -p nom:=valeur
        self.declare_parameter('cmd_vel_topic', '/cmd_vel')
        self.declare_parameter('scale_linear', 0.2)    # m/s, stick à fond
        self.declare_parameter('scale_angular', 1.0)   # rad/s, stick à fond

        topic = self.get_parameter('cmd_vel_topic').value
        self.scale_linear = self.get_parameter('scale_linear').value
        self.scale_angular = self.get_parameter('scale_angular').value

        self.joy_sub = self.create_subscription(
            Joy,
            '/joy',
            self.joy_callback,
            10
        )

        self.cmd_pub = self.create_publisher(Twist, topic, 10)

        self.get_logger().info(f'Teleoperation joystick started, publie sur {topic}')

    def joy_callback(self, msg):
        cmd = Twist()

        if len(msg.axes) >= 2:
            cmd.linear.x = float(msg.axes[1]) * self.scale_linear
            cmd.angular.z = float(msg.axes[0]) * self.scale_angular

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