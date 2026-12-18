import requests

url = "https://api.smith.langchain.com/info"

try:
    response = requests.get(url, timeout=20)
    print("Status:", response.status_code)
    print("Response:", response.text[:500])
except Exception as e:
    print("Error:", repr(e))
