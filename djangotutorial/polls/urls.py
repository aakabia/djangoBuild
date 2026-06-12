from django.urls import path

from . import views

# creating URL patterns for the polls app. These patterns map URLs to views. The views are defined in views.py and are responsible for handling the requests and returning responses.
# use the path function to define the URL patterns. The first argument is the URL pattern, the second argument is the view function that will handle the request, and the third argument is an optional name for the URL pattern.
# use <int:question_id> to capture the question_id from the URL and pass it to the view function as an argument.
# other types of path converters include str, slug, uuid, and path. The str converter matches any non-empty string, the slug converter matches any slug string (letters, numbers, underscores, or hyphens), the uuid converter matches a UUID string, and the path converter matches any non-empty string including the path separator (/).

# use namespaces to organize the URL patterns for the polls app. This allows us to refer to the URL patterns in the polls app using the namespace, which is defined in the app_name variable at the top of this file. For example, we can refer to the detail view for a question with id 5 as "polls:detail" in the templates and views.
app_name = "polls"

urlpatterns = [


    # ex: /polls/
    path("", views.index, name="index"),
    # ex: /polls/5/
    path("<int:question_id>/", views.detail, name="detail"),
    # ex: /polls/5/results/
    path("<int:question_id>/results/", views.results, name="results"),
    # ex: /polls/5/vote/
    path("<int:question_id>/vote/", views.vote, name="vote"),

    path("questions/", views.questions, name="questions"),


]