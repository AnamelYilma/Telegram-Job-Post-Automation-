@echo off
echo Creating virtual environment...
python -m venv venv

echo Activating environment...
call venv\Scripts\activate

echo Installing Telethon...
pip install telethon

echo Creating collector.py...

(
echo from telethon import TelegramClient
echo from datetime import datetime, timedelta
echo import json, os
echo.
echo api_id = 31988704
echo api_hash = "3f27b247570bf496134391b108a6aa0d"
echo.
echo client = TelegramClient("job_session", api_id, api_hash)
echo.
echo channels = ["channel1", "channel2"]
echo keywords = ["web developer", "frontend", "backend", "react", "remote"]
echo.
echo STATE_FILE = "last_run.json"
echo JOB_FILE = "jobs.json"
echo.
echo def get_last_run():
echo     if os.path.exists(STATE_FILE):
echo         with open(STATE_FILE, "r") as f:
echo             return datetime.fromisoformat(json.load(f)["last_run"])
echo     else:
echo         return datetime.now() - timedelta(days=7)
echo.
echo def save_last_run(time):
echo     with open(STATE_FILE, "w") as f:
echo         json.dump({"last_run": time.isoformat()}, f)
echo.
echo async def main():
echo     await client.start()
echo     since_time = get_last_run()
echo     now_time = datetime.now()
echo     collected_jobs = []
echo.
echo     for channel in channels:
echo         async for message in client.iter_messages(channel):
echo             if message.date < since_time:
echo                 break
echo             if message.text:
echo                 text = message.text.lower()
echo                 if any(word in text for word in keywords):
echo                     collected_jobs.append({
echo                         "date": str(message.date),
echo                         "channel": channel,
echo                         "content": message.text
echo                     })
echo.
echo     if collected_jobs:
echo         try:
echo             with open(JOB_FILE, "r") as f:
echo                 old_jobs = json.load(f)
echo         except:
echo             old_jobs = []
echo.
echo         old_jobs.extend(collected_jobs)
echo.
echo         with open(JOB_FILE, "w") as f:
echo             json.dump(old_jobs, f, indent=4)
echo.
echo     save_last_run(now_time)
echo     print("Collected:", len(collected_jobs))
echo     await client.disconnect()
echo.
echo with client:
echo     client.loop.run_until_complete(main())
) > collector.py

echo Setup complete!
pause