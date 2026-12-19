def classify_request(user_text):

    text = user_text.lower()


    image_keywords = [
        "عکس",
        "تصویر",
        "نقاشی",
        "image",
        "photo"
    ]


    coding_keywords = [
        "کد",
        "برنامه",
        "پایتون",
        "python",
        "code"
    ]


    for word in image_keywords:
        if word in text:
            return "image"


    for word in coding_keywords:
        if word in text:
            return "coding"


    return "text"