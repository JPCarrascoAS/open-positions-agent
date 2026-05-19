import os
from groq import Groq
from dotenv import load_dotenv

class GroqService:
    def __init__(self, skill: str = "technology_analyst"):
        load_dotenv()
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        skill_path = os.path.join(os.path.dirname(__file__), "skills", f"{skill}.txt")
        self.system_prompt = open(skill_path, "r").read()

    def chat(self, context: str, message: str) -> str:
        user_content = (
            "Job postings data (JSON). Each item may include: title, url, "
            "requirements, responsibilities (string arrays). "
            "Ground your answer in this data; say if something is not present.\n\n"
            f"{context}\n\n"
            "---\n\n"
            f"{message}"
        )
        chat_completion = self.client.chat.completions.create(
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_content},
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.3,
            seed=42,
        )

        return chat_completion.choices[0].message.content
