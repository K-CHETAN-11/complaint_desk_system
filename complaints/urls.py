from django.urls import path
from .views import user_complaints, staff_complaints, submit_complaint  # import new view

urlpatterns = [
    path("user/complaints/", user_complaints, name="user_complaints"),
    path("staff/complaints/", staff_complaints, name="staff_complaints"),

    # NEW ROUTE for Submit Complaint Page
    path("submit-complaint/", submit_complaint, name="submit_complaint"),
]
