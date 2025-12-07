---
sidebar_position: 2
title: "Chapter 2: ROS 2 – The Robotic Nervous System"
---

# ROS 2 – The Robotic Nervous System

<ai-meta>
keywords:
  - ROS 2
  - robotics operating system
  - middleware
  - nodes
  - topics
  - services
summary: Understanding ROS 2 as the communication framework for robotics applications
difficulty: intermediate
hardware: any
</ai-meta>

## Learning Objectives

After completing this chapter, you should be able to:
- Understand the architecture of ROS 2
- Create and manage ROS 2 nodes
- Implement topics, services, and actions
- Design communication patterns between robotic components

---

## Concept Explanation

### What is ROS 2?

ROS 2 (Robot Operating System 2) is a flexible framework for writing robot software. It's a collection of tools, libraries, and conventions that aim to simplify the task of creating complex and robust robot behavior across a wide variety of robot platforms.

:::info
ROS 2: A flexible framework for writing robot software that provides services designed for a heterogeneous computer cluster such as hardware abstraction, device drivers, libraries, visualizers, message-passing, package management, and more.
:::

### Core Concepts

ROS 2 is built around several core concepts:
- **Nodes**: Processes that perform computation
- **Topics**: Named buses over which nodes exchange messages
- **Services**: Synchronous request/response communication
- **Actions**: Asynchronous goal-oriented communication

---

## Text-based Diagrams

```
Node A --[Topic]--> Node B
Node A --[Service]--> Node C
Node D --[Action]--> Node E
```

---

## Python + ROS 2 Code Examples

### Basic ROS 2 Publisher Example

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):
    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()
    rclpy.spin(minimal_publisher)
    minimal_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

---

## Real-World Applications

- Industrial automation systems
- Autonomous vehicle coordination
- Multi-robot systems
- Research platforms

---

## Exercises

### Exercise 1: Node Communication
1. Create two nodes that communicate via a custom message type
2. Implement a service for requesting robot status

### Exercise 2: Advanced Patterns
1. Implement an action server for robot navigation
2. Create a parameter server for configuration

---