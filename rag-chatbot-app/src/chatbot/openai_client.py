import os
import dotenv
dotenv.load_dotenv()
from openai import OpenAI

class OpenAIClient:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate_response(self, prompt, model="gpt-3.5-turbo", max_tokens=1024):
        response = self.client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=max_tokens
        )
        return response.choices[0].message.content.strip() if response.choices else None


# Example usage
# if __name__ == "__main__":
#     obj = OpenAIClient()
#     response = obj.generate_response("Hello, how are you?")
#     print(response)

# Step 1: Import
# import openai
# from openai import OpenAI

# # Step 2: Set your API key (SAFER: use environment variable in production)
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# # Step 3: Define function to ask ChatGPT
# def ask_openai(prompt, model="gpt-3.5-turbo", temperature=0.7, max_tokens=300):
#     try:
#         response = client.chat.completions.create(
#             model=model,
#             messages=[
#                 {"role": "user", "content": prompt}
#             ],
#             temperature=temperature,
#             max_tokens=max_tokens
#         )
#         return response.choices[0].message.content.strip()
#     except Exception as e:
#         return f"Error: {e}"

# # Step 4: Run a prompt
# user_query = input("Ask something: ")
# response = ask_openai(user_query)
# print("\n🔹 OpenAI Response:\n")
# print(response)
