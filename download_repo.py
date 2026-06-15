import urllib.request
import os

base_url = "https://raw.githubusercontent.com/Clouds-3/NutriPlan-Fitness/main/"
files = [
    "index.html",
    "calories.html",
    "grocery.html",
    "weekly.html",
    "print.html",
    "dark.html",
    "data.js",
    "common.css"
]

os.makedirs("d:\\New folder", exist_ok=True)

for file in files:
    url = base_url + file
    dest = os.path.join("d:\\New folder", file)
    print(f"Downloading {url} to {dest}...")
    try:
        urllib.request.urlretrieve(url, dest)
        print("Success")
    except Exception as e:
        print(f"Failed to download {file}: {e}")
