from django.db import migrations, models


def myf_copy_choices(apps, schema_editor):
    Question = apps.get_model("myA_quiz", "mym_Question")
    Choice = apps.get_model("myA_quiz", "mym_Choice")
    for q in Question.objects.all():
        options = [q.option_a, q.option_b, q.option_c, q.option_d]
        for key, text in zip("ABCD", options):
            Choice.objects.create(question=q, choice_text=text, is_correct=q.correct == key)


class Migration(migrations.Migration):
    dependencies = [("myA_quiz", "0002_examples")]
    operations = [
        migrations.RenameField("mym_question", "text", "question_text"),
        migrations.AlterField("mym_question", "question_text", models.CharField(max_length=300)),
        migrations.CreateModel(
            name="mym_Choice",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("choice_text", models.CharField(max_length=200)),
                ("is_correct", models.BooleanField(default=False)),
                ("question", models.ForeignKey(on_delete=models.CASCADE, to="myA_quiz.mym_question")),
            ],
        ),
        migrations.RunPython(myf_copy_choices),
        migrations.RemoveField("mym_question", "option_a"),
        migrations.RemoveField("mym_question", "option_b"),
        migrations.RemoveField("mym_question", "option_c"),
        migrations.RemoveField("mym_question", "option_d"),
        migrations.RemoveField("mym_question", "correct"),
    ]
