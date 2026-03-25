# AI Tools and Prompts Usage Disclosure

In compliance with the technical assessment requirements, this file documents the AI tools and prompts used during the development of this project.

## AI Tool Used

- **Antigravity (by Google DeepMind)**: An agentic AI coding assistant powered by Gemini.

## Prompts and Tasks

### Task 1: Project Documentation and Analysis

**Prompt**: _Write a Readme for the project. It's a technical test._
_(Included the full technical test description for Junior Full Stack Software Engineer at HDR UK)_

**Goal**: To create a professional README that outlines the project requirements, data sources, and technical approach.

### Task 2: Data Structure Analysis (via Tooling)

**Process**: The AI explored the provided JSON data structure using command-line tools (`curl`, `grep`, `jq`) to identify the exact field paths required for the implementation:

- `title`: `metadata.summary.title`
- `description`: `metadata.summary.description`
- `accessServiceCategory`: `metadata.accessibility.access.accessServiceCategory`
- `accessRights`: `metadata.accessibility.access.accessRights`

### Task 3: File Generation

**Process**: The AI generated the `README.md` and this `ai-tool-prompts.md` file based on the initial request and task specifications.

### Task 4: API Architecture and Implementation

**Prompt**: Let's start working bro. We don't need to build a dashboard or fancy frontend. Let's just go with a robust API. So here are a few rules you must follow.

- We're gonna use CLEAN architecture.
- Since there are a whole lot of rows in data, we need pagination. A reusable one. So, we gon need a repository for pagination that can be applied on all routes.
- We need pydantic models for data validation and formatting. For request and reponse models.
- Pydantic model for request include pagination data.
- Response must also include data and pagination data.
- Pydantic model models must be seperate too.
- Structure the project appropriately.

**Process**:

- Designed a comprehensive Clean Architecture structure for FastAPI (`app/api`, `app/services`, `app/infrastructure`, `app/schemas`).
- Created generic Pydantic models for paginated requests and responses (`app/schemas/pagination.py`) as well as strict dataset models ensuring exact output fields (`app/schemas/dataset.py`).
- Built an in-memory cached data fetcher utilizing standard Repository architecture and Service business logic flow to paginate and validate dataset entries robustly.
