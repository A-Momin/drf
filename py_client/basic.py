import requests, json, sys

# ============================================================================
if "redirect_to_file" in sys.argv:
    try: 
        file_path = "../tmp/outputs.txt"
        file = open(file_path, 'w')
        # Redirect stdout to the file
        sys.stdout = file
    except:
        sys.stdout = sys.__stdout__
        file.close()

# ============================================================================
# ============================================================================


endpoint = "http://localhost:8000/api/"

# Normally 'HTTP Request' returns HTML and 'REST HTTP request' returns JSON object
get_response = requests.post(endpoint, json={"title": "underware", "price": 10})

# print(get_response.text)

## Response object is JSON serializable only if it's JSON-Response
print(get_response.json())



# ============================================================================
if "redirect_to_file" in sys.argv:
    sys.stdout = sys.__stdout__
    file.close()
# ============================================================================