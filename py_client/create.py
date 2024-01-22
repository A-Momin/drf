import requests


headers = {'Authorization': 'Bearer ceadc2c26875673051023887387b1dd66435cc03'}
endpoint = "http://localhost:8000/api/products/" 

data = {
    "title": "Product-Tokenize",
    "price": 32.99
}
get_response = requests.post(endpoint, json=data, headers=headers) 
print(get_response.json())