# HDR UK Technical Test - Junior Full Stack Software Engineer

This project is a technical assessment for the Junior Full Stack Software Engineer position at HDR UK. The goal is to create a web application that processes and displays specific metadata for health data entities.

## Project Overview

The application fetches dataset metadata in JSON format from a remote repository and exposes selected fields to the user.

### Requirements

The application must expose the following information for each dataset:

- **Title**: The name of the dataset.
- **Description**: A brief summary of the dataset's content.
- **Access Service Category**: The category of service used to access the data.
- **Access Rights**: A direct link to the access rights documentation.

### Data Source

Metadata is retrieved from the following primary source:
[Dataset Link](https://raw.githubusercontent.com/HDRUK/hackathon-entity-linkage/refs/heads/dev/fe-implement/app/data/all_datasets.json)

## Proposed Technical Stack

To meet the requirements of a Junior Full Stack role, the recommended stack is:

- **Backend**: FastAPI (Python) to handle data fetching and API endpoints.
- **Data Handling**: `httpx` for fetching remote JSON data.

## Features

- **Data Fetching**: Efficiently retrieves the latest metadata from the HDR UK repository.
- **Data Filtering**: Processes the raw JSON to extract only the required fields (`title`, `description`, `accessServiceCategory`, `accessRights`).
- **API Endpoint**: Provides a JSON endpoint for programmatically accessing the filtered data.

## Getting Started

Follow these steps to set up and run the project locally using [`uv`](https://docs.astral.sh/uv/), the fast Python package installer and resolver.

1. **Clone the repository**:

   ```bash
   git clone https://github.com/sint18/hdr-uk-test
   cd hdr-uk-test
   ```

2. **Install dependencies** (this will use `uv` to sync standard dependencies):

   ```bash
   uv sync
   ```

3. **Run the development server**:

   ```bash
   uv run fastapi dev
   ```

4. **Access the application**:
   - Open `http://127.0.0.1:8000/docs` in your browser to view the interactive API documentation (Swagger UI).
   - Alternatively, query the dataset API directly via `http://127.0.0.1:8000/api/v1/datasets`.

## AI Usage Disclosure

As per the assessment requirements, if AI tools were used in the development process, details regarding the tools and prompts used are documented in `ai-tool-prompts.md`.
