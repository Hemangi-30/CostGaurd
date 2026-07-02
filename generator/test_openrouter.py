import os
from dotenv import load_dotenv
from litellm import completion

load_dotenv()

resp = completion(
    model="openrouter/anthropic/claude-3-haiku",
    messages=[
        {
            "role": "user",
            "content": "Say hello in 5 words"
        }
    ],
    api_key=os.getenv("OPENROUTER_API_KEY"),
    api_base="https://openrouter.ai/api/v1",
)

print(resp.choices[0].message.content)
print("Tokens:", resp.usage)