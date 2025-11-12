import os
import dotenv
dotenv.load_dotenv()
from openai import OpenAI

import os
from openai import OpenAI

class OpenAIClient:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate_response(self, prompt, model="gpt-4", max_tokens=1024):
        response = self.client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=max_tokens
        )
        return response.choices[0].message.content.strip() if response.choices else None



# if we want to use the GPT 3.5 model instead
# class OpenAIClient:
#     def __init__(self):
#         self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

#     def generate_response(self, prompt, model="gpt-3.5-turbo", max_tokens=1024):
#         response = self.client.chat.completions.create(
#             model=model,
#             messages=[
#                 {"role": "user", "content": prompt}
#             ],
#             max_tokens=max_tokens
#         )
#         return response.choices[0].message.content.strip() if response.choices else None


# Example usage
# if __name__ == "__main__":
#     obj = OpenAIClient()
#     response = obj.generate_response("Hello, how are you?")
#     print(response)