# Research Summary: Physical AI & Humanoid Robotics — AI-Native Technical Textbook

## Decision: Cloud vs Local Simulation Approach
**Rationale**: Selected hybrid approach combining cloud and local options to serve diverse user base. Cloud for accessibility and consistency, local for performance and offline capabilities.
**Alternatives considered**: 
- Pure cloud approach (rejected due to latency concerns and offline access needs)
- Pure local approach (rejected due to hardware requirements and setup complexity)

## Decision: Simulation Engine Selection
**Rationale**: Selected Gazebo for ROS 2 native integration and open-source benefits, with Isaac Sim as supplemental for photorealistic applications where needed.
**Alternatives considered**: 
- Isaac Sim only (rejected due to GPU intensity and accessibility)
- Unity (rejected due to non-native ROS 2 integration)

## Decision: RAG Storage Strategy
**Rationale**: Qdrant Cloud as primary with PostgreSQL fallback for metadata and non-vector storage to balance performance and data integrity.
**Alternatives considered**:
- PostgreSQL vector extensions only (rejected due to performance limitations)
- Multiple vector stores (rejected due to complexity)

## Decision: Authentication Strategy
**Rationale**: Selected Better-Auth for ease of implementation and integration with Docusaurus, while maintaining security best practices.
**Alternatives considered**:
- Custom JWT implementation (rejected due to development time and security concerns)
- Third-party auth providers (rejected due to user privacy and simplicity goals)

## Decision: Deployment Strategy
**Rationale**: GitHub Pages with GitHub Actions for automated deployment to ensure cost-effectiveness and integration with development workflow.
**Alternatives considered**:
- Vercel (rejected due to cost and integration with existing workflow)
- Self-hosted solution (rejected due to maintenance overhead)