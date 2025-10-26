import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SERVER_HOST = os.getenv('SERVER_HOST', '0.0.0.0')
    SERVER_PORT = int(os.getenv('SERVER_PORT', 5000))
    SERVER_URL = os.getenv('SERVER_URL', 'http://localhost:5000')
    
    BITRIX24_CLIENT_ID = os.getenv('BITRIX24_CLIENT_ID', '')
    BITRIX24_CLIENT_SECRET = os.getenv('BITRIX24_CLIENT_SECRET', '')
    BITRIX24_CONNECTOR_ID = os.getenv('BITRIX24_CONNECTOR_ID', '')
    BITRIX24_LINE_ID = os.getenv('BITRIX24_LINE_ID', '')
    BITRIX24_HOOK_URL = os.getenv('BITRIX24_HOOK_URL', '')
    BITRIX24_REDIRECT_URI = os.getenv('BITRIX24_REDIRECT_URI', '')
    
    KWIZ_API_URL = os.getenv('KWIZ_API_URL', '')
    KWIZ_BOT_ID = int(os.getenv('KWIZ_BOT_ID', '3'))

