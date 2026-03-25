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
`https://raw.githubusercontent.com/HDRUK/hackathon-entity-linkage/refs/heads/dev/fe-implement/app/data/all_datasets.json`

## Proposed Technical Stack

To meet the requirements of a Junior Full Stack role, the recommended stack is:

- **Backend**: FastAPI (Python) to handle data fetching and API endpoints.
- **Data Handling**: `httpx` or `requests` for fetching remote JSON data.

## Features

- **Data Fetching**: Efficiently retrieves the latest metadata from the HDR UK repository.
- **Data Filtering**: Processes the raw JSON to extract only the required fields (`title`, `description`, `accessServiceCategory`, `accessRights`).
- **API Endpoint**: Provides a JSON endpoint for programmatically accessing the filtered data.

## Getting Started

_(If an implementation existed, instructions for running the app would be here)_

1. Clone the repository.
2. Install dependencies.
3. Run the development server.
4. Access the application at `http://localhost:8000`.

## AI Usage Disclosure

As per the assessment requirements, if AI tools were used in the development process, details regarding the tools and prompts used are documented in `ai-tool-prompts.txt`.
