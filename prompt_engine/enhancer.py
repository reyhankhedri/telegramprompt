def enhance_prompt(prompt, prompt_type):

    enhancements = ""


    if prompt_type == "image":

        enhancements = """
ویژگی‌های تکمیلی:
- سبک بصری حرفه‌ای
- جزئیات بالا
- نورپردازی مناسب
- کیفیت واقع‌گرایانه
"""


    elif prompt_type == "coding":

        enhancements = """
ویژگی‌های تکمیلی:
- کد تمیز و استاندارد
- توضیح بخش‌های مهم کد
- رعایت اصول برنامه نویسی
- مدیریت خطاها
"""


    else:

        enhancements = """
ویژگی‌های تکمیلی:
- ساختار منظم
- لحن مناسب
- پاسخ دقیق و کامل
"""


    return prompt + "\n" + enhancements