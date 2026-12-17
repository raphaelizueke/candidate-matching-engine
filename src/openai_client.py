from multiprocessing.context import AuthenticationError

import openai
from openai import OpenAI
from dotenv import load_dotenv
from pyexpat import model

load_dotenv()
client = OpenAI()

try:
    response = client.responses.create(
        model = "gpt-6-luna",
        input = "Explain what an API is in two sentences"
    )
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
    print(f"API Status Error Response: {api_status_error.status_code}")
except openai.APIError as api_error:
    print(f"An unexpected API-related error occurred. Error: {api_error}")



print(response)