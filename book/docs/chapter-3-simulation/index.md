---
sidebar_position: 3
title: "Chapter 3: Digital Twin Simulation (Gazebo + Unity)"
---

# Digital Twin Simulation (Gazebo + Unity)

<ai-meta>
keywords:
  - digital twin
  - simulation
  - gazebo
  - unity
  - robotics simulation
  - virtual environments
summary: Understanding digital twin technology and simulation tools for robotics development
difficulty: intermediate
hardware: rtx-workstation
</ai-meta>

## Learning Objectives

After completing this chapter, you should be able to:
- Explain the concept of digital twins in robotics
- Set up and configure Gazebo for robotics simulation
- Understand Unity's role in creating realistic simulations
- Design simulation environments that mirror real-world conditions

---

## Concept Explanation

### What is a Digital Twin?

A digital twin is a virtual representation of a physical system that simulates its behavior in real-time. In robotics, digital twins allow us to model, simulate, and optimize robotic systems before deploying them in the real world.

:::info
Digital Twin: A virtual replica of a physical robot or system that mirrors its properties, behaviors, and state in real-time, enabling testing, optimization, and predictive maintenance.
:::

### Gazebo Simulation

Gazebo is a robotics simulator that provides realistic rendering and physics simulation. It's widely used in the ROS ecosystem and offers:

- Physics simulation with ODE, Bullet, DART, and Simbody engines
- High-quality graphics rendering
- Multiple sensors (camera, laser, contact, etc.)
- Plugins for custom robot behaviors

:::warning
Simulation Fidelity: While Gazebo provides realistic simulation, there's always a gap between simulation and reality. This "reality gap" should be considered when transferring solutions from simulation to real robots.
:::

---

## Text-based Diagrams

```
Real Robot ---------> Digital Twin (Simulation)
     |                     |
     |---- sensors ------>|
     |<---- controls -----|
```

---

## Python + ROS 2 Code Examples

### Connecting to Gazebo through ROS 2

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

class GazeboController(Node):
    def __init__(self):
        super().__init__('gazebo_controller')
        self.cmd_vel_publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.laser_subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.laser_callback,
            10)
        
        # Timer for control loop
        self.timer = self.create_timer(0.1, self.control_loop)
        self.obstacle_detected = False

    def laser_callback(self, msg):
        # Check if obstacle is within 1 meter in front
        if len(msg.ranges) > 0:
            front_range = msg.ranges[len(msg.ranges)//2]
            self.obstacle_detected = front_range < 1.0

    def control_loop(self):
        cmd = Twist()
        
        if self.obstacle_detected:
            # Stop and turn
            cmd.linear.x = 0.0
            cmd.angular.z = 0.5
        else:
            # Move forward
            cmd.linear.x = 0.5
            cmd.angular.z = 0.0
            
        self.cmd_vel_publisher.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    controller = GazeboController()
    rclpy.spin(controller)
    controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

---

## Real-World Applications

- Robot design and testing before physical construction
- Training AI models in safe virtual environments
- Testing navigation algorithms in various scenarios
- Multi-robot coordination and swarm robotics

---

## Exercises

### Exercise 1: Simulation Setup
1. Install and configure Gazebo with ROS 2
2. Create a simple robot model and environment

### Exercise 2: Sensor Integration
1. Implement sensor processing for a simulated robot
2. Test navigation algorithms in simulation before real-world deployment

---