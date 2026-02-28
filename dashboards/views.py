from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from complaints.models import Complaint
from accounts.models import User


# =========================
# USER DASHBOARD
# =========================
@login_required
def user_dashboard(request):
    if request.user.role != "user":
        return redirect("login")

    complaints = Complaint.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(request, "user/dashboard.html", {
        "complaints": complaints
    })


# =========================
# STAFF DASHBOARD
# =========================
@login_required
def staff_dashboard(request):
    if request.user.role != "staff":
        return redirect("login")

    complaints = Complaint.objects.filter(
        assigned_staff=request.user
    ).order_by("-created_at")

    return render(request, "staff/dashboard.html", {
        "complaints": complaints
    })


# =========================
# ADMIN DASHBOARD
# =========================
@login_required
def admin_dashboard(request):
    if request.user.username.lower() != "admin":
        return redirect("login")

    total = Complaint.objects.count()
    pending = Complaint.objects.filter(status="Pending").count()
    in_progress = Complaint.objects.filter(status="In Progress").count()
    resolved = Complaint.objects.filter(status="Resolved").count()

    complaints = Complaint.objects.all().order_by("-id")
    staff_users = User.objects.filter(role="staff")

    if request.method == "POST":
        complaint_id = request.POST.get("complaint_id")
        staff_id = request.POST.get("staff_id")

        complaint = get_object_or_404(Complaint, id=complaint_id)
        complaint.assigned_staff_id = staff_id
        complaint.status = "In Progress"
        complaint.save()

        messages.success(request, "Complaint assigned successfully")
        return redirect("admin_dashboard")

    return render(request, "admin/dashboard.html", {
        "total": total,
        "pending": pending,
        "in_progress": in_progress,
        "resolved": resolved,
        "recent_complaints": complaints,
        "staff_users": staff_users,
    })


# =========================
# ADMIN USERS
# =========================
@login_required
def admin_users(request):
    if request.user.username.lower() != "admin":
        return redirect("login")

    users = User.objects.exclude(role="admin")

    if request.method == "POST":
        User.objects.create_user(
            username=request.POST.get("username"),
            password=request.POST.get("password"),
            role=request.POST.get("role")
        )
        messages.success(request, "User created successfully")
        return redirect("admin_users")

    return render(request, "admin/users.html", {
        "users": users
    })


# =========================
# DELETE USER (ADMIN)
# =========================
@login_required
def delete_user(request, user_id):
    if request.user.username.lower() != "admin":
        return redirect("login")

    user = get_object_or_404(User, id=user_id)

    # Safety: prevent deleting admin
    if user.role == "admin":
        messages.error(request, "Admin user cannot be deleted.")
        return redirect("admin_users")

    user.delete()
    messages.success(request, "User deleted successfully")
    return redirect("admin_users")


# =========================
# ADMIN STAFF LIST
# =========================
@login_required
def admin_staff(request):
    if request.user.username.lower() != "admin":
        return redirect("login")

    staff_users = User.objects.filter(role="staff")

    staff_data = []
    for staff in staff_users:
        complaint = (
            Complaint.objects
            .filter(assigned_staff=staff)
            .select_related("user")
            .first()
        )

        staff_data.append({
            "user": staff,
            "complaint": complaint
        })

    return render(request, "admin/staff.html", {
        "staff": staff_data
    })


# =========================
# ADD STAFF
# =========================
@login_required
def add_staff(request):
    if request.user.username.lower() != "admin":
        return redirect("login")

    if request.method == "POST":
        name = request.POST.get("name").strip()
        parts = name.split()

        User.objects.create_user(
            username=request.POST.get("username"),
            email=request.POST.get("email"),
            password=request.POST.get("password"),
            first_name=parts[0],
            last_name=" ".join(parts[1:]) if len(parts) > 1 else "",
            role="staff"
        )

        messages.success(request, "Staff created successfully")
        return redirect("admin_staff")

    return redirect("admin_staff")


# =========================
# DELETE STAFF
# =========================
@login_required
def delete_staff(request, user_id):
    if request.user.username.lower() != "admin":
        return redirect("login")

    staff_user = get_object_or_404(User, id=user_id, role="staff")
    staff_user.delete()

    messages.success(request, "Staff deleted successfully")
    return redirect("admin_staff")
