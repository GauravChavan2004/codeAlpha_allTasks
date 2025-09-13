import requests
import re

url = "https://www.geeksforgeeks.org/"
response = requests.get(url)

title = re.search(r"<title>(.*?)</title>", response.text, re.IGNORECASE).group(1)

with open("title.txt", "w") as f:
    f.write(f"Title of Webpage : {title}")

print("Title of Web page saved successfully to title.txt ")
