from django.shortcuts import render, redirect
from .models import Employee
from .forms import EmployeeForm

from django.views.generic import ListView
from django.views.generic import DetailView


# Function Based View
def employee_create(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(
        request,
        'employees/employee_form.html',
        {'form': form}
    )


# Class Based View
class EmployeeListView(ListView):
    model = Employee
    template_name = 'employees/employee_list.html'
    context_object_name = 'employees'


class EmployeeDetailView(DetailView):
    model = Employee
    template_name = 'employees/employee_detail.html'
    context_object_name = 'employee'