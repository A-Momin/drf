import requests

endpoint = "http://localhost:8000/api/products/7/update/" 

data = {
    "title": "underware",
    "price": 10.00
}

get_response = requests.put(endpoint, json=data) 
print(get_response.json())