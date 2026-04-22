from telethon import TelegramClient
from datetime import datetime, timedelta
import asyncio
import os

# --- 🔑 SETUP ---
api_id = 0  # Set your API ID here (integer, no quotes)
api_hash = ""  # Set your API hash here
my_channel_id = -1003830668382  # Channel ID as integer

# --- 📡 TARGETS & KEYWORDS ---
channels = ["freelance_ethio", "Maroset", "fetroader", "opportunity_alerts", "oportunity_hub", "afridevacademy", "mikijobsmj", "A2SVOfficial", "zulu_tech", "remote_php_jobs", "remote_frontend_jobs", "remote_ai_jobs", "remotejobss", "josad_software", "theyobby", "work_remotely", "cchellowork", "ethio_upwork"]
keywords = ["web", "website", "php", "react", "system", "app", "flutter", "laravel", "golang", "go", "developer", "software developer", "video editor", "frontend", "backend", "fullstack"]

# --- ⏱️ TIME LOGIC ---
TIME_LOG = "last_check.txt"

def get_start_time():
    # If we have a timestamp from last time, use it
    if os.path.exists(TIME_LOG):
        try:
            with open(TIME_LOG, "r") as f:
                last_time = datetime.fromisoformat(f.read().strip())
                # Cap it: Never look back more than 7 days
                seven_days_ago = datetime.now() - timedelta(days=7)
                return max(last_time, seven_days_ago)
        except (ValueError, IOError) as e:
            print(f"⚠️ Error reading timestamp file: {e}. Defaulting to 7 days ago.")
            return datetime.now() - timedelta(days=7)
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
        print(f"🔍 Checking: @{channel_username}")
        try:
            entity = await client.get_entity(channel_username)
            # We look at messages, but stop if we hit our start_time
            async for message in client.iter_messages(entity, limit=100):
                # Ensure we compare timezone-naive or aware correctly
                msg_date = message.date.replace(tzinfo=None)
                if msg_date < start_time.replace(tzinfo=None):
                    break
                
                if message.text:
                    msg_text = message.text.lower()
                    if any(word in msg_text for word in keywords):
                        print(f"🎯 New Job Found in @{channel_username}! Forwarding...")
                        await client.forward_messages(my_channel_id, message)
                        await asyncio.sleep(1.5) 
        except Exception as e:
            print(f"⚠️ Error in @{channel_username}: {e}")

    save_current_time()
    print("\n✅ Done! Time stamp saved. Next time I will only check new posts.")

async def run_sniper():
    await client.start()
    await main()
    await client.disconnect()

if __name__ == "__main__":
    with client:
        client.loop.run_until_complete(run_sniper())