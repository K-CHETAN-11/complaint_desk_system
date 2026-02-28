from django.urls import path
from . import views

urlpatterns = [
    # Dashboards
    path("user/", views.user_dashboard, name="user_dashboard"),
    path("staff/", views.staff_dashboard, name="staff_dashboard"),
    path("admin/", views.admin_dashboard, name="admin_dashboard"),

    # Admin pages
    path("admin/users/", views.admin_users, name="admin_users"),
    path("admin/staff/", views.admin_staff, name="admin_staff"),

    # Staff actions
    path("admin/staff/add/", views.add_staff, name="add_staff"),
    path("admin/staff/delete/<int:user_id>/", views.delete_staff, name="delete_staff"),

    # User actions
    path("admin/users/delete/<int:user_id>/", views.delete_user, name="delete_user"),
]
