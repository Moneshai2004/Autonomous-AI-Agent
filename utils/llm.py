import subprocess
import json

def get_intent(command: str):
    prompt = f"""
You are a strict JSON generator.

DO NOT explain.
DO NOT add extra text.
DO NOT use markdown.

ONLY return valid JSON.

Allowed actions:
- open_website
- open_downloads
- open_file

Format:
{{"action":"...", "input":"..."}}

Examples:
Input: open youtube
Output: {{"action":"open_website","input":"youtube"}}

Input: open downloads
Output: {{"action":"open_downloads","input":""}}

Input: open file resume
Output: {{"action":"open_file","input":"resume"}}

Now:

Input: {command}
Output:
"""
    result = subprocess.run(
        ["ollama", "run", "phi3"],
        input=prompt,
        capture_output=True,
        text=True
    )
    output = result.stdout.strip()
    print("[RAW LLM OUTPUT]:", output)

    # Remove markdown if present
    output = output.replace("```json", "").replace("```", "").strip()

    start = output.find("{")
    end = output.rfind("}") + 1

    if start != -1 and end != -1:
        json_str = output[start:end].strip().rstrip(".")
        try:
            return json.loads(json_str)
        except Exception as e:
            print("JSON error:", e)

    return {"action": "unknown", "input": ""}