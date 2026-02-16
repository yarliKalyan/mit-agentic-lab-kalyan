
import os
import asyncio
from openai import OpenAI
from dotenv import load_dotenv

class GeminiTester:
    def __init__(self, system_prompt="You are a helpful assistant."):
        self.system_prompt = system_prompt
        # Load environment variables from .env if present
        load_dotenv()
        # 1. Load API key from environment
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise RuntimeError("GOOGLE_API_KEY environment variable not set")
        # 2. Initialize the OpenAI-compatible client for Gemini
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
        )

    async def get_response(self, user_prompt):
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        loop = asyncio.get_running_loop()
        response = await loop.run_in_executor(
            None,
            lambda: self.client.chat.completions.create(
                model="gemini-2.0-flash",
                messages=messages
            )
        )
        return response.choices[0].message.content

# --- Test Script ---
async def main():
    # Make sure to run: export GOOGLE_API_KEY='your_key_here' in your terminal first
    tester = GeminiTester(system_prompt="You are a polite technical support bot.")
    print("Testing Gemini 1.5 Flash connection...")
    try:
        reply = await tester.get_response("Testing connection. Are you online?")
        print(f"\nGemini Response: {reply}")
    except Exception as e:
        print(f"\n❌ Error encountered: {e}")

if __name__ == "__main__":
    asyncio.run(main())
