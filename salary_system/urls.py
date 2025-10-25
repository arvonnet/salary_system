from django.urls import path, include
from django.contrib import admin
from salary import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    
    # Employee URLs
    path('employees/', views.EmployeeListView.as_view(), name='employee_list'),
    path('employees/<int:pk>/', views.EmployeeDetailView.as_view(), name='employee_detail'),
    path('employees/create/', views.EmployeeCreateView.as_view(), name='employee_create'),
    path('employees/<int:pk>/edit/', views.EmployeeUpdateView.as_view(), name='employee_edit'),
    path('employees/<int:pk>/delete/', views.EmployeeDeleteView.as_view(), name='employee_delete'),
    
    # Salary Month URLs
    path('salary-months/', views.SalaryMonthListView.as_view(), name='salary_month_list'),
    path('salary-months/create/', views.SalaryMonthCreateView.as_view(), name='salary_month_create'),
    
    # Salary Input URLs
    path('salary-inputs/', views.SalaryInputListView.as_view(), name='salary_input_list'),
    path('salary-inputs/create/', views.SalaryInputCreateView.as_view(), name='salary_input_create'),
    path('salary-inputs/<int:pk>/edit/', views.SalaryInputUpdateView.as_view(), name='salary_input_edit'),
    
    # Salary Output URLs
    path('salary-outputs/', views.SalaryOutputListView.as_view(), name='salary_output_list'),
    path('salary-outputs/<int:pk>/', views.SalaryOutputDetailView.as_view(), name='salary_output_detail'),
    path('salary-outputs/<int:pk>/pdf/', views.salary_slip_pdf, name='salary_slip_pdf'),
    
    # Calculation URLs
    path('calculate/<int:month_id>/', views.calculate_salaries, name='calculate_salaries'),
    path('bulk-calculate/', views.bulk_calculate_salaries, name='bulk_calculate_salaries'),
    
    # Export URLs
    path('export/<int:month_id>/', views.export_salary_data, name='export_salary_data'),
    
    # API URLs
    path('api/calculate/', views.api_salary_calculation, name='api_salary_calculation'),
]