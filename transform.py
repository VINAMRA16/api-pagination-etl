import pandas as pd 

def clean_customer_data(raw_data):

    flat_data = []

    for user in raw_data:
        flat_data.append({
            "first_name": user["name"]["first"],
            "last_name": user["name"]["last"],
            "gender": user["gender"],
            "email": user["email"],
            "country": user["location"]["country"],
            "age":user["dob"]["age"]
        })

    df = pd.DataFrame(flat_data)

    df["first_name"] = df["first_name"].str.strip().str.title()
    df["last_name"] = df["last_name"].str.strip().str.title()
    df["country"] = df["country"].str.strip().str.title()

    return df
