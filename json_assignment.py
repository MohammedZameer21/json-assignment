#Task 1:


import json

#Creating dictionary for user profile
user_profile = {
    "name": "Mohammed Zameer",
    "age": 21,
    "email": "mohammedzameer2106@gmail.com",
    "is_active": True,
    "skills": ["Python", "C Programming", "Data Structures"]
}

# Converting dictionary to JSON string
json_data = json.dumps(user_profile, indent=4)

#Printing JSON string
print(json_data)


#Task 2:


#JSON string
api_response = '{"status": "success", "data": {"user_id": 101, "username": "alex99", "score": 87.5}}'

# Converting JSON string to Python dictionary
parsed_data = json.loads(api_response)

# Extracting required values
username = parsed_data["data"]["username"]
score = parsed_data["data"]["score"]

#Printing results
print("Username:", username)
print("Score:", score)
print(f"User {username} scored {score} points")


#Task 3:


data = '''
{
  "name": "Priya",
  "address": {
    "city": "Bengaluru",
    "state": "Karnataka",
    "zip": "560001"
  }
}
'''

user = json.loads(data)

print("City:", user["address"]["city"])
print("Zip Code:", user["address"]["zip"])

user["address"]["country"] = "India"

print(json.dumps(user, indent=4))

