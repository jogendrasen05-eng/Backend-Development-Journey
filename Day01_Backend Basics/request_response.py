# Day 01: Request and Response Practice

# Database simulation
users = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Aman"},
    {"id": 3, "name": "Priya"}
]

# Backend function
def handle_request(request):

    # Task 1: GET all users
    if request["method"] == "GET" and request["endpoint"] == "/users":
        return {
            "status": 200,
            "data": users
        }

    # Task 2: POST - Create a new user
    elif request["method"] == "POST" and request["endpoint"] == "/users":
        users.append(request["data"])

        return {
            "status": 201,
            "message": "User created successfully"
        }

    # Task 3: GET a single user
    elif request["method"] == "GET" and request["endpoint"] == "/users/2":

        for user in users:
            if user["id"] == 2:
                return {
                    "status": 200,
                    "data": user
                }

    # Invalid request
    return {
        "status": 404,
        "message": "Not Found"
    }


# Testing GET request
request1 = {
    "method": "GET",
    "endpoint": "/users"
}

print("GET Response:", handle_request(request1))


# Testing POST request
request2 = {
    "method": "POST",
    "endpoint": "/users",
    "data": {"id": 4, "name": "Neha"}
}

print("POST Response:", handle_request(request2))


# Testing single user
request3 = {
    "method": "GET",
    "endpoint": "/users/2"
}

print("Single User:", handle_request(request3))


# Testing invalid endpoint
request4 = {
    "method": "GET",
    "endpoint": "/students"
}

print("Invalid Request:", handle_request(request4))