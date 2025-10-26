import requests
import json

SITE_URL = 'https://example.bitrix24.com/rest/'

def get_connector_id():
    return ''

# Функція для активації конектора
def activate_connector(connector_id, line, active_status):
    url = f'{SITE_URL}imconnector.activate'
    payload = {
        'CONNECTOR': connector_id,
        'LINE': int(line),
        'ACTIVE': int(active_status)
    }
    response = requests.post(url, json=payload)
    return response.json()

# Функція для встановлення даних конектора
def set_connector_data(connector_id, line, widget_uri, widget_name):
    url = f'{SITE_URL}imconnector.connector.data.set'
    payload = {
        'CONNECTOR': connector_id,
        'LINE': int(line),
        'DATA': {
            'id': f'{connector_id}line{int(line)}',
            'url_im': widget_uri,
            'name': widget_name
        }
    }
    response = requests.post(url, json=payload)
    return response.json()

# Головна частина коду для обробки подій
if __name__ == '__main__':
    connector_id = get_connector_id()  # Функція, що повертає ID конектора
    widget_uri = ''  # URL чату
    widget_name = 'ExampleSiteChatWidget'  # Назва конектора

    # Обробка запиту для активації конектора
    if 'PLACEMENT_OPTIONS' in request.args and request.args['PLACEMENT'] == 'SETTING_CONNECTOR':
        options = json.loads(request.args['PLACEMENT_OPTIONS'])
        result = activate_connector(connector_id, options['LINE'], options['ACTIVE_STATUS'])

        if 'result' in result and widget_uri and widget_name:
            result_widget_data = set_connector_data(connector_id, options['LINE'], widget_uri, widget_name)
            if 'result' in result_widget_data:
                set_line(options['LINE'])
                print('successfully')
        else:
            set_line(options['LINE'])
            print('successfully')

    # Обробка події ONIMCONNECTORMESSAGEADD
    if 'event' in request.args and request.args['event'] == 'ONIMCONNECTORMESSAGEADD' and 'data' in request.args:
        data = json.loads(request.args['data'])
        
        if 'CONNECTOR' in data and data['CONNECTOR'] == connector_id and 'MESSAGES' in data:
            for message in data['MESSAGES']:
                id_mess = save_message(message['chat']['id'], message)
                payload = {
                    'CONNECTOR': connector_id,
                    'LINE': get_line(),
                    'MESSAGES': [
                        {
                            'im': message['im'],
                            'message': {
                                'id': [f'{id_mess}011']
                            },
                            'chat': {
                                'id': message['chat']['id']
                            }
                        }
                    ]
                }
                response_delivery = requests.post(f'{SITE_URL}imconnector.send.status.delivery', json=payload)
