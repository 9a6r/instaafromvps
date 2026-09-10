from instagrapi import Client
import urllib.parse
import time
import random

cl = Client()

# السيشن الجديد اللي لسه مجربينه وشغال تمام
raw_session = "237202913%3AOkukS9kkXQV1Qx%3A14%3AAYgGx30px0CJtywdFL9rL46wjQru3u-Ge4SAuxEL9A"
session_id = urllib.parse.unquote(raw_session)

print("جاري الدخول للحساب...")
cl.login_by_sessionid(session_id)

my_user_id = str(cl.user_id)
chat_id = 340282366841710301244259735986239140866

print("جاري سحب تاريخ الشات بالكامل (الخطوة دي ممكن تاخد شوية وقت عشان بتجيب القديم)...")
# بنسحب عدد كبير (10,000) عشان نجيب الشات من أوله
thread = cl.direct_thread(chat_id, amount=10000)

# بنفلتر عشان نطلع رسايلك أنت بس
my_messages = [msg for msg in thread.messages if str(msg.user_id) == my_user_id]

print(f"لقينا {len(my_messages)} رسالة بتاعتك في الشات ده.")
print("هنبدأ المسح واحدة واحدة عشان الأمان... (تقدر تسيبه شغال مع نفسه)")

deleted_count = 0

for msg in my_messages:
    try:
        print(f"جاري مسح رسالة... (ID: {msg.id})")
        cl.direct_message_unsend(msg.id)
        deleted_count += 1
        
        # استراحة عشوائية بين 5 لـ 12 ثانية
        sleep_time = random.randint(5, 12)
        print(f"مسحنا {deleted_count} رسالة.. هنستنى {sleep_time} ثواني...")
        time.sleep(sleep_time)
        
        # بريك أمان كل 20 رسالة
        if deleted_count % 20 == 0:
            rest_time = random.randint(60, 120) # من دقيقة لدقيقتين
            print(f"\n[!] استراحة أمان [!] السكربت هيريح {rest_time} ثانية عشان نتجنب الباند...")
            time.sleep(rest_time)
            
    except Exception as e:
        print(f"\n[X] حصلت مشكلة في مسح الرسالة دي: {e}")
        print("السكربت هيريح دقيقة ويكمل عشان الباند...")
        time.sleep(60)

print(f"\nتمت المهمة بنجاح يا وحش! الشات نضف ومسحنا {deleted_count} رسالة من جذورها. 🧹")
