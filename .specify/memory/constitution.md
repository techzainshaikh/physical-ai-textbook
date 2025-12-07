<!-- Sync Impact Report:
- Version change: 1.0.0 → 1.1.0
- Modified principles:
  * Principle 1: Foundational Knowledge → AI-Native Content Creation
  * Principle 2: Modular Architecture → Docusaurus Markdown Standards
  * Principle 3: Test-First → RAG-Friendly Semantic Blocks
  * Principle 4: Integration Testing → AI-Spec-Driven Architecture
  * Principle 5: Observability → Self-Contained Knowledge Chunks
  * Principle 6: Personalization → Hardware-Based Learning Paths
- Added sections: Course Architecture Requirements, AI-Native Markup Rules
- Removed sections: None
- Templates requiring updates:
  * .specify/templates/plan-template.md - ⚠ pending
  * .specify/templates/spec-template.md - ⚠ pending
  * .specify/templates/tasks-template.md - ⚠ pending
- Follow-up TODOs: None
-->

# Physical AI & Humanoid Robotics Constitution

## Core Principles

### I. AI-Native Content Creation
All textbook content must follow the AI-Native approach with structured markup that enables RAG (Retrieval-Augmented Generation) and semantic understanding. Each chapter section must be written as self-contained knowledge chunks that can be understood by both humans and AI systems.

### II. Docusaurus Markdown Standards
All content must be written in Docusaurus Markdown format to ensure compatibility with the specified documentation platform. Content must follow the standard Docusaurus v3 structure with proper frontmatter, category configurations, and navigation elements.

### III. RAG-Friendly Semantic Blocks
Content must be structured so that embedded RAG chatbots can effectively answer questions at chapter-level, text-level, and chunk-level. Each section must be semantically coherent with clear context and topic boundaries.

### IV. AI-Spec-Driven Architecture (Spec-Kit Plus)
All content and development must follow the AI Spec-Driven architecture using Spec-Kit Plus methodology. Each chapter must be built using spec, plan, tasks, and implementation phases with clear acceptance criteria.

### V. Self-Contained Knowledge Chunks
Every content block must be self-contained with sufficient context to understand independently. This ensures that learners can navigate the material non-linearly and that AI systems can properly index and retrieve specific concepts.

### VI. Hardware-Based Learning Paths
Content must support multiple learning paths including simulation-only, hardware-based, and hybrid approaches. Each chapter must provide clear paths for different hardware configurations and simulation environments.

## Course Architecture Requirements

The textbook must follow the 8-chapter architecture as specified:
1. Foundations of Physical AI & Embodied Intelligence
2. ROS 2 – The Robotic Nervous System
3. Digital Twin Simulation (Gazebo + Unity)
4. NVIDIA Isaac Platform (Isaac Sim + Isaac ROS)
5. Vision-Language-Action (VLA Systems)
6. Conversational Robotics with LLMs
7. Humanoid Kinematics, Locomotion & Manipulation
8. Capstone: Autonomous Humanoid Robot

Each chapter must include the required sections: Learning Objectives, Concept Explanation, Architecture Diagram (Text Description), Code Examples (Python + ROS 2), Real-world Applications, Hands-on Lab, and Exercises.

## AI-Native Markup Rules

Content must use the specified markup conventions:
- :::info for definitions
- :::warning for risks and safety
- ```bash for terminal commands
- <ai-meta> blocks with keywords, summary, difficulty, and hardware tags

## Development Workflow

All content must be developed with:
- Founder-level, professional, motivational tone
- Alignment with the Physical AI mission
- Support for Beginner/Intermediate/Advanced toggles
- Urdu-translation ready phrasing
- Strict adherence to specified technology stack (Docusaurus v3, GitHub Pages, context7)

## Governance

This constitution supersedes all other practices for the Physical AI & Humanoid Robotics textbook project. All amendments must be documented with proper approval and migration plans. All PRs and reviews must verify compliance with these principles. Complexity must be justified and aligned with the overall Physical AI mission.

**Version**: 1.1.0 | **Ratified**: 2025-06-13 | **Last Amended**: 2025-12-07
