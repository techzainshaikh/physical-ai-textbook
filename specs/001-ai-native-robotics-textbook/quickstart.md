# Quickstart Guide: Physical AI & Humanoid Robotics Textbook

## Getting Started

This guide will help you set up the development environment for the Physical AI & Humanoid Robotics textbook project.

## Prerequisites

- Node.js (v18 or higher)
- Python (v3.11 or higher)
- Git
- Access to OpenAI API (for RAG functionality)
- Access to Qdrant Cloud (for vector storage)
- Access to Neon Serverless Postgres (for user data)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone [repository-url]
cd [repository-name]
```

### 2. Install Frontend Dependencies

```bash
cd book
npm install
```

### 3. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the root of the `api` directory with the following variables:

```env
OPENAI_API_KEY=your_openai_api_key
QDRANT_URL=your_qdrant_cloud_url
QDRANT_API_KEY=your_qdrant_api_key
DATABASE_URL=your_neon_postgres_connection_string
BETTER_AUTH_SECRET=your_auth_secret
BETTER_AUTH_URL=http://localhost:3000
```

### 5. Run the Development Servers

**For the Docusaurus frontend:**

```bash
cd book
npm run start
```

**For the FastAPI backend:**

```bash
cd book/api
uvicorn main:app --reload --port 8000
```

The textbook will be available at `http://localhost:3000` and the API at `http://localhost:8000`.

## Content Creation Workflow

1. Create a new chapter in the `book/docs` directory
2. Follow the required structure with Learning Objectives, Concept Explanation, Code Examples, etc.
3. Add proper frontmatter to the markdown file
4. Update the sidebar configuration in `book/sidebars.js`
5. Test the chapter locally before committing

## Building for Production

```bash
# Build the Docusaurus site
npm run build

# The built site will be in the `build` directory and can be served statically
```

## Deployment

The project is configured for GitHub Pages deployment using GitHub Actions:

1. Push changes to the main branch
2. The GitHub Action workflow will automatically build and deploy the site
3. Monitor the Actions tab for any deployment issues