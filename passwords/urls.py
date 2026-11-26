
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('add/', views.add_password, name='add_password'),

    path('edit/<int:pk>/', views.edit_password, name='edit_password'),

    path('view/<int:pk>/', views.view_password, name='view_password'),

    path('delete/<int:pk>/', views.delete_password, name='delete_password'),

    path('generator/', views.password_generator, name='generator'),
]






# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.dashboard, name='dashboard'),
#     path('register/', views.register_view, name='register'),
#     path('login/', views.login_view, name='login'),
#     path('logout/', views.logout_view, name='logout'),
#     path('add/', views.add_password, name='add_password'),
#     path('view/<int:pk>/', views.view_password, name='view_password'),
#     path('delete/<int:pk>/', views.delete_password, name='delete_password'),
#     path('edit/<int:pk>/', views.edit_password, name='edit_password'), #addddd
#     path('generator/', views.password_generator, name='generator'),
# ]