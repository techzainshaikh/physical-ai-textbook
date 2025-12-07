// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  tutorialSidebar: [
    'intro',
    {
      type: 'category',
      label: 'Foundations',
      items: [
        'chapter-1-foundations/index',
      ],
    },
    {
      type: 'category',
      label: 'ROS 2 - The Robotic Nervous System',
      items: [
        'chapter-2-ros2/index',
      ],
    },
    {
      type: 'category',
      label: 'Digital Twin Simulation',
      items: [
        'chapter-3-simulation/index',
      ],
    },
    {
      type: 'category',
      label: 'NVIDIA Isaac Platform',
      items: [
        'chapter-4-nvidia-isaac/index',
      ],
    },
    {
      type: 'category',
      label: 'Vision-Language-Action Systems',
      items: [
        'chapter-5-vla/index',
      ],
    },
    {
      type: 'category',
      label: 'Conversational Robotics',
      items: [
        'chapter-6-conversational/index',
      ],
    },
    {
      type: 'category',
      label: 'Humanoid Kinematics, Locomotion & Manipulation',
      items: [
        'chapter-7-humanoid/index',
      ],
    },
    {
      type: 'category',
      label: 'Capstone: Autonomous Humanoid Robot',
      items: [
        'chapter-8-capstone/index',
      ],
    },
  ],
};

export default sidebars;