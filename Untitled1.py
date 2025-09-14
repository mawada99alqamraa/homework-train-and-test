#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
from sklearn.model_selection import train_test_split

# إنشاء DataSet فيه 40 منتج تجميل مع تعليقات
data = {
    "Product": [
        "Lipstick", "Foundation", "Mascara", "Eyeliner", "Blush",
        "Face Powder", "Concealer", "Makeup Remover", "BB Cream", "CC Cream",
        "Highlighter", "Bronzer", "Eyeshadow Palette", "Lip Gloss", "Setting Spray",
        "Perfume", "Nail Polish", "Makeup Brush Set", "Face Primer", "Compact Powder",
        "Hair Serum", "Shampoo", "Conditioner", "Hair Mask", "Body Lotion",
        "Face Serum", "Moisturizer", "Sunscreen", "Facial Cleanser", "Toner",
        "Hand Cream", "Foot Cream", "Essential Oil", "Body Scrub", "Face Mask",
        "Lip Balm", "Eye Cream", "Anti-Aging Cream", "Hair Spray", "Dry Shampoo"
    ],
    "Review": [
        "جودة ممتازة وثبات طويل", "خفيف على البشرة ويعطي تغطية طبيعية", "يكثف الرموش بشكل جميل",
        "سهل الاستخدام ورسمه دقيق", "لون طبيعي يعطي إشراقة", "يمتص الدهون ويترك البشرة ناعمة",
        "يغطي العيوب بشكل رائع", "يزيل المكياج بسرعة وبدون تهيج", "خفيف ويحمي البشرة",
        "يوحد لون البشرة ويعطي لمعة", "إضاءة جميلة للوجه", "يعطي لون برونزي طبيعي",
        "ألوان متنوعة وسهلة الدمج", "يرطب الشفاه مع لمعة", "يثبت المكياج لساعات طويلة",
        "رائحة فاخرة وثبات عالي", "ألوان جذابة وتجف بسرعة", "فرش عالية الجودة وناعمة",
        "يساعد على ثبات المكياج", "عملي وخفيف بالحقيبة", "يعطي نعومة ولمعان للشعر",
        "ينظف الشعر بعمق", "يرطب الشعر ويمنع التشابك", "يغذي الشعر بعمق", "يرطب البشرة لساعات",
        "يعطي نضارة للبشرة", "ترطيب ممتاز وخفيف", "يحمي من الشمس", "ينظف الوجه بلطف", "ينعش البشرة ويوازنها",
        "يرطب اليدين بسرعة", "يرطب القدمين ويزيل التشققات", "رائحة مهدئة وطبيعية", "ينظف ويرطب الجسم",
        "ينقي البشرة ويعطي إشراقة", "يرطب الشفاه ويحميها", "يقلل الهالات والخطوط", "يشد البشرة ويقلل التجاعيد",
        "يثبت الشعر ويمنحه حجم", "ينظف الشعر بدون ماء بسرعة"
    ]
}

df = pd.DataFrame(data)

# تقسيم البيانات إلى تدريب (70%) واختبار (30%)
train_data, test_data = train_test_split(df, test_size=0.3, random_state=1)

print("بيانات التدريب:")
print(train_data)

print("\nبيانات الاختبار:")
print(test_data)


# In[ ]:





# In[ ]:




