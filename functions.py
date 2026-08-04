import requests
from twilio.rest import Client
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

EASTERN = ZoneInfo('America/New_York')


def get_date_range():
    """
    Returns the time range (unix timestamps) of the overnight period to check:
    10pm tonight to 6am tomorrow, in Eastern time.
    :return: dict of a start and end time
    """
    now_et = datetime.now(EASTERN)
    ten_pm = datetime(now_et.year, now_et.month, now_et.day, 22, tzinfo=EASTERN)
    six_am = ten_pm + timedelta(hours=8)
    return {'start': ten_pm.timestamp(), 'end': six_am.timestamp()}


def overnight_low(key, lat, lon, exclude='current,minutely,daily,alerts'):
    """
    Details are available here: https://openweathermap.org/api/one-call-3
    :param lat: latitude, defaults to home
    :param lon: longitude, defaults to home
    :param exclude: call elements not needed
    :param key: api key
    :return: lowest expected overnight temp in °F, or None if no data covers the window
    """
    overnight = get_date_range()

    endpoint = 'https://api.openweathermap.org/data/3.0/onecall?lat={lat}&lon={lon}&exclude={part}&units=imperial&appid={key}'
    resp = requests.get(endpoint.format(lat=str(lat), lon=str(lon), part=exclude, key=key), timeout=10)
    resp.raise_for_status()
    data = resp.json()

    temps = [h['temp'] for h in data['hourly'] if overnight['start'] <= h['dt'] <= overnight['end']]
    return min(temps) if temps else None


def send_text(account_sid, auth_token, body, to_text='+14235780127'):
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        messaging_service_sid='MG9a995c50c70c484d5506c18b784cfd9c',
        body=body,
        to=to_text
    )
    print(message.sid)
