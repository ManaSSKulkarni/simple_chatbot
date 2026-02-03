from boltiotai import openai
import os
import sys
from dotenv import load_dotenv

load_dotenv()

while True:
    try:
        openai.api_key = os.environ["OPENAI_API_KEY"]
    except KeyError:
        sys.stderr.write("Add OPENAI_API_KEY in environment variables\n")
        exit(1)

    question = input("Q. ")
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You're a helpful assistant"},
            {"role": "user", "content": question}
        ]
    )

    output = response["choices"][0]["message"]["content"]
    print("A.", output, "\n")
