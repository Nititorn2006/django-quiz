from django.urls import path

from . import views

app_name = "myA_quiz"

urlpatterns = [
    path("", views.myf_index, name="myu_index"),
    path("myu_quiz/", views.myf_quiz, name="myu_quiz"),
    path("myu_result/", views.myf_result, name="myu_result"),
]
