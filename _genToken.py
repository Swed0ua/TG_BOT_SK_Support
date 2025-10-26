import requests
from config import Config

redirect_uri = Config.BITRIX24_REDIRECT_URI.replace("/b24Auth", "/handler")

auth_url = f'https://smartkasa.bitrix24.eu/oauth/authorize?client_id={Config.BITRIX24_CLIENT_ID}&redirect_uri={redirect_uri}'
print(f"Перейдіть за цим URL, щоб авторизувати додаток: {auth_url}")

auth_code = input('Введіть код авторизації: ')

token_url = f'https://smartkasa.bitrix24.eu/oauth/token/'

token_data = {
    'grant_type': 'authorization_code',
    'client_id': Config.BITRIX24_CLIENT_ID,
    'client_secret': Config.BITRIX24_CLIENT_SECRET,
    'redirect_uri': redirect_uri,
    'code': auth_code
}

response = requests.post(token_url, data=token_data)

if response.status_code == 200:
    token_info = response.json()
    access_token = token_info['access_token']
    print(f"Токен доступу: {token_info}")
else:
    print(f"Помилка отримання токену доступу: {response.text}")
