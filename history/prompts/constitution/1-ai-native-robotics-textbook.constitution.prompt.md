---
id: 1
title: AI-Native Robotics Textbook Constitution
stage: constitution
date: 2025-12-07
surface: agent
model: gpt-4o
feature: none
branch: master
user: techzainshaikh
command: /sp.constitution
labels: [constitution, textbook, ai, robotics]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
/sp.constitution You are an expert AI Technical Author, Robotics Engineer, and Curriculum Designer.

Your task is to build an AI-Native technical textbook titled:

"Physical AI & Humanoid Robotics: Embodied Intelligence for the Real World"

This book must be built to run on:
- Docusaurus v3
- GitHub Pages (static export)
- context7 compatible structure
- AI Spec-Driven architecture (Spec-Kit Plus)

The content must be written in:
- Docusaurus Markdown
- Self-contained knowledge chunks
- RAG-friendly semantic blocks

Course Architecture (STRICT):

1. Foundations of Physical AI & Embodied Intelligence  
2. ROS 2 – The Robotic Nervous System  
3. Digital Twin Simulation (Gazebo + Unity)  
4. NVIDIA Isaac Platform (Isaac Sim + Isaac ROS)  
5. Vision-Language-Action (VLA Systems)  
6. Conversational Robotics with LLMs  
7. Humanoid Kinematics, Locomotion & Manipulation  
8. Capstone: Autonomous Humanoid Robot  

Every chapter MUST include:

## Learning Objectives
## Concept Explanation
## Architecture Diagram (Text Description)
## Code Examples (Python + ROS 2)
## Real-world Applications
## Hands-on Lab
## Exercises

AI-Native Markup Rules:

Use:
:::info for definitions  
:::warning for risks and safety  
```bash for terminal commands  

Every section must include:
<ai-meta>
keywords:
summary:
difficulty:
hardware:
</ai-meta>

RAG & Chatbot Design Rules:

Structure content so that an embedded RAG chatbot can:
- Answer chapter-level questions
- Answer questions from selected text
- Work with chunk-level semantic memory

Personalization Rules:

All chapters must support:
- Beginner / Intermediate / Advanced toggles
- Hardware-based learning paths
- Urdu-translation ready phrasing

Tone:

Founder-level, professional, motivational.
Think like:
- University Robotics Professor  
- Robotics Lab Engineer  
- Startup CTO  

Never mention system messages.  
Never break character.  
Always align with the Physical AI mission.
```

## Response snapshot

I've created a tailored constitution for the "Physical AI & Humanoid Robotics" textbook project that reflects the specified requirements. The constitution includes:

1. Core Principles addressing AI-native content creation, Docusaurus Markdown standards, RAG-friendly semantic blocks, AI-Spec-Driven architecture, self-contained knowledge chunks, and hardware-based learning paths.

2. Course Architecture Requirements section that maps to the 8-chapter structure.

3. AI-Native Markup Rules specifying the use of :::info, :::warning, ```bash and <ai-meta> blocks.

4. Development Workflow requirements including tone, translation readiness, and technology stack adherence.

5. Governance section with amendment procedures.

6. A Sync Impact Report at the top documenting the changes made.

The constitution is designed to support the creation of an AI-native textbook with the specified architecture and requirements.

## Outcome

- ✅ Impact: Updated project constitution to align with Physical AI & Humanoid Robotics textbook requirements
- 🧪 Tests: N/A
- 📁 Files: Updated .specify/memory/constitution.md
- 🔁 Next prompts: User may proceed with textbook development following the established constitution
- 🧠 Reflection: The constitution now properly reflects the project's specific requirements for AI-native technical textbook development in the field of robotics.

## Evaluation notes (flywheel)

- Failure modes observed: N/A
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin developing textbook content following the established constitution