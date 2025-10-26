import threading
import time
from flask import Flask, request, jsonify
from config import Config

from toB24 import confirm_sending_mess, refresh_access_token_full_cycle, send_mess_to_contact_center_b24
from toKweaz import send_mess_to_kwiz

app = Flask(__name__)
    
# отримуємо дані з bitrix24
@app.route('/abba', methods=['POST'])
def bitrixToServer():
    try:    
        data = request.form.to_dict()  # Перетворення даних у словник
        req_event = data['event']
        mess_text = data['data[MESSAGES][0][message][text]']
        chat_id = data['data[MESSAGES][0][chat][id]']
        im_mess_id = data['data[MESSAGES][0][im][message_id]']
        im_chat_id = data['data[MESSAGES][0][im][chat_id]']
        mess_file = False


        if "data[MESSAGES][0][message][files][0][link]" in data:
            mess_file = data["data[MESSAGES][0][message][files][0][link]"]

        im = {
            "message_id":im_mess_id,
            "chat_id":im_chat_id
        }

        print("Received data:", data)

        if req_event == 'ONIMCONNECTORMESSAGEADD':
            result_sending = send_mess_to_kwiz(mess_text, chat_id, mess_file)
    
            if result_sending:
                confirm_sending_mess(im, im_mess_id, chat_id)

        return "Message received", 200
    except Exception as e:
        print(e)
        return "Error in server side", 500

# отримуємо дані з квіз бота
@app.route('/kbotToServer', methods=['POST'])
def kbotToServer():
    try:
        req_json = request.json
        print("req_json", req_json)
        chat_id = req_json['chat_id']
        bot_id = req_json['bot_id']
        user_name = req_json['user_name']
        user_phone = req_json['user_phone']
        text = req_json['text']
        file = req_json['users_file'] if 'users_file' in req_json else False
        channel = req_json['channel'] if 'channel' in req_json else ""

        send_mess_to_contact_center_b24(txt=text, chat_id_kwiz=chat_id, first_name=user_name, phone=user_phone, file=file, channel=channel)
        return "Message received", 200
    except Exception as e:
        print(e)
        return "Error in server side", 500


@app.route('/b24Auth', methods=['GET', 'POST'])
def b24Auth():
    print("code 24Auth")
    return "Message received", 200

def periodic_refresh_token():
    while True:
        refresh_access_token_full_cycle()
        time.sleep(1600)
    

if __name__ == '__main__':
    threading.Thread(target=periodic_refresh_token, daemon=True).start()
    app.run(host=Config.SERVER_HOST, port=Config.SERVER_PORT)  