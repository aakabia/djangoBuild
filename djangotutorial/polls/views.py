from django.http import HttpResponseRedirect
from django.urls import reverse
from django.shortcuts import render, get_object_or_404
from django.db.models import F 
from django.views import generic 


from .models import Question, Choice 



# Creating Generic views for index detail and result views.
# DetailView is a generic view that displays a detail page for a specific object. It takes a model and a template_name as arguments. The model is the model that the view will display, and the template_name is the name of the template that will be used to render the page.
# ListView is a generic view that displays a list of objects. It takes a model and a template_name as arguments. The model is the model that the view will display, and the template_name is the name of the template that will be used to render the page. The context_object_name is the name of the variable that will be used to access the list of objects in the template. The get_queryset method is used to specify the queryset that will be used to retrieve the objects from the database. In this case, we are ordering the questions by their publication date and limiting the number of questions to 5.
class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.order_by("-pub_date")[:5]

class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        print(request.POST)
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form.
        return render(
            request,
            "polls/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))


class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"
