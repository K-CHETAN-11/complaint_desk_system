from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Complaint


# ========================= USER COMPLAINTS LIST & CREATION (Old View) =========================
@login_required
def user_complaints(request):
    if request.user.role != "user":
        return redirect("login")

    # Handle complaint submission from the complaints page (if used)
    if request.method == "POST":
        Complaint.objects.create(
            title=request.POST.get("title"),
            category=request.POST.get("category"),
            description=request.POST.get("description"),
            user=request.user,
            status="Pending"
        )
        return redirect("user_complaints")

    # FIXED typo here
    complaints = Complaint.objects.filter(user=request.user)

    return render(request, "user/complaints.html", {
        "complaints": complaints
    })


# ========================= STAFF VIEW (Existing) =========================
@login_required
def staff_complaints(request):
    if request.user.role != "staff":
        return redirect("login")

    complaints = Complaint.objects.filter(assigned_staff=request.user)

    if request.method == "POST":
        complaint_id = request.POST.get("complaint_id")
        status = request.POST.get("status")

        complaint = Complaint.objects.get(id=complaint_id)
        complaint.status = status
        complaint.save()

        return redirect("staff_complaints")

    return render(request, "staff/complaints.html", {
        "complaints": complaints
    })


# ========================= NEW PAGE FOR + SUBMIT COMPLAINT =========================
@login_required
def submit_complaint(request):
    if request.user.role != "user":
        return redirect("login")

    if request.method == "POST":
        Complaint.objects.create(
            title=request.POST.get("title"),
            category=request.POST.get("category"),
            description=request.POST.get("description"),
            user=request.user,
            status="Pending"
        )
        return redirect("user_complaints")   # after submit go to user complaints list

    return render(request, "user/submit_complaint.html")
