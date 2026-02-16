import os
from openai import OpenAI
import asyncio

class MessageHandler:
    def __init__(self, system_prompt):
        self.system_prompt = system_prompt
        
        # Load API key 
        api_key = os.getenv("GOOGLE_API_KEY") 
        if not api_key: 
            raise RuntimeError("GOOGLE_API_KEY environment variable not set") 
        
        # Create OpenAI-compatible client for Gemini 
        self.client = OpenAI( api_key=api_key, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

    async def handle_message(self, message):
        user_prompt = message.content
                
        # 1. Get the response from Gemini
        response = await self.get_openai_response(user_prompt)
        
        # 2. FIX: Discord has a 2000 character limit per message
        limit = 2000
        
        # If the response is short, just send it
        if len(response) <= limit:
            await message.channel.send(response)
        else:
            # If the response is long, split it into chunks
            for i in range(0, len(response), limit):
                chunk = response[i:i + limit]
                if chunk.strip():  # Don't send empty whitespace chunks
                    await message.channel.send(chunk)

    async def get_openai_response(self, user_prompt):
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        print()
        loop = asyncio.get_running_loop()
        response = await loop.run_in_executor(
            None,
            lambda: self.client.chat.completions.create(
                model="gemini-2.0-flash",
                messages=messages
            )
        )
        return response.choices[0].message.content
