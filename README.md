# TG_BOT_SK_Support - Setup and Autostart Guide

## Overview
Integration service for SmartKasa Telegram Bot Support connecting Bitrix24 and KwizBot systems.

## Files
- Main entry point: `program.py`
- Configuration: `config.py` (reads from `.env`)
- Port: 5000 (default, configurable in `.env`)

---

## Linux/Unix Autostart Setup

### 1. Create systemd service file

```bash
sudo nano /etc/systemd/system/AC_TG_BOT_SK_Support.service
```

### 2. Service file content

**Note**: Update paths below with your actual project directory.

```ini
[Unit]
Description=TG Bot SK Support Service
After=network.target
Wants=network.target

[Service]
Type=simple
User=root
Group=root
WorkingDirectory=/path/to/TG_BOT_SK_Support
Environment=PATH=/path/to/TG_BOT_SK_Support/venv/bin
Environment=PYTHONPATH=/path/to/TG_BOT_SK_Support
ExecStart=/path/to/TG_BOT_SK_Support/venv/bin/python program.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal
SyslogIdentifier=AC_TG_BOT_SK_Support

# Security settings
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ReadWritePaths=/path/to/TG_BOT_SK_Support

[Install]
WantedBy=multi-user.target
```

### 3. Initialize and enable service

```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable autostart
sudo systemctl enable AC_TG_BOT_SK_Support

# Start service
sudo systemctl start AC_TG_BOT_SK_Support

# Check status
sudo systemctl status AC_TG_BOT_SK_Support
```

---

## Service Management Commands

### Start service
```bash
sudo systemctl start AC_TG_BOT_SK_Support
```

### Stop service
```bash
sudo systemctl stop AC_TG_BOT_SK_Support
```

### Restart service
```bash
sudo systemctl restart AC_TG_BOT_SK_Support
```

### Check status
```bash
sudo systemctl status AC_TG_BOT_SK_Support
```

### View logs
```bash
# Follow logs in real-time
sudo journalctl -u AC_TG_BOT_SK_Support -f

# View last 50 log entries
sudo journalctl -u AC_TG_BOT_SK_Support -n 50

# View all logs
sudo journalctl -u AC_TG_BOT_SK_Support
```

---

## Verification

### Check if API is responding
```bash
curl http://localhost:5000/b24Auth
```

### Check if process is running
```bash
ps aux | grep "python program.py"
```

### Check if port is open
```bash
netstat -tulpn | grep 5000
```

### List all services
```bash
sudo systemctl list-units --type=service
```

---

## Manual Start (Development)

```bash
# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Ensure .env file exists with proper configuration
# Copy from .env.example if needed

# Run the service
python program.py
```

---

## Environment Configuration

Create `.env` file with the following variables:

```env
SERVER_HOST=0.0.0.0
SERVER_PORT=5000
SERVER_URL=http://your-server-ip:5000

BITRIX24_CLIENT_ID=your_client_id
BITRIX24_CLIENT_SECRET=your_client_secret
BITRIX24_CONNECTOR_ID=your_connector_id
BITRIX24_LINE_ID=your_line_id
BITRIX24_HOOK_URL=https://your-domain.bitrix24.eu/rest/
BITRIX24_REDIRECT_URI=http://your-server-ip:5000/b24Auth

KWIZ_API_URL=https://engine-smartkasa.kwizbot.io/kw/api/call_node/
KWIZ_BOT_ID=3
```

---

## Project Structure
