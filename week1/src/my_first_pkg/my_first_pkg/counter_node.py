import rclpy
from rclpy.node import Node
import os


class CounterNode(Node):

    def __init__(self):
        super().__init__('counter_node')

        # Get directory of this Python file for persistent counter storage
        package_dir = os.path.dirname(os.path.realpath(__file__))
        self._counter_file = os.path.join(package_dir, 'counter.txt')

        # If file doesn't exist, create it with initial value 0
        if not os.path.exists(self._counter_file):
            with open(self._counter_file, 'w') as f:
                f.write('0')

        # Read current count
        with open(self._counter_file, 'r') as f:
            count = int(f.read().strip())

        # Increment count
        count += 1

        # Save updated count
        with open(self._counter_file, 'w') as f:
            f.write(str(count))

        # Print the run count as required
        self.get_logger().info(f'Run count: {count}')


def main(args=None):
    rclpy.init(args=args)
    node = CounterNode()
    rclpy.spin_once(node, timeout_sec=0.1)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
