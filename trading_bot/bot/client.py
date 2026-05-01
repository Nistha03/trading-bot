# This file is prepared for real Binance API integration.
# Currently not used due to testnet access limitations.

import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

def get_client():
    client = Client(API_KEY, API_SECRET)
    
    # IMPORTANT: Testnet URL
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    
    return client