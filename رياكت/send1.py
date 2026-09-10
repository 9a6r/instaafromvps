from instagrapi import Client
import urllib.parse

cl = Client()

# السيشن السليم بتاعك
raw_session = "237202913%3ARWWnDe8eff6K1j%3A6%3AAYj_z1b3NBnLtEe9Hjga9Wc7E5dVUlffVjEa6upCBg"
session_id = urllib.parse.unquote(raw_session)

cl.login_by_sessionid(session_id)

# أيدي الشات
chat_id = 340282366841710301244259735986239140866

# اسم ملف الصوت الجديد
audio_path = "فاك_يو_انمي.m4a" 

print("جاري إرسال رياكت (فاك يو انمي)...")

# إرسال الصوت كـ Voice Note
cl.direct_send_voice(audio_path, thread_ids=[chat_id])

print("تم الإرسال يا وحش! 🚀 روح شوفه في الشات.")
