from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
# from feedback_project.feedback.forms import FeedbackForm
from .forms import *
from django.views.generic import ListView
from django.contrib import messages

# Create your views here.
@login_required
def feedback_view(request):
    if request.method == 'POST':
       print("Name--", request.POST['name'])
       print("request", request.POST)
       form = FeedbackForm(request.POST) # request.POST - body
       if form.is_valid():
           form.save()
           return redirect('success')  # after success go to anther page

    else:
        print("You are here")
        form = FeedbackForm()


    return render(request, 'feedback/form.html', {'form': form})


def success(request):
    return render(request, 'feedback/success.html')

@login_required
def list_feedbacks(request):
    # feedbacks = Feedback.objects.order_by('-created_at')
    # feedbacks = Feedback.objects.all()

    query = request.GET.get('q')
    feedbacks = Feedback.objects.all().order_by('-created_at')

    if query:
        feedbacks = feedbacks.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(message__icontains=query)
        )

    paginator = Paginator(feedbacks, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # return render(request, 'feedback/list.html', {'feedbacks': feedbacks, 'query': query})
    return render(request, 'feedback/list.html', {'page_obj': page_obj, 'query': query})

@login_required
def feedback_detail(request, id):
    feedback = Feedback.objects.get(id=id)
    return render(request, 'feedback/detail.html', {'feedback': feedback})

class FeedbackListView(ListView):
    model = Feedback
    context_object_name = 'feedbacks'
    template_name = 'feedback/list.html'
    ordering = ['-created_at']

def registration_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        # UserCreationForm → Built-in Django form, validates name, password, password confirm
        if form.is_valid():
            form.save()
            messages.success(request, f'Your account has been created! You are now able to log in')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/registration_form.html', {'form': form})