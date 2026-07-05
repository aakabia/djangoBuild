from django.contrib import admin

# Register your models here.

from .models import Question, Choice


# class for creating an inline formset for the Choice model to be displayed within the Question model's admin interface.
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3

class QuestionAdmin(admin.ModelAdmin):
    
    # listing fields
    # fields =['pub_date', 'question_text']
    
    # creating field sets to group fields together in the admin interface.
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"],"classes": ["collapse"]}),
    ]
    inlines = [ChoiceInline]
    
    # for customizing admin change list page.
    list_display = ["question_text", "pub_date", "was_published_recently"]
    
    # to add a filter sidebar to the change list page for the Question model in the admin interface.
    # fields used here not methods.
    list_filter = ["pub_date"]
    
    # to add a search box to the change list page for the Question model in the admin interface.
    search_fields = ["question_text"]

admin.site.register(Question,QuestionAdmin)
# admin.site.register(Choice)
# Register the Question model with the admin site to make it accessible through the admin interface.
# admin.site.register(Question)
