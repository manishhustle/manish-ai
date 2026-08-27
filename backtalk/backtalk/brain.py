import os
from google import genai

class WarmBrain:
    def __init__(self, model=None, can_use_tool=None, **kwargs):
        self.model = model or "gemini-3.7-flash"
        self.client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        self.history = []

    async def start(self):
        return self

    async def close(self):
        pass

    async def ask_stream(self, text):
        self.history.append({"role": "user", "text": text})

        response = await self.client.aio.models.generate_content(
            model=self.model,
            contents=[
                {"role": "user", "parts": [{"text": x["text"]}]}
                for x in self.history
            ],
        )

        answer = response.text or ""
        self.history.append({"role": "model", "text": answer})

        for sentence in answer.split(". "):
            if sentence:
                yield sentence + ("" if sentence.endswith(".") else ".")

    async def command(self, command):
        return ""
