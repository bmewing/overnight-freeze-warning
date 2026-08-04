import os
from functions import overnight_low, send_text
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.environ['weather_key']
auth_token = os.environ['twilio_auth_token']
account_sid = os.environ['twilio_account_sid']
lat = os.environ['lat']
lon = os.environ['lon']


low = overnight_low(key=API_KEY, lat=lat, lon=lon)
print(low)
if low is not None:
    _ = send_text(account_sid=account_sid, auth_token=auth_token,
                  body=f"Tonight's low is expected to be {low:.0f}°F.")
