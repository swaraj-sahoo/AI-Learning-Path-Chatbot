from openai import OpenAI
from dotenv import load_dotenv

import json
import re
import os

# Load environment variables
load_dotenv()

# API key
api_key = os.getenv("OPENROUTER_API_KEY")

# OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


# Generate Questions
def generate_questions(topic, subtopic):

    prompt = f"""

    Generate EXACTLY 3 beginner-friendly MCQ questions.

    Topic: {topic}
    Subtopic: {subtopic}

    Return ONLY valid JSON.

    Format:

    [
      {{
        "question": "question here",
        "options": ["A", "B", "C", "D"],
        "answer": "correct option"
      }}
    ]

    IMPORTANT:
    - Return ONLY JSON
    - No markdown
    - No explanation
    """

    response = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    text = response.choices[0].message.content.strip()

    # Remove markdown if present
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    questions = json.loads(text)

    return questions


# Generate Roadmap
def generate_roadmap(topic, subtopic, level, weak_areas):

    prompt = f"""

    Create a personalized 4-week learning roadmap.

    Topic: {topic}
    Subtopic: {subtopic}

    Student Level: {level}

    Weak Areas:
    {weak_areas}

    Make roadmap practical and beginner-friendly.
    """

    response = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    roadmap = response.choices[0].message.content

    return roadmap