from tools.file_tools import open_downloads,open_file
from tools.browser_tools import open_website
 
from tools.file_tools import open_downloads, open_file
from tools.browser_tools import open_website

from tools.file_tools import open_downloads, open_file
from tools.browser_tools import open_website

def handle_command(command: str):
    command = command.lower().strip()

    # DOWNLOADS
    if any(word in command for word in ["download", "downloads"]):
        open_downloads()

    # YOUTUBE (keep special case)
    elif any(word in command for word in ["youtube", "yt"]):
        open_website("youtube.com")

    # OPEN FILE
    elif "open file" in command:
        filename = command.split("open file", 1)[1].strip()
        open_file(filename)

    # OPEN ANY WEBSITE
    elif command.startswith("open"):
        site = command.replace("open", "").strip()

        if site:
            domain = site.replace(" ", "") + ".com"
            open_website(domain)
        else:
            print("Please specify a website")

    else:
        print("Command not recognized")

if __name__ == "__main__":
    while True:
        user_input = input("Enter command: ").strip()
        handle_command(user_input)

