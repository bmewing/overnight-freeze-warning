import os
from functions import overnight_freezing, send_text
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.environ['weather_key']
auth_token = os.environ['twilio_auth_token']
account_sid = os.environ['twilio_account_sid']
lat = os.environ['lat']
lon = os.environ['lon']


ofw = overnight_freezing(key=API_KEY, lat=lat, lon=lon)
print(ofw)
_ = send_text(account_sid=account_sid, auth_token=auth_token)
