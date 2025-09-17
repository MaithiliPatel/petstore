import requests

# Swagger JSON URL
swagger_url = "http://petstore.swagger.io/v2/swagger.json"

# Download JSON file
response = requests.get(swagger_url)

# Check response status
if response.status_code == 200:
    swagger_data = response.json()
    paths = swagger_data.get("paths", {})
    print("List of Endpoints in Swagger:")
    for endpoint in paths:
        print(endpoint)
else:
    print("Failed to fetch Swagger JSON from URL")

