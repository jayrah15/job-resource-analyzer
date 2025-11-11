"""
Simple test script for Job Resource Analyzer API
Makes a request to /analyze endpoint and prints the response
"""
import requests
import json
import time

# API Configuration
API_URL = "http://localhost:8000"

# Sample resume data
SAMPLE_RESUME = """
Jane Smith
Senior Software Engineer

PROFESSIONAL SUMMARY
5+ years of experience in full-stack development with expertise in Python, 
JavaScript frameworks, and cloud technologies.

TECHNICAL SKILLS
- Programming: Python, JavaScript, TypeScript, SQL
- Frameworks: React, Node.js, FastAPI, Django
- Cloud: AWS (EC2, S3, Lambda), Docker, Kubernetes
- Databases: PostgreSQL, MongoDB, Redis
- Tools: Git, Jenkins, Terraform

EXPERIENCE
Senior Software Engineer | Tech Corp | 2021-Present
- Developed microservices using Python and FastAPI
- Built React-based dashboards
- Managed AWS infrastructure

Software Engineer | StartupCo | 2019-2021
- Full-stack development with Django and React
- Implemented CI/CD pipelines
"""

def test_job_analysis():
    """Test the /analyze endpoint with sample resume data"""
    
    print("=" * 70)
    print("Testing Job Resource Analyzer API")
    print("=" * 70)
    print()
    
    # Prepare request payload
    payload = {
        "resume_data": SAMPLE_RESUME,
        "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
        "number_of_jobs": 2  # Keep it small for faster testing
    }
    
    print("📤 Sending request to /analyze endpoint...")
    print(f"   Jobs to analyze: {payload['number_of_jobs']}")
    print(f"   Jobs page: {payload['jobs_page_url']}")
    print()
    print("⏳ This may take 1-3 minutes...")
    print("   - Extracting skills from resume")
    print("   - Searching for relevant jobs")
    print("   - Analyzing job requirements")
    print("   - Generating learning plans")
    print()
    
    try:
        start_time = time.time()
        
        # Make the API request
        response = requests.post(
            f"{API_URL}/analyze",
            json=payload,
            timeout=300  # 5 minutes timeout
        )
        
        elapsed_time = time.time() - start_time
        
        print(f"⏱️  Request completed in {elapsed_time:.2f} seconds")
        print(f"📊 Response Status: {response.status_code}")
        print()
        
        if response.status_code == 200:
            result = response.json()
            
            print("✅ SUCCESS! Analysis Complete")
            print("=" * 70)
            
            # Print resume skills
            print(f"\n📋 Your Resume Skills ({len(result['resume_skills'])} skills found):")
            print(f"   {', '.join(result['resume_skills'])}")
            
            # Print job analyses
            print(f"\n🎯 Jobs Analyzed: {result['total_jobs_analyzed']}")
            
            for idx, job in enumerate(result['job_analyses'], 1):
                print(f"\n{'─' * 70}")
                print(f"📌 JOB {idx}: {job['job_title']}")
                print(f"{'─' * 70}")
                print(f"   🔗 URL: {job['job_url']}")
                print(f"   💼 Experience Level: {job['experience_level']}")
                
                print(f"\n   📝 Required Skills ({len(job['required_skills'])}):")
                for skill in job['required_skills']:
                    print(f"      • {skill}")
                
                print(f"\n   ✅ Matching Skills ({len(job['matching_skills'])}):")
                if job['matching_skills']:
                    for skill in job['matching_skills']:
                        print(f"      ✓ {skill}")
                else:
                    print("      (None)")
                
                print(f"\n   📚 Skills to Learn ({len(job['skills_to_learn'])}):")
                if job['skills_to_learn']:
                    for skill in job['skills_to_learn']:
                        print(f"      → {skill}")
                else:
                    print("      (None - You have all required skills!)")
                
                # Print learning plan
                print(f"\n   📅 4-Week Learning Plan:")
                for week in job['weekly_plan']:
                    print(f"      Week {week['week']}: {week['focus']}")
                    if week['skills']:
                        print(f"         Skills: {', '.join(week['skills'][:3])}{'...' if len(week['skills']) > 3 else ''}")
                
                # Print top resources
                if job['top_resources']:
                    print(f"\n   🎓 Top Learning Resources ({len(job['top_resources'])}):")
                    for res in job['top_resources'][:3]:  # Show top 3
                        print(f"      📖 {res['title']}")
                        print(f"         Score: {res['relevance_score']}/10")
                        print(f"         {res['url']}")
                        print()
            
            print("=" * 70)
            print("✅ Test completed successfully!")
            
        else:
            print(f"❌ ERROR: Request failed with status {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.Timeout:
        print("❌ ERROR: Request timed out")
        print("   The analysis takes time. You may need to increase the timeout.")
        
    except requests.exceptions.ConnectionError:
        print("❌ ERROR: Could not connect to the API")
        print("   Make sure the server is running at http://localhost:8000")
        print("   Run: python main.py")
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        print(f"   Type: {type(e).__name__}")

def test_health_check():
    """Quick health check test"""
    print("\n🏥 Testing health check endpoint...")
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        if response.status_code == 200:
            health = response.json()
            print(f"   Status: {health['status']}")
            print(f"   OpenAI Key: {'✓' if health['openai_key_configured'] else '✗'}")
            print(f"   Firecrawl Key: {'✓' if health['firecrawl_key_configured'] else '✗'}")
            print(f"   SERP Key: {'✓' if health['serp_key_configured'] else '✗'}")
            return True
        else:
            print(f"   ✗ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Cannot connect to API: {e}")
        return False

if __name__ == "__main__":
    # First check if API is up
    if test_health_check():
        print()
        # Then run the main test
        test_job_analysis()
    else:
        print("\n⚠️  API is not accessible. Please start the server first:")
        print("   python main.py")
        print("   or")
        print("   start_server.bat")

