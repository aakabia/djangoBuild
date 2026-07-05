from django.db import models
from django.contrib import admin
from django.utils import timezone
import datetime

# Create your models here.
class Question(models.Model):
    
   

    def __str__(self):
        return self.question_text
    
    # decorator to customize the display of the was_published_recently method in the admin interface.
    @admin.display(
        boolean=True,
        ordering="pub_date",
        description="Published recently?",
    )
    def was_published_recently(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.pub_date <= now
    
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published") # date published is a what the filed be displayed in the admin interface instead of pub_date.


class Choice(models.Model):

    def __str__(self):
        return self.choice_text
    
    

    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)



