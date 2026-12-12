
# Import requests library and create an alias 'r'
import requests as r
import os as o
# Import our own API module
import api as api

# Call the getsapi() function to get the API URL
result = api.getsapi()

try:
    # Send a GET request to the API URL
    response = r.get(result)

    # Convert the API JSON response into Python data
    data = response.json()

    # Access and print the company dictionary
    print(data['company'])

    if o.path.exists("data1.txt"):
      print("file exists")
      with open("data1.txt","w")as file:
       file.write(str(data['company']))
   
    else:
       
       with open("data1.txt","w") as file:
        file.write(str(data['company']))
        print("file created")


# Handle request timeout errors
except r.exceptions.Timeout:
    print("Request timed out. Please try again.")

# Handle internet or connection errors
except r.exceptions.ConnectionError:
    print("Connection error. Please check your internet connection.")

# Handle HTTP errors
except r.exceptions.HTTPError:
    print("HTTP error occurred.")

# Handle other Requests-related errors
except r.exceptions.RequestException:
    print("An error occurred while making the request.")
