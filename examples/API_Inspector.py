import requests

def inspect_api(url, method="GET", headers=None, data=None):
    """Inspect an API endpoint by sending an HTTP request"""

    print("\n--- Sending HTTP request ---")
    response = requests.request(
        method=method,
        url=url,
        headers=headers,
        json=data,
        timeout=15
    )

    print("\nREQUEST")
    print("Method:", response.request.method)
    print("URL:", response.request.url)

    print("\nRequest headers:")
    for key, value in response.request.headers.items():
        print(f"{key}: {value}")

    print("\nRESPONSE")
    print("Status:", response.status_code)

    print("\nResponse headers:")
    for key, value in response.headers.items():
        print(f"{key}: {value}")

    print("\nResponse body:")
    print(response.text)

    return response

# Prepare get request to inspect the API endpoint
headers = {
    "Accept": "application/json",
    "User-Agent": "MyPythonApp/1.0"
}

host = "jsonplaceholder.typicode.com"
path = "/users/1"

url = f"https://{host}{path}"
# Body can also be read directly from the browser

# Inspect the API endpoint
response = inspect_api(
    url=url,
    headers=headers
)