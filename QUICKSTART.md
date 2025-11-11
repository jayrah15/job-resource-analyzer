# Quick Start Guide

## 🚀 Get Started in 3 Steps

### 1. Install Dependencies (if not already done)

```bash
venv\Scripts\pip.exe install -r requirements.txt
```

### 2. Configure API Keys

Create a `.env` file with your API keys:

```env
OPENAI_API_KEY=sk-...
FIRECRAWL_API_KEY=fc-...
SERP_API_KEY=...
```

### 3. Start the Server

**On Windows:**
```bash
start_server.bat
```

**On macOS/Linux:**
```bash
chmod +x start_server.sh
./start_server.sh
```

**Or manually:**
```bash
venv\Scripts\python.exe -m uvicorn main:app --reload
```

## 🌐 Access the API

- **API Base URL**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

## 📝 Quick Test

### Test with cURL:

```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "Content-Type: application/json" \
  -d "{\"resume_data\": \"Python Developer with 5 years experience. Skills: Python, JavaScript, React, AWS\", \"number_of_jobs\": 2}"
```

### Test with Python:

Run the included test script:
```bash
venv\Scripts\python.exe example_request.py
```

### Test in Browser:

1. Go to http://localhost:8000/docs
2. Click on `/analyze` endpoint
3. Click "Try it out"
4. Fill in the request body
5. Click "Execute"

## 📊 API Request Example

```json
{
  "resume_data": "John Doe\nSoftware Engineer\n\nSKILLS:\n- Python\n- JavaScript\n- React\n- AWS",
  "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
  "number_of_jobs": 3
}
```

## 🎯 What You'll Get Back

- **Resume Skills**: Extracted skills from your resume
- **Job Matches**: Relevant jobs found on the jobs page
- **Skills Gap**: What skills you have vs. what's required
- **Learning Plan**: 4-week preparation roadmap
- **Resources**: Ranked tutorials, docs, and practice materials

## 🔧 Troubleshooting

### Module not found errors?
Make sure you're using the venv Python:
```bash
venv\Scripts\python.exe main.py
```

### API key errors?
Check that your `.env` file is in the project root and contains valid keys.

### Timeout errors?
The analysis takes time (2-5 minutes). Adjust timeout in example_request.py if needed.

## 📚 Learn More

See [README.md](README.md) for full documentation.

## ✨ Key Features

✅ Optimized for **gpt-4o-mini** (cost-effective)  
✅ Automatic skills extraction from resume  
✅ Multiple job analysis in one request  
✅ Personalized learning plans  
✅ Ranked learning resources  
✅ RESTful API with OpenAPI docs  
✅ CORS enabled for web apps  

