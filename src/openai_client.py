import openai
from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel,Field

load_dotenv()
client = OpenAI()

class JobRequirements(BaseModel):
    job_title: str
    required_experience: int
    required_skills:list[str]

new_job = JobRequirements(
    job_title="Software Engineer",
    required_experience=3,
    required_skills = ["Java", "Spring Boot", "MySQL"]
    )

class CandidateMatch(BaseModel):
    candidate_name:str
    match_score: int = Field(ge=0, le=100)
    matching_skills: list[str]
    meets_experience_requirement: bool
    missing_skills: list[str]
    explanation: str

candidate_profile = {
    "name": "Alex",
    "experience": 4,
    "skills": ["Java", "Spring Boot", "Python", "PostgreSQL"]
}

try:
    response = client.responses.parse(
        model = "gpt-6-luna",
        input = [
            {"role": "developer",
            "content": "You are recruiting agent matching candidates to job requirement"
                       "Compare their skills against required skill"
                       "Consider experience requirements"
                       "matching skills and missing skills must contain skills only"
                       "Avoid inventing qualifications"
                       "Explain why the candidate matches or doesnt"
             },
            {"role": "user",
             "content":f"Match the candidate: {candidate_profile} to the job requirement:"
                       f"{new_job.model_dump()}"
             }
        ],
        text_format = CandidateMatch
    )
    print(f"Generated response: {response.output_parsed}")
    print(f"Total tokens: {response.usage.total_tokens}")
    print(f"Input tokens: {response.usage.input_tokens}")
    print(f"Output tokens: {response.usage.output_tokens}")
    print(f"Model: {response.model}")
except openai.AuthenticationError as authentication_error:
    print(f"There was a problem with authenticating your request. Error:{authentication_error} ")
except openai.RateLimitError as rate_limit_error:
    print(f"API rate limit or quota exceeded. Error: {rate_limit_error}")
    print(f"Rate Limit Error Status code: {rate_limit_error.status_code}")
    print(f"Rate limit Error Response: {rate_limit_error.response}")
except openai.APIConnectionError as api_connection_error:
    print(f"Could not connect to the OpenAI API. Error: {api_connection_error}")
except openai.APIStatusError as api_status_error:
    print(f"OpenAI API returned an unsuccessful HTTP status. Error: {api_status_error}")
    print(f"API Status Error Status code: {api_status_error.status_code}")
    print(f"API Status Error Response: {api_status_error.response}")
except openai.APIError as api_error:
    print(f"An unexpected API-related error occurred. Error: {api_error}")
