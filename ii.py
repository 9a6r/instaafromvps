from instagrapi import Client

cl = Client()

# الـ Session بتاعك
session_id = "27511693873%3A8j3tMX2OCh41yH%3A0%3AAYg6nBp-S71oouW2GNP_-jFHCe54ycpF8ocWUyEj9w"

print("جاري الدخول بالـ Session...")
cl.login_by_sessionid(session_id)

# الـ ID بتاع الشات
chat_id = 340282366841710301244259558686023582930 

# مسار ملف الصوت بعد ما حولناه
audio_path = "react.m4a" 

print("جاري إرسال رياكت Among Us الشرير...")

# إرسال الصوت
cl.direct_send_voice(audio_path, thread_ids=[chat_id])

print("تم الإرسال يا وحش! روح افتح الشات هتلاقي الصوت مبعوت كـ Voice Note 🚀")
