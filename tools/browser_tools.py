import subprocess

def open_website(url: str):
    if not url.startswith("http"):
        url = "https://" + url
    subprocess.Popen(["xdg-open", url])