import csv
import re
import sqlite3

# اسم ملف الـ CSV الذي قمت بتنزيله
csv_file = "products.csv"
# اسم قاعدة البيانات التي سيتم إنشاؤها
db_file = "products.db"

# الاتصال بقاعدة البيانات وإنشاء الجدول
conn = sqlite3.connect(db_file)
cursor = conn.cursor()

# إنشاء الجدول للتوافق مع كود السيرفر الحالي
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS products (
        code TEXT PRIMARY KEY,
        produit TEXT,
        image_name TEXT
    )
"""
)

# قراءة ملف CSV وإدخال البيانات
try:
    with open(csv_file, mode="r", encoding="utf-8") as file:
        # قراءة الأسطر مع مراعاة وجود فواصل داخل دالة IMAGE
        csv_reader = csv.reader(file)

        for row in csv_reader:
            # تخطي السطور الفارغة
            if not row or len(row) < 3:
                continue

            barcode = row[0].strip()
            product_name = row[1].strip()
            raw_image_cell = row[2].strip()

            # استخراج الرابط المباشر فقط من داخل دالة =IMAGE("URL") باستخدام Regex
            # لكي نخزن الرابط الصافي في قاعدة البيانات
            match = re.search(r'https?://[^\s"\',]+', raw_image_cell)
            if match:
                image_url = match.group(0)
            else:
                image_url = raw_image_cell  # إذا كان الرابط مكتوباً كأصلي بدون دالة

            # إدخال البيانات أو تحديثها إذا كان الباركود موجوداً مسبقاً
            cursor.execute(
                """
                INSERT OR REPLACE INTO products (code, produit, image_name)
                VALUES (?, ?, ?)
            """,
                (barcode, product_name, image_url),
            )

    conn.commit()
    print("🎉 تم تحويل الجدول بنجاح وإنشاء قاعدة البيانات products.db!")

except FileNotFoundError:
    print(f"❌ خطأ: لم يتم العثور على الملف {csv_file} في هذا المجلد!")
except Exception as e:
    print(f"❌ حدث خطأ أثناء التحويل: {e}")
finally:
    conn.close()
