---
sidebar_position: 7
title: "Chapter 7: Humanoid Kinematics, Locomotion & Manipulation"
---

# Humanoid Kinematics, Locomotion & Manipulation

<ai-meta>
keywords:
  - humanoid robotics
  - kinematics
  - locomotion
  - manipulation
  - inverse kinematics
  - motion planning
summary: Understanding the mechanics of humanoid robot movement and control
difficulty: advanced
hardware: any
</ai-meta>

## Learning Objectives

After completing this chapter, you should be able to:
- Understand forward and inverse kinematics for humanoid robots
- Implement locomotion algorithms for bipedal walking
- Design manipulation strategies for humanoid hands
- Plan coordinated whole-body movements

---

## Concept Explanation

### Humanoid Kinematics

Humanoid robots are designed with kinematic structures similar to humans. Understanding their kinematics involves modeling the relationships between joint angles and end-effector positions.

Forward kinematics computes end-effector positions from joint angles, while inverse kinematics determines joint angles required to achieve desired end-effector positions.

:::info
Humanoid Kinematics: The study of motion in humanoid robots without considering the forces that cause the motion. Forward kinematics maps joint angles to end-effector positions; inverse kinematics maps desired positions to required joint angles.
:::

### Locomotion Challenges

Bipedal locomotion presents unique challenges:
- Maintaining balance during dynamic movement
- Managing center of mass position
- Creating stable walking patterns
- Handling external disturbances

:::warning
Safety in Humanoid Locomotion: Humanoid robots have a high center of mass and are prone to falling. Any locomotion control system must include safety mechanisms to prevent damage to the robot and its environment.
:::

---

## Text-based Diagrams

```
Humanoid Robot Structure:
         Head
          |
       Torso
      /     \
   Arm      Arm
   /          \
Hand        Hand

    Hip (Pelvis)
     /         \
  Leg           Leg
   /             \
Foot           Foot
```

## Zero-Moment Point (ZMP) for Balance:
```
Support Polygon (defined by contact points)
   ┌─────────────┐
   │      ZMP    │  ← Center of pressure should stay within
   │    [O]      │     this area for stable walking
   └─────────────┘
```

---

## Python + ROS 2 Code Examples

### Basic Inverse Kinematics Solver for Arm

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point, Pose
from sensor_msgs.msg import JointState
import numpy as np
from math import sqrt, atan2, acos

class HumanoidKinematicsNode(Node):
    def __init__(self):
        super().__init__('humanoid_kinematics_node')
        
        # Publisher for joint commands
        self.joint_publisher = self.create_publisher(JointState, '/joint_commands', 10)
        
        # Subscription for desired end-effector position
        self.pose_subscription = self.create_subscription(
            Pose,
            '/arm_target_pose',
            self.pose_callback,
            10)
        
        # Define arm parameters (simplified 2D planar arm)
        self.upper_arm_length = 0.3  # meters
        self.forearm_length = 0.25   # meters

    def pose_callback(self, msg):
        # Extract desired position (ignoring orientation for this example)
        target_x = msg.position.x
        target_y = msg.position.y
        
        # Solve inverse kinematics for the planar arm
        joint_angles = self.inverse_kinematics_2d(target_x, target_y)
        
        if joint_angles:
            # Publish joint angles
            joint_msg = JointState()
            joint_msg.name = ['shoulder_joint', 'elbow_joint']
            joint_msg.position = [joint_angles[0], joint_angles[1]]
            self.joint_publisher.publish(joint_msg)
            
            self.get_logger().info(f'Moved arm to ({target_x}, {target_y}) with angles ({joint_angles[0]:.2f}, {joint_angles[1]:.2f})')
        else:
            self.get_logger().warn(f'Could not reach position ({target_x}, {target_y})')

    def inverse_kinematics_2d(self, target_x, target_y):
        """
        Solve inverse kinematics for a 2D planar arm with 2 joints.
        Returns (shoulder_angle, elbow_angle) or None if position is unreachable.
        """
        # Calculate distance from origin to target
        dist_sq = target_x**2 + target_y**2
        dist = sqrt(dist_sq)
        
        # Check if target is reachable
        arm_length = self.upper_arm_length + self.forearm_length
        if dist > arm_length:
            return None  # Target is out of reach
        
        if dist < abs(self.upper_arm_length - self.forearm_length):
            return None  # Target is too close (inside arm reach)
        
        # Calculate elbow angle using law of cosines
        cos_elbow = (self.upper_arm_length**2 + self.forearm_length**2 - dist_sq) / (2 * self.upper_arm_length * self.forearm_length)
        elbow_angle = acos(cos_elbow)
        
        # Calculate shoulder angle
        k1 = self.upper_arm_length + self.forearm_length * cos_elbow
        k2 = self.forearm_length * sin(elbow_angle)
        
        shoulder_angle = atan2(target_y, target_x) - atan2(k2, k1)
        
        # Adjust elbow angle to be relative to shoulder
        elbow_angle = pi - elbow_angle  # Convert to joint angle
        
        return (shoulder_angle, elbow_angle)

def sin(x):
    return np.sin(x)

def cos(x):
    return np.cos(x)

def main(args=None):
    rclpy.init(args=args)
    kinematics_node = HumanoidKinematicsNode()
    rclpy.spin(kinematics_node)
    kinematics_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

---

## Real-World Applications

- Humanoid robots for assistance in homes and workplaces
- Humanoid robots for research in human-robot interaction
- Disaster response robots with human-like dexterity
- Space exploration robots for complex manipulation tasks

---

## Exercises

### Exercise 1: Kinematics Implementation
1. Implement forward kinematics for the arm model
2. Extend the inverse kinematics to 3D space

### Exercise 2: Locomotion Simulation
1. Simulate bipedal walking using simple ZMP-based control
2. Implement balance recovery mechanisms for external disturbances

---