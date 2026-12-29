
from django.urls import path
from . import views

urlpatterns = [
    # Main dashboard
    path("", views.dashboard, name="dashboard"),

    # User accounts
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # Email verification
    path(
        "verify-email/<str:token>/",
        views.verify_email,
        name="verify_email"
    ),

    # Password management
    path("add/", views.add_password, name="add_password"),
    path("edit/<int:pk>/", views.edit_password, name="edit_password"),
    path("view/<int:pk>/", views.view_password, name="view_password"),
    path("delete/<int:pk>/", views.delete_password, name="delete_password"),

    # Password generator
    path("generator/", views.password_generator, name="generator"),
]