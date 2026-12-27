# Day 01: Backend Fundamentals

# User data
users = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Aman"},
    {"id": 3, "name": "Priya"}
]

# Backend function
def get_users():
    return users

# Client request
response = get_users()

# Server response
print(response)



# Client request
def client_request():
    return "Give me all users"

# Server response
def server_response(request):
    if request == "Give me all users":
        return users
    else:
        return "Invalid Request"

request = client_request()

response = server_response(request)

print("Client Request:", request)
print("Server Response:", response)