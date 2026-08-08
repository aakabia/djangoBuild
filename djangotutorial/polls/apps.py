from django.apps import AppConfig

# This file is used to configure the polls app. It is used to define the name of the app and the default auto field type for the models in the app.
# We point to this file in the INSTALLED_APPS setting in mysite/settings.py to include the polls app in the project.
class PollsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'polls'
