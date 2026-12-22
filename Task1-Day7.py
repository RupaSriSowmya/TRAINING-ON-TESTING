
import json
# Creating  an array of dictionaries (3 test cases)
test_cases = [
    {
        "ID": "TC001",
        "Title": "Verify login success",
        "Preconditions": "Chrome browser is open",
        "Steps": "Open URL, enter username and password, click login",
        "Expected_Result": "Login success message must appear"
    },
    {
        "ID": "TC002",
        "Title": "Verify login with invalid password",
        "Preconditions": "Chrome browser is open",
        "Steps": "Open URL, enter username and invalid password, click login",
        "Expected_Result": "Error message must appear"
    },
    {
        "ID": "TC003",
        "Title": "Verify login with empty fields",
        "Preconditions": "Chrome browser is open",
        "Steps": "Open URL, leave username and password empty, click login",
        "Expected_Result": "Validation message must appear"
    }
]

# Storing  array of dictionaries in JSON file
with open("test.json", "w") as f:
    json.dump(test_cases, f, indent=2)
print("Data saved successfully")
# Reading data from JSON file
with open("test.json", "r") as f:
    data = json.load(f)
print(data[0]["ID"], data[0]["Title"])
print(data[1]["ID"], data[1]["Title"])
print(data[2]["ID"], data[2]["Title"])
