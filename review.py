#!/usr/bin/env python3
"""
AI Code Reviewer
Uses OpenAI API to review a code snippet for security, style, and bugs.
"""
import openai
import sys
import os

openai.api_key = os.getenv("OPENAI_API_KEY", "your-api-key-here")

def review_code(code: str) -> str:
    prompt = f"""Review this code for security, style, bugs, performance:

Code:
```python
{code}
```

Provide concise, actionable feedback."""
    
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "Senior software engineer."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.3
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python review.py <code_file>")
        sys.exit(1)
    
    with open(sys.argv[1], 'r') as f:
        code = f.read()
    
    print("Reviewing code...\n")
    print(review_code(code))
