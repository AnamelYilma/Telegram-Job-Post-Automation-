from telethon import TelegramClient
from datetime import datetime, timedelta
import asyncio
import os

# --- 🔑 SETUP ---
api_id = "setNumber here with cote" 
api_hash = "set here "
my_channel_id = "-1003830668382" 

# --- 📡 TARGETS & KEYWORDS ---
channels = ["freelance_ethio", "Maroset", "fetroader", "opportunity_alerts", "oportunity_hub", "afridevacademy", "mikijobsmj", "A2SVOfficial", "zulu_tech", "remote_php_jobs", "remote_frontend_jobs", "remote_ai_jobs", "remotejobss", "josad_software", "theyobby", "work_remotely", "cchellowork", "ethio_upwork"]
keywords = ["web", "website", "php", "react", "system", "app", "flutter", "laravel", "golang", "go", "developer", "software developer", "video editor", "frontend", "backend", "fullstack"]

# --- ⏱️ TIME LOGIC ---
TIME_LOG = "last_check.txt"

def get_start_time():
    # If we have a timestamp from last time, use it
    if os.path.exists(TIME_LOG):
        with open(TIME_LOG, "r") as f:
            last_time = datetime.fromisoformat(f.read().strip())
            # Cap it: Never look back more than 7 days
            seven_days_ago = datetime.now() - timedelta(days=7)
            return max(last_time, seven_days_ago)
    # If first time running, look back 7 days
    return datetime.now() - timedelta(days=7)

def save_current_time():
    with open(TIME_LOG, "w") as f:
        f.write(datetime.now().isoformat())

client = TelegramClient("job_session", api_id, api_hash)

async def main():
    start_time = get_start_time()
    print(f"🚀 Sniper started! Checking messages since: {start_time.strftime('%Y-%m-%d %H:%M')}")
    
    for channel_username in channels:
        print(f"🔍 Checking: {channel_username}")
        try:
            # We look at messages, but stop if we hit our start_time
            async for message in client.iter_messages(channel_username, limit=100):
                # Ensure we compare timezone-naive or aware correctly
                msg_date = message.date.replace(tzinfo=None)
                if msg_date < start_time.replace(tzinfo=None):
                    break
                
                if message.text:
                    msg_text = message.text.lower()
                    if any(word in msg_text for word in keywords):
                        print(f"🎯 New Job Found! Forwarding...")
                        await client.forward_messages(my_channel_id, message)
                        await asyncio.sleep(1.5) 
        except Exception as e:
            print(f"⚠️ Error in {channel_username}: {e}")

    save_current_time()
    print("\n✅ Done! Time stamp saved. Next time I will only check new posts.")

with client:
    client.loop.run_until_complete(main())