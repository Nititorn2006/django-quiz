from django.shortcuts import render, redirect
from .models import mym_Question


def myf_index(request):
    return redirect("myA_quiz:myu_quiz")


def myf_quiz(request):
    questions = mym_Question.objects.all()
    return render(request, "myA_quiz/quiz.html", {"questions": questions})


def myf_result(request):
    if request.method != "POST":
        return redirect("myA_quiz:myu_quiz")

    questions = mym_Question.objects.all()
    score = 0

    for q in questions:
        answer = request.POST.get(str(q.id))
        for choice in q.mym_choice_set.all():
            if answer == str(choice.id) and choice.is_correct:
                score += 1

    return render(request, "myA_quiz/result.html", {
        "score": score,
        "total": len(questions)
    })