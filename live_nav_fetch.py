import requests
import pandas as pd

# Dictionary containing Scheme Name and AMFI Code
schemes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

# Loop through each scheme
for scheme_name, scheme_code in schemes.items():

    print("=" * 60)
    print(f"Fetching NAV for: {scheme_name}")

    # Create API URL
    url = f"https://api.mfapi.in/mf/{scheme_code}"

    # Send request to API
    response = requests.get(url)

    # Check response status
    print("Status Code:", response.status_code)

    # If request is successful
    if response.status_code == 200:

        # Convert JSON response to Python dictionary
        data = response.json()

        # Convert NAV history into DataFrame
        df = pd.DataFrame(data["data"])

        # Display first 5 rows
        print("\nFirst 5 Rows:")
        print(df.head())

        # Create file name
        filename = f"data/raw/{scheme_name}.csv"

        # Save CSV
        df.to_csv(filename, index=False)

        print(f"\n{scheme_name}.csv saved successfully!")

    else:
        print(f"Failed to fetch data for {scheme_name}")