from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Sum, Count
from .models import Employee, SalaryInput, SalaryOutput, SalaryMonth, Parameter
from .services import SalaryCalculationService
from .pdf_service import SalarySlipPDFService
from .forms import SalaryInputForm, EmployeeForm, SalaryMonthForm, ParameterForm
import json

class EmployeeListView(ListView):
    model = Employee
    template_name = 'salary/employee_list.html'
    context_object_name = 'employees'
    paginate_by = 20

class EmployeeDetailView(DetailView):
    model = Employee
    template_name = 'salary/employee_detail.html'
    context_object_name = 'employee'

class EmployeeCreateView(CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'salary/employee_form.html'
    success_url = reverse_lazy('employee_list')

class EmployeeUpdateView(UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'salary/employee_form.html'
    success_url = reverse_lazy('employee_list')

class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = 'salary/employee_confirm_delete.html'
    success_url = reverse_lazy('employee_list')

class SalaryMonthListView(ListView):
    model = SalaryMonth
    template_name = 'salary/salary_month_list.html'
    context_object_name = 'salary_months'
    ordering = ['-salary_year', '-salary_month']

class SalaryMonthCreateView(CreateView):
    model = SalaryMonth
    form_class = SalaryMonthForm
    template_name = 'salary/salary_month_form.html'
    success_url = reverse_lazy('salary_month_list')

class SalaryInputListView(ListView):
    model = SalaryInput
    template_name = 'salary/salary_input_list.html'
    context_object_name = 'salary_inputs'
    paginate_by = 20

class SalaryInputCreateView(CreateView):
    model = SalaryInput
    form_class = SalaryInputForm
    template_name = 'salary/salary_input_form.html'
    success_url = reverse_lazy('salary_input_list')

class SalaryInputUpdateView(UpdateView):
    model = SalaryInput
    form_class = SalaryInputForm
    template_name = 'salary/salary_input_form.html'
    success_url = reverse_lazy('salary_input_list')

class SalaryOutputListView(ListView):
    model = SalaryOutput
    template_name = 'salary/salary_output_list.html'
    context_object_name = 'salary_outputs'
    paginate_by = 20

class SalaryOutputDetailView(DetailView):
    model = SalaryOutput
    template_name = 'salary/salary_output_detail.html'
    context_object_name = 'salary_output'

def dashboard(request):
    """Dashboard view with summary statistics"""
    total_employees = Employee.objects.count()
    total_salary_months = SalaryMonth.objects.count()
    latest_month = SalaryMonth.objects.order_by('-salary_year', '-salary_month').first()
    
    if latest_month:
        latest_month_salaries = SalaryOutput.objects.filter(salary_month=latest_month)
        total_payroll = latest_month_salaries.aggregate(Sum('net_salary'))['net_salary__sum'] or 0
        employees_paid = latest_month_salaries.count()
    else:
        total_payroll = 0
        employees_paid = 0
    
    context = {
        'total_employees': total_employees,
        'total_salary_months': total_salary_months,
        'latest_month': latest_month,
        'total_payroll': total_payroll,
        'employees_paid': employees_paid,
    }
    return render(request, 'salary/dashboard.html', context)

def calculate_salaries(request, month_id):
    """Calculate salaries for a specific month"""
    salary_month = get_object_or_404(SalaryMonth, id=month_id)
    
    try:
        results = SalaryCalculationService.calculate_all_salaries(salary_month)
        messages.success(request, f'Successfully calculated salaries for {salary_month}. {len(results)} employees processed.')
    except Exception as e:
        messages.error(request, f'Error calculating salaries: {str(e)}')
    
    return redirect('salary_output_list')

def salary_slip_pdf(request, pk):
    """Generate PDF for salary slip"""
    salary_output = get_object_or_404(SalaryOutput, id=pk)
    
    # Generate PDF using the PDF service
    pdf_service = SalarySlipPDFService()
    return pdf_service.generate_pdf(salary_output)

def bulk_calculate_salaries(request):
    """Bulk calculate salaries for all months"""
    if request.method == 'POST':
        salary_months = SalaryMonth.objects.all()
        total_processed = 0
        
        for salary_month in salary_months:
            try:
                results = SalaryCalculationService.calculate_all_salaries(salary_month)
                total_processed += len(results)
            except Exception as e:
                messages.error(request, f'Error processing {salary_month}: {str(e)}')
        
        messages.success(request, f'Successfully processed {total_processed} salary calculations.')
        return redirect('dashboard')
    
    return render(request, 'salary/bulk_calculate.html')

def export_salary_data(request, month_id):
    """Export salary data to Excel/CSV"""
    salary_month = get_object_or_404(SalaryMonth, id=month_id)
    salary_outputs = SalaryOutput.objects.filter(salary_month=salary_month)
    
    # This would integrate with pandas to export data
    # For now, return JSON response
    data = []
    for output in salary_outputs:
        data.append({
            'employee_id': output.employee.employee_id,
            'employee_name': output.employee.employee_name,
            'net_salary': float(output.net_salary),
            'total_earnings': float(output.total_earnings),
            'total_deductions': float(output.total_deductions),
        })
    
    return JsonResponse({'data': data})

@csrf_exempt
def api_salary_calculation(request):
    """API endpoint for salary calculation"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            employee_id = data.get('employee_id')
            month_id = data.get('month_id')
            
            salary_input = SalaryInput.objects.get(
                employee__employee_id=employee_id,
                salary_month_id=month_id
            )
            
            salary_output = SalaryCalculationService.calculate_salary_for_input(salary_input)
            
            return JsonResponse({
                'success': True,
                'net_salary': float(salary_output.net_salary),
                'total_earnings': float(salary_output.total_earnings),
                'total_deductions': float(salary_output.total_deductions),
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)