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


endpoint = "http://localhost:8000/"
# endpoint2 = "https://httpbin.org/status/200/"
endpoint2 = "https://httpbin.org/anything"

# Normally 'HTTP Request' returns HTML and 'REST HTTP request' returns JSON object
get_response = requests.get(
    endpoint, 
    data={"form_data": "form_data_value", "price": 10},
    json={"title": "XYZ", "data1": "data1_val"},
    params={"my_param1": "my_param_value1", "my_param2": "my_param_value2"}
)


print(get_response.status_code)
print(get_response.text) # print raw text response
print(get_response.headers)

# HTTP Request -> HTML

# HTML is not convertible into JSON object.
# print(get_response.json()) # --> ERROR !!

# ============================================================================

print("=="*30, "=="*30, sep="\n")

response2 = requests.get(
    endpoint2, 
    # data={"form_data": "form_data_value", "price": 10},
    json={"title": "XYZ", "data1": "data1_val"},
    params={"my_param1": "my_param_value1", "my_param2": "my_param_value2"}
)

print(response2.text)


# ============================================================================
if "redirect_to_file" in sys.argv:
    sys.stdout = sys.__stdout__
    file.close()
# ============================================================================