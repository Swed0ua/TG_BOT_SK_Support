import requests
from config import Config


def formating_text_to_kwiz(txt):

    text_transform = txt.replace('[br]', '\n')
    text_transform = text_transform.replace('[b]', '[')
    text_transform = text_transform.replace(':[/b]', ']:')
    text_transform = text_transform.replace('[/b]', ']')
    
    return text_transform

def send_mess_to_kwiz(txt, chat_id, file=False):

    text_transform = formating_text_to_kwiz(txt)

    if "Якщо будуть питання - ми завжди на зв'язку.\r\n\r\nПідпишіться на групу телеграм або вайбер, щоб отримувати новини." in text_transform:
        send_mess_to_kwiz("/exit", chat_id, False)

    if file:
        text_transform = f'{file}\n{text_transform}'

    print("chat_id", chat_id)
    chat_id_arr = chat_id.split('____')
    channel = chat_id_arr[0]
    chat_id_kwiz = chat_id_arr[-1]

    data = {
        "chat_id":chat_id_kwiz,
        "channel":channel,
        "bot_id":Config.KWIZ_BOT_ID,
        "connector_alias":"b24_entry_point",
        "data":{
            "answer":text_transform
            }
    }
    response = requests.post(Config.KWIZ_API_URL, json=data)
    if response.status_code == 200:
        return True
    
    return False