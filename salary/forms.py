from django import forms
from django.core.exceptions import ValidationError
from .models import Employee, SalaryInput, SalaryMonth, Parameter

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['employee_id', 'employee_name', 'designation', 'gender', 'bank_name', 'uan']
        widgets = {
            'employee_id': forms.TextInput(attrs={'class': 'form-control'}),
            'employee_name': forms.TextInput(attrs={'class': 'form-control'}),
            'designation': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'bank_name': forms.TextInput(attrs={'class': 'form-control'}),
            'uan': forms.TextInput(attrs={'class': 'form-control'}),
        }
    
    def clean_employee_id(self):
        employee_id = self.cleaned_data.get('employee_id')
        if self.instance.pk:  # Editing existing employee
            if Employee.objects.filter(employee_id=employee_id).exclude(pk=self.instance.pk).exists():
                raise ValidationError('Employee ID already exists.')
        else:  # Creating new employee
            if Employee.objects.filter(employee_id=employee_id).exists():
                raise ValidationError('Employee ID already exists.')
        return employee_id

class SalaryMonthForm(forms.ModelForm):
    class Meta:
        model = SalaryMonth
        fields = ['salary_year', 'salary_month']
        widgets = {
            'salary_year': forms.NumberInput(attrs={'class': 'form-control', 'min': '2000', 'max': '2100'}),
            'salary_month': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '12'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        salary_year = cleaned_data.get('salary_year')
        salary_month = cleaned_data.get('salary_month')
        
        if salary_year and salary_month:
            if self.instance.pk:  # Editing existing month
                if SalaryMonth.objects.filter(salary_year=salary_year, salary_month=salary_month).exclude(pk=self.instance.pk).exists():
                    raise ValidationError('This salary month already exists.')
            else:  # Creating new month
                if SalaryMonth.objects.filter(salary_year=salary_year, salary_month=salary_month).exists():
                    raise ValidationError('This salary month already exists.')
        
        return cleaned_data

class SalaryInputForm(forms.ModelForm):
    class Meta:
        model = SalaryInput
        fields = ['employee', 'monthly_salary', 'pf_flag', 'leaves', 'extra', 'tds', 'other_deduction', 'advance', 'salary_month']
        widgets = {
            'employee': forms.Select(attrs={'class': 'form-control'}),
            'monthly_salary': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'pf_flag': forms.Select(attrs={'class': 'form-control'}),
            'leaves': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'extra': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'tds': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'other_deduction': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'advance': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'salary_month': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        employee = cleaned_data.get('employee')
        salary_month = cleaned_data.get('salary_month')
        
        if employee and salary_month:
            if self.instance.pk:  # Editing existing input
                if SalaryInput.objects.filter(employee=employee, salary_month=salary_month).exclude(pk=self.instance.pk).exists():
                    raise ValidationError('Salary input for this employee and month already exists.')
            else:  # Creating new input
                if SalaryInput.objects.filter(employee=employee, salary_month=salary_month).exists():
                    raise ValidationError('Salary input for this employee and month already exists.')
        
        return cleaned_data

class ParameterForm(forms.ModelForm):
    class Meta:
        model = Parameter
        fields = ['head', 'calvalue', 'cap', 'capamt']
        widgets = {
            'head': forms.TextInput(attrs={'class': 'form-control'}),
            'calvalue': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.0001', 'min': '0'}),
            'cap': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'capamt': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
        }
    
    def clean_head(self):
        head = self.cleaned_data.get('head')
        if self.instance.pk:  # Editing existing parameter
            if Parameter.objects.filter(head=head).exclude(pk=self.instance.pk).exists():
                raise ValidationError('Parameter with this head already exists.')
        else:  # Creating new parameter
            if Parameter.objects.filter(head=head).exists():
                raise ValidationError('Parameter with this head already exists.')
        return head

class BulkSalaryInputForm(forms.Form):
    salary_month = forms.ModelChoiceField(
        queryset=SalaryMonth.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    csv_file = forms.FileField(
        widget=forms.FileInput(attrs={'class': 'form-control', 'accept': '.csv'})
    )
    
    def clean_csv_file(self):
        csv_file = self.cleaned_data.get('csv_file')
        if csv_file:
            if not csv_file.name.endswith('.csv'):
                raise ValidationError('Please upload a CSV file.')
        return csv_file
