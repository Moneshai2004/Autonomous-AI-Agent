from tools.file_tools import open_downloads, open_file
from tools.browser_tools import open_website
from utils.llm import get_intent

WEBSITE_MAP = {
    "google": "google.com",
    "youtube": "youtube.com",
    "yt": "youtube.com",
    "github": "github.com",
    "gmail": "mail.google.com",
    "chatgpt": "chat.openai.com",
    "stackoverflow": "stackoverflow.com"
}

def handle_command(command: str):
    intent = get_intent(command)

    action = intent.get("action")
    user_input = intent.get("input")

    print(f"[DEBUG] {intent}")

    if action == "open_downloads":
        open_downloads()

    elif action == "open_file":
        open_file(user_input)

    elif action == "open_website":
        if user_input in WEBSITE_MAP:
            open_website(WEBSITE_MAP[user_input])
        else:
            open_website(user_input + ".com")

    else:
        print("Could not understand command")

if __name__ == "__main__":
    while True:
        user_input = input("Enter command: ").strip()
        handle_command(user_input)

