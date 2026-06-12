from django.http import HttpResponse
from django.template import loader
from .models import Question
from django.shortcuts import render, get_object_or_404
from django.http import Http404 


# creating views for the polls app
def index(request):
    return HttpResponse("Hello, world. You're at the polls index.")


def results(request, question_id):
    response = "You're looking at the results of question %s."
    return HttpResponse(response % question_id)


def vote(request, question_id):
    return HttpResponse("You're voting on question %s." % question_id)


# creating a view to display the latest 5 questions in the database with templates

def questions(request):
    template = loader.get_template("polls/index.html")
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    context = {"latest_question_list": latest_question_list}
    return HttpResponse(template.render(context,request))


# using the render function to simplify the code for the questions view. The render function takes the request, the template name, and the context as arguments and returns an HttpResponse object with the rendered template.

def detail(request, question_id):
    try:
        question = Question.objects.get(pk=question_id)
    except Question.DoesNotExist:
        raise Http404("Question does not exist")
    
    return render(request, "polls/detail.html", {"question": question})



# def questions(request):
#     latest_question_list = Question.objects.order_by("-pub_date")[:5]
#     context = {"latest_question_list": latest_question_list}
#     return render(request, "polls/index.html", context)


# def detail(request, question_id):
#     question = get_object_or_404(Question, pk=question_id)
#     return render(request, "polls/detail.html", {"question": question})