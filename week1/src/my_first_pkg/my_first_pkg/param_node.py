import rclpy
from rclpy.node import Node


class ParamNode(Node):

    def __init__(self):
        super().__init__('param_node')

        # Declare the student_name parameter with an empty default
        self.declare_parameter('student_name', '')

        # Read the parameter value
        student_name = self.get_parameter('student_name').get_parameter_value().string_value

        if student_name:
            self.get_logger().info(f'Student name: {student_name}')
        else:
            self.get_logger().info('student_name not set')


def main(args=None):
    rclpy.init(args=args)
    node = ParamNode()
    rclpy.spin_once(node, timeout_sec=0.1)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
