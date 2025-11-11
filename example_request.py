"""
Example script to test the Job Resource Analyzer API
"""
import requests
import json

# API endpoint
API_URL = "http://localhost:8000"

# Example resume data
resume_data = """
John Doe
Senior Software Engineer

SKILLS:
- Python (5 years)
- JavaScript (4 years)
- React (3 years)
- Node.js (3 years)
- AWS (2 years)
- Docker (2 years)
- PostgreSQL (4 years)
- RESTful APIs
- Git

EXPERIENCE:
Software Engineer at Tech Corp (2020-Present)
- Developed scalable web applications using Python and React
- Implemented microservices architecture with Docker
- Managed AWS infrastructure
"""

# Prepare request payload
payload = {
    "resume_data": resume_data,
    "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
    "number_of_jobs": 3
}

def test_health_check():
    """Test the health check endpoint"""
    print("Testing health check...")
    response = requests.get(f"{API_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_analyze_jobs():
    """Test the job analysis endpoint"""
    print("Testing job analysis...")
    print("This may take a few minutes as it searches and analyzes jobs...\n")
    
    try:
        response = requests.post(
            f"{API_URL}/analyze",
            json=payload,
            timeout=300  # 5 minutes timeout
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Success!")
            print(f"\nTotal Jobs Analyzed: {result['total_jobs_analyzed']}")
            print(f"Your Resume Skills: {', '.join(result['resume_skills'])}")
            
            for idx, job in enumerate(result['job_analyses'], 1):
                print(f"\n{'='*60}")
                print(f"Job {idx}: {job['job_title']}")
                print(f"{'='*60}")
                print(f"URL: {job['job_url']}")
                print(f"Experience Level: {job['experience_level']}")
                print(f"\nRequired Skills: {', '.join(job['required_skills'])}")
                print(f"✅ Matching Skills: {', '.join(job['matching_skills']) if job['matching_skills'] else 'None'}")
                print(f"📚 Skills to Learn: {', '.join(job['skills_to_learn']) if job['skills_to_learn'] else 'None'}")
                
                print(f"\n4-Week Learning Plan:")
                for week in job['weekly_plan']:
                    print(f"  Week {week['week']}: {week['focus']}")
                    print(f"    Skills: {', '.join(week['skills'])}")
                    print(f"    Tasks: {' → '.join(week['tasks'])}")
                
                if job['top_resources']:
                    print(f"\nTop Learning Resources:")
                    for res in job['top_resources'][:3]:
                        print(f"  📚 {res['title']} (Score: {res['relevance_score']}/10)")
                        print(f"     {res['summary']}")
                        print(f"     {res['url']}")
                        print()
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"Response: {response.text}")
    
    except requests.exceptions.Timeout:
        print("❌ Request timed out. The analysis takes time, please wait...")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    print("Job Resource Analyzer API - Test Script")
    print("="*60)
    print()
    
    # Test health check
    test_health_check()
    
    # Test job analysis
    test_analyze_jobs()

