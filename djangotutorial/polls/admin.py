from django.contrib import admin

# Register your models here.

from .models import Question

# Register the Question model with the admin site to make it accessible through the admin interface.
admin.site.register(Question)
