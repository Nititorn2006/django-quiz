from django.db import migrations


def myf_examples(apps, schema_editor):
    Question = apps.get_model("myA_quiz", "mym_Question")
    for text, a, b, c, d, key in [
        ("Django ใช้ภาษาใดเป็นหลัก?", "Java", "Python", "PHP", "C++", "B"),
        ("ไฟล์ใดใช้กำหนดเส้นทาง URL ของแอป?", "models.py", "admin.py", "views.py", "urls.py", "D"),
        ("ส่วนใดใช้กำหนดโครงสร้างข้อมูลในฐานข้อมูล?", "Model", "View", "Template", "URL", "A"),
        ("คำสั่งใดใช้เปิดเซิร์ฟเวอร์สำหรับพัฒนา?", "python manage.py migrate", "python manage.py shell", "python manage.py runserver", "python manage.py startapp", "C"),
        ("ถ้าต้องการดึงคำถามทั้งหมดผ่าน ORM ต้องใช้คำสั่งใด?", "mym_Question.objects.first()", "mym_Question.objects.all()", "mym_Question.objects.count()", "mym_Question.objects.last()", "B"),
    ]:
        Question.objects.create(text=text, option_a=a, option_b=b, option_c=c, option_d=d, correct=key)


class Migration(migrations.Migration):
    dependencies = [("myA_quiz", "0001_initial")]
    operations = [migrations.RunPython(myf_examples)]
