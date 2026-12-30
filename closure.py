def make_greeter(greeting_word):      # Outer function (packs the lunchbox)

    def say_hi(name):                 # Inner function (carries the lunchbox)

        print(f"{greeting_word}, {name}!")

    return say_hi                     # Returns the inner function
 
morning_hi = make_greeter("Good morning")

evening_hi = make_greeter("Good evening")
 
morning_hi("Prasanna")   # Good morning, Prasanna!

evening_hi("Harshitha")  # Good evening, Harshitha!





 def api_connection(api_url, api_key):

    def call_api(endpoint):

        url = api_url + endpoint

        headers = {
            "Authorization": f"Bearer {api_key}"
        }

        print("API URL:", url)
        print("Headers:", headers)

    return call_api


# Creating API connections
vehicle_api = api_connection(
    "https://api.example.com",
    "ABC123"
)

# Calling different endpoints
vehicle_api("/vehicles")
vehicle_api("/dealers")
vehicle_api("/sales")