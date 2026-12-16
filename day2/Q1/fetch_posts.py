

import requests
import json

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

posts = response.json()

with open("posts.json", "w") as file:
    json.dump(posts, file, indent=4)

print("Posts fetched successfully!")
print("Data saved to posts.json")
print("Total posts:", len(posts))
