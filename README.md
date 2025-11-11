# Job Resource Analyzer API

A FastAPI application that analyzes job postings and generates personalized preparation plans based on your resume. Optimized to use **gpt-4o-mini** for cost-effective analysis.

## Features

- 📄 **Resume Skills Extraction**: Automatically extracts technical skills from your resume
- 🔍 **Job Search**: Searches for relevant jobs on specified job boards
- 📊 **Skills Gap Analysis**: Compares your skills with job requirements
- 📅 **4-Week Learning Plan**: Generates a personalized weekly preparation plan
- 📚 **Learning Resources**: Finds and ranks relevant tutorials, documentation, and practice exercises
- 🐳 **Docker Support**: Full containerization with Docker and Docker Compose

## 🐳 Quick Start with Docker (Recommended)

The easiest way to run the application is using Docker:

```bash
# 1. Copy environment template
cp .env.example .env

# 2. Edit .env and add your API keys
# (Use your favorite text editor)

# 3. Build and run with Docker Compose
docker-compose up --build
```

That's it! The API will be available at **http://localhost:8000/docs**

For detailed Docker instructions, see [DOCKER.md](DOCKER.md)

## Prerequisites

- Python 3.8+
- OpenAI API key
- Firecrawl API key
- SerpAPI key

## Installation Options

### Option 1: Docker (Recommended) 🐳

See the [Quick Start with Docker](#-quick-start-with-docker-recommended) section above or [DOCKER.md](DOCKER.md) for full details.

### Option 2: Local Python Installation

1. **Clone or navigate to the project directory**

2. **Create and activate virtual environment**:
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Create a `.env` file** in the project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
FIRECRAWL_API_KEY=your_firecrawl_api_key_here
SERP_API_KEY=your_serp_api_key_here
```

## Running the Application

### Start the FastAPI server:

```bash
# On Windows
python main.py

# Or use uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

### Access the Interactive API Documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### 1. Health Check
```http
GET /health
```

Returns the health status and API key configuration status.

**Response:**
```json
{
  "status": "healthy",
  "openai_key_configured": true,
  "firecrawl_key_configured": true,
  "serp_key_configured": true
}
```

### 2. Analyze Jobs
```http
POST /analyze
```

Analyzes jobs based on your resume and generates preparation plans.

**Request Body:**
```json
{
  "resume_data": "Your full resume text here...",
  "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
  "number_of_jobs": 3
}
```

**Parameters:**
- `resume_data` (required): Your resume text content
- `jobs_page_url` (optional): URL of the jobs page to search
  - Default: `https://www.google.com/about/careers/applications/jobs/results`
- `number_of_jobs` (optional): Number of jobs to analyze (1-10)
  - Default: `3`

**Response:**
```json
{
  "total_jobs_analyzed": 3,
  "resume_skills": ["Python", "JavaScript", "React", "..."],
  "job_analyses": [
    {
      "job_title": "Senior Software Engineer",
      "job_url": "https://...",
      "experience_level": "5+ years",
      "required_skills": ["Python", "AWS", "Docker"],
      "matching_skills": ["Python"],
      "skills_to_learn": ["AWS", "Docker"],
      "weekly_plan": [
        {
          "week": 1,
          "focus": "Fundamentals",
          "skills": ["AWS", "Docker"],
          "tasks": ["Study core concepts", "Complete basic tutorials"]
        }
      ],
      "top_resources": [
        {
          "category": "Tutorials",
          "title": "AWS Tutorial for Beginners",
          "url": "https://...",
          "relevance_score": 9,
          "summary": "Comprehensive guide...",
          "usefulness": "Great for learning AWS basics"
        }
      ]
    }
  ]
}
```

## Usage Examples

### Using cURL:

```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "resume_data": "Your resume text...",
    "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
    "number_of_jobs": 3
  }'
```

### Using Python:

```python
import requests

# Prepare your resume data
resume_data = """
Your Name
Your Title

SKILLS:
- Python
- JavaScript
- React
...
"""

# Make the request
response = requests.post(
    "http://localhost:8000/analyze",
    json={
        "resume_data": resume_data,
        "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
        "number_of_jobs": 3
    }
)

result = response.json()
print(f"Analyzed {result['total_jobs_analyzed']} jobs")
```

### Using the Test Script:

Run the included test script:

```bash
python example_request.py
```

## Original CLI Version

The original command-line version is available in `job_resource_agent.py` and can be run with:

```bash
python job_resource_agent.py
```

## Cost Optimization

This application uses **gpt-4o-mini** instead of larger models (gpt-4o or o1-preview) to significantly reduce API costs while maintaining quality results:

- **Resume analysis**: Uses gpt-4o-mini for skill extraction
- **Resource ranking**: Uses gpt-4o-mini for learning resource curation
- **Optimized prompts**: Clear, concise prompts designed for mini model efficiency

## Notes

- The analysis may take a few minutes depending on the number of jobs requested
- Ensure all API keys are properly configured in the `.env` file
- The default timeout for requests is 5 minutes
- Rate limits apply based on your API subscription plans

## Error Handling

The API provides detailed error messages for common issues:

- **400**: Invalid request (missing resume data or invalid parameters)
- **404**: No jobs found matching your skills
- **500**: Server error (API key issues, external service failures)

## License

MIT License

