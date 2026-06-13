import requests
from config import BASE_API_URL
import time

def fetch_customer_data():

    all_customers = []
    page = 1
    max_pages = 10

    while page <= max_pages:
        target_url = f"{BASE_API_URL}?results=100&page={page}"

        response = requests.get(target_url)
        response.raise_for_status()

        data = response.json().get('results',[])

        all_customers.extend(data)

        time.sleep(1)

        page += 1

    return all_customers
        

