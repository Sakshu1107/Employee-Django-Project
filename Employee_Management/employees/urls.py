from django.urls import path
from . import views

urlpatterns = [

    # Function Based View
    path('create/', views.employee_create, name='employee_create'),

    # Class Based View
    path('', views.EmployeeListView.as_view(), name='employee_list'),

    path('detail/<int:pk>/', views.EmployeeDetailView.as_view(), name='employee_detail'),

]