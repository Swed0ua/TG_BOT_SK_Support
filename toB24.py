import time
import json
import requests
from config import Config

def load_tokens():
    with open('tokens.json', 'r') as f:
        return json.load(f)

def save_tokens(token_info):
    with open('tokens.json', 'w') as f:
        json.dump(token_info, f)

def is_token_valid(token_data):
    current_timestamp = time.time()  # Поточний час у вигляді UNIX timestamp
    expires_timestamp = token_data['expires']  # Час закінчення терміну дії токена
    return current_timestamp < expires_timestamp

def getAccessToken():
    token_data = load_tokens()
    is_valid = is_token_valid(token_data)
    
    if not is_valid:
        refresh_access_token_full_cycle()

    return load_tokens()["access_token"]

def get_access_token_auth(auth_code):
    url = 'https://oauth.bitrix.info/oauth/token/'
    payload = {
        'grant_type': 'authorization_code',
        'client_id': Config.BITRIX24_CLIENT_ID,
        'client_secret': Config.BITRIX24_CLIENT_SECRET,
        'code': auth_code,
        'redirect_uri': Config.BITRIX24_REDIRECT_URI
    }
    response = requests.post(url, data=payload)
    return response.json()

def refresh_access_token_auth(refresh_token):
    url = 'https://oauth.bitrix.info/oauth/token/'
    payload = {
        'grant_type': 'refresh_token',
        'client_id': Config.BITRIX24_CLIENT_ID,
        'client_secret': Config.BITRIX24_CLIENT_SECRET,
        'refresh_token': refresh_token
    }
    response = requests.post(url, data=payload)
    return response.json()

def refresh_access_token_full_cycle():
    new_tokens = refresh_access_token_auth(load_tokens()['refresh_token'])
    save_tokens(new_tokens)
    print('refresh_access_token_full_cycle')
    return new_tokens

def send_mess_to_contact_center_b24(txt, chat_id_kwiz, first_name, last_name="", phone="", file=None, channel=""):
    b24_method = 'imconnector.send.messages'
    send_messages_url = f'{Config.BITRIX24_HOOK_URL}{b24_method}'

    if txt == '/start':
        send_mess = f"[b]{first_name}[/b] розпочав чат"
    elif txt == '/exit':
        send_mess = f"[b]{first_name}[/b] завершив чат"
    else:
        send_mess = txt
    
    chat_id = f'{channel}____{chat_id_kwiz}'

    timerr =  int(time.time())
    message_data = [
        {
            "user": {
                "id": chat_id,
                "name": first_name,
                "last_name": last_name,
                # "picture": {
                #     "url": "https://th.bing.com/th/id/R.f09c9697eb7e8633f239f7fb0d578416?rik=viCNrF6UgJIDoA&riu=http%3a%2f%2fahtasty.com%2fwp-content%2fuploads%2f2016%2f03%2fcat-at-work-6-300x200.jpg&ehk=p7fOigHcfUVAfP7faooaYL%2fP%2b7LSQgYb3dAgl9vY1Q0%3d&risl=&pid=ImgRaw&r=0"
                # },
                # "url": "http://212.86.115.229:5000/handler",
                "sex": "male",
                "email": "",
                "phone": phone,
                "skip_phone_validate": "Y"
            },
            "message": {
                "id": timerr,
                "date": timerr,
                "disable_crm": "Y",
                "text": send_mess,
                "files":[{"url":file}]
            },
            "chat": {
                "id": chat_id,
                "name": "KwizBot",
                # "url": "http://212.86.115.229:5000"
            }
        }
    ]

    response = requests.post(
        send_messages_url,
        json={
            'CONNECTOR': Config.BITRIX24_CONNECTOR_ID,
            'LINE': Config.BITRIX24_LINE_ID,
            'MESSAGES': message_data
        },
        headers={'Authorization': f'Bearer {getAccessToken()}'}
    )

    # print('send', response.text)
    if response.status_code == 200:
        print(response.status_code)
    # elif response.status_code == 401: # якщо токен доступу застарів
    #     refresh_access_token_full_cycle()
    #     send_mess_to_contact_center_b24(txt, chat_id, first_name, last_name, phone)
    else:
        print(f"Помилка відправлення повідомлення: {response.status_code}, {response.text}")

def confirm_sending_mess(im, id_mess, chat_id):
    b24_method = 'imconnector.send.status.delivery'
    send_messages_url = f'{Config.BITRIX24_HOOK_URL}{b24_method}'
    mess_data = [
        {
            'im': im,
            'message': {
                'id': [id_mess]
            },
            'chat': {
                'id': chat_id
            }
        }
    ]
    
    data = {
        'CONNECTOR': Config.BITRIX24_CONNECTOR_ID,
        'LINE': Config.BITRIX24_LINE_ID,
        'MESSAGES': mess_data
    }
    response = requests.post(
        send_messages_url,
        json=data,
        headers={'Authorization': f'Bearer {getAccessToken()}'}
    )
    # print('comfirm', response.text)
   
def change_status_open_line(action=1):
    b24_method = 'imconnector.activate'
    send_messages_url = f'{Config.BITRIX24_HOOK_URL}{b24_method}'

    response = requests.post(
        send_messages_url,
        json={
            'CONNECTOR': Config.BITRIX24_CONNECTOR_ID,
            'LINE': Config.BITRIX24_LINE_ID,
            'ACTIVE': action
        },
        headers={'Authorization': f'Bearer {getAccessToken()}'}
    )

    print(response.text)

def update_config_imconnector():
    refresh_access_token_full_cycle()

    b24_method = 'imopenlines.config.update'
    send_messages_url = f'{Config.BITRIX24_HOOK_URL}{b24_method}'

    response = requests.post(
        send_messages_url,
        json={
            'CONNECTOR': Config.BITRIX24_CONNECTOR_ID,
            'CONFIG_ID': Config.BITRIX24_LINE_ID,
            'PARAMS': {
				'LINE_NAME': 'KwizBot',
			}
        },
        headers={'Authorization': f'Bearer {getAccessToken()}'}
    )
    print(response.text)
