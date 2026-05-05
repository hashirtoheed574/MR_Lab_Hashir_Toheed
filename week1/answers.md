# Post-Lab Questions

## Q1. Define: node, topic, package, workspace.

- **Node**: A process that does one job in ROS 2, like reading a sensor or controlling a motor.
- **Topic**: A channel that nodes use to send and receive messages between each other.
- **Package**: A folder that holds your ROS 2 code along with its build files and dependencies.
- **Workspace**: The main folder where all your packages live and where you build everything.

## Q2. Why is sourcing required?

Sourcing tells your terminal where ROS 2 and your packages are installed. Without it, commands like `ros2 run` won't find your packages and will give errors like "package not found".

## Q3. What does `colcon build` do?

It compiles and installs all packages in your workspace. It creates three folders:
- `build/` — temporary build files
- `install/` — the installed packages you actually run
- `log/` — build logs

## Q4. What does `entry_points` in setup.py do?

It maps a command name to a Python function. For example `'simple_node = my_first_pkg.simple_node:main'` means when you run `ros2 run my_first_pkg simple_node`, it calls the `main()` function in `simple_node.py`.

## Q5. Publisher-Subscriber Diagram

```
+-----------+      /cmd_vel       +------------+
|  Node A   | ==================> |   Node B   |
| Publisher |    (Twist msgs)     | Subscriber |
+-----------+                     +------------+
```
