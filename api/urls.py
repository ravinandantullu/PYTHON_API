from django.urls import path, include
from . import views
urlpatterns = [
    path('users/', views.usersView),
    path('user/<int:pk>', views.userDetailView),
    path('employees/', views.EmployeesView.as_view()),
    path('employees/<int:pk>', views.EmployeesView.as_view()),
]