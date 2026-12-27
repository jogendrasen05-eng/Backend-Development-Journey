# Day 01: CRUD Operations

users = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Aman"}
]

# Create: Add a new user
users.append({"id": 3, "name": "Priya"})

# Read: Show all users
print("All users:", users)

# Update: Change the name of user 2
for user in users:
    if user["id"] == 2:
        user["name"] = "Amit"

print("After update:", users)

# Delete: Remove user 1
users = [user for user in users if user["id"] != 1]

print("After delete:", users)