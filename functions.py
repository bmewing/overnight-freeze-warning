import requests
from twilio.rest import Client
from datetime import datetime, date


def get_date_range():
    """
    Returns the time range to consider for freezing temperatures
    :return: dict of a start and end time
    """
    midnight = datetime.timestamp(datetime.fromisoformat(str(date.today())))
    ten_pm = midnight + 79200
    six_am = ten_pm + 28800
    return {'start': ten_pm, 'end': six_am}


def overnight_freezing(key, lat, lon, exclude='current,minutely,daily,alerts'):
    """
    Details are available here: https://openweathermap.org/api/one-call-3
    :param lat: latitude, defaults to home
    :param lon: longitude, defaults to home
    :param exclude: call elements not needed
    :param key: api key
    :return:
    """
    overnight = get_date_range()

    endpoint = 'https://api.openweathermap.org/data/3.0/onecall?lat={lat}&lon={lon}&exclude={part}&units=imperial&appid={key}'
    resp = requests.get(endpoint.format(lat=str(lat), lon=str(lon), part=exclude, key=key))
    data = resp.json()

    temp = [data['hourly'][x]['temp'] for x in range(len(data['hourly'])) if
            overnight['start'] <= data['hourly'][x]['dt'] <= overnight['end']]
    warn = True in (ele <= 32 for ele in temp)
    return warn


def send_text(account_sid, auth_token, to_text='+14235780127'):
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        messaging_service_sid='MG9a995c50c70c484d5506c18b784cfd9c',
        body='The temperature is expected to fall below freezing during the night.',
        to=to_text
    )
    print(message.sid)
