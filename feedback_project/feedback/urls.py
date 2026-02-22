from django.urls import path
# from . import views
from .views import feedback_view, success, list_feedbacks, feedback_detail, FeedbackListView, registration_view

urlpatterns = [
    path('', feedback_view, name="feedback"),
    path('sucess/', success, name="success"),
    path('feedback/', list_feedbacks, name="list_feedbacks"),
    path('feedback2/', FeedbackListView.as_view(), name="list_feedbacks"),
    path('feedback/<int:id>/', feedback_detail, name="feedback_detail"),
    path('register/', registration_view,  name = "registration_view")
]