from instagrapi import Client
import urllib.parse
import time
import random

cl = Client()

# السيشن السليم بتاعك
raw_session = "237202913%3ARWWnDe8eff6K1j%3A6%3AAYj_z1b3NBnLtEe9Hjga9Wc7E5dVUlffVjEa6upCBg"
session_id = urllib.parse.unquote(raw_session)

print("جاري الدخول للحساب...")
cl.login_by_sessionid(session_id)

# بنجيب الـ ID بتاعك عشان نتجاهل رسايلك أنت
my_user_id = str(cl.user_id)

# أيدي الشات
chat_id = 340282366841710301244259735986239140866

# الرسالة المطلوبة
spam_text = 'الرجاء الرد ب"ستوب" لإيقاف السبام والاجابة عن اسئلتي'

print("بدأنا السبام السريع... (لو حبيت توقفه يدوي اضغط Ctrl+C)")

spam_count = 0

while True:
    # بنشيك على آخر 3 رسايل في الشات
    thread = cl.direct_thread(chat_id, amount=3)
    stop_found = False
    
    for msg in thread.messages:
        # بنفلتر الرسايل عشان نقرأ رسايل الطرف التاني بس
        if str(msg.user_id) != my_user_id:
            text = msg.text.strip() if msg.text else ""
            
            # لو لقينا كلمة ستوب أو stop
            if "ستوب" in text or "stop" in text.lower():
                print("\n🛑 الطرف التاني استسلم وقال ستوب! هنوقف السبام فوراً.")
                stop_found = True
                break
                
    if stop_found:
        break
        
    # لو لسه مقالش ستوب، نبعت رسالة السبام
    try:
        spam_count += 1
        cl.direct_send(spam_text, thread_ids=[chat_id])
        print(f"تم إرسال الرسالة رقم {spam_count}... هنستنى ونشيك تاني.")
        
    except Exception as e:
        print(f"حصلت مشكلة واحنا بنبعت: {e}")
        print("السكربت هيريح دقيقتين عشان انستجرام ميقفلش الحساب...")
        time.sleep(120)
        continue
        
    # التعديل بتاعك: استراحة سريعة بين 6 لـ 14 ثانية
    sleep_time = random.randint(6, 14)
    print(f"هنستنى {sleep_time} ثانية...")
    time.sleep(sleep_time)

print(f"\nانتهت العملية يا وحش! بعتنا {spam_count} رسالة قبل ما يستسلم.")
