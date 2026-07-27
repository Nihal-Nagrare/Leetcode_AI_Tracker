import os
from dotenv import load_dotenv
import requests

LEETCODE_SESSION = os.getenv("LEETCODE_SESSION")
cookies = {
    "LEETCODE_SESSION": LEETCODE_SESSION
}

username = "Nihal991"
url = "https://leetcode.com/graphql"

query = """ 
query getUserProfile($username:String!){
matchedUser(username:$username){
username
submitStats {
acSubmissionNum {
difficulty
count
}
}
}
}
"""
variables = {
    "username" : username
}
response = requests.post(
    url,
    json={
        "query" : query,
        "variables" : variables
    },
    cookies=cookies
)
if response.status_code == 200 :
    data = response.json()

    stats = data["data"]["matchedUser"]["submitStats"]["acSubmissionNum"]
    print("Username:",username)

    for item in stats:
        print(item["difficulty"],":",item["count"])
else:
    print("Error:",response.status_code)