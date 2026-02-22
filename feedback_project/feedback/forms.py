from django import forms
from .models import Feedback

# Why ModelForm?
#
# Because it automatically connects form to model.
class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['name', 'email', 'message']