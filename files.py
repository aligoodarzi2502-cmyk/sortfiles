import os
import shutil

# مسیر پوشه‌ی فعلی (جایی که برنامه قرار دارد)
base_path = os.getcwd()

# همه فایل‌ها و پوشه‌های داخل مسیر فعلی را می‌گیرد
for file_name in os.listdir(base_path):
    # مسیر کامل فایل
    file_path = os.path.join(base_path, file_name)

    # بررسی اینکه فقط فایل باشد (پوشه نباشد)
    if os.path.isfile(file_path):
        # گرفتن پسوند فایل (مثلاً .jpg یا .txt)
        file_ext = os.path.splitext(file_name)[1].lower().replace('.', '')

        # اگر فایلی بدون پسوند باشد
        if not file_ext:
            file_ext = "بدون_پسوند"

        # ساختن پوشه بر اساس نوع فایل
        folder_path = os.path.join(base_path, file_ext)
        os.makedirs(folder_path, exist_ok=True)

        # مسیر مقصد (داخل پوشه جدید)
        dest_path = os.path.join(folder_path, file_name)

        # انتقال فایل
        shutil.move(file_path, dest_path)

print("✅ مرتب‌سازی فایل‌ها بر اساس نوع با موفقیت انجام شد!")
