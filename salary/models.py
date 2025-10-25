from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
import calendar

class SalaryMonth(models.Model):
    """Model to store salary month and year information"""
    salary_year = models.IntegerField(validators=[MinValueValidator(2000)])
    salary_month = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(12)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Salary Month"
        verbose_name_plural = "Salary Months"
        unique_together = ['salary_year', 'salary_month']
    
    def __str__(self):
        month_name = calendar.month_name[self.salary_month]
        return f"{month_name} {self.salary_year}"
    
    def get_salary_month_display(self):
        """Get the month name"""
        return calendar.month_name[self.salary_month]
    
    @property
    def month_days(self):
        """Calculate the number of days in the specified month"""
        return calendar.monthrange(self.salary_year, self.salary_month)[1]

class Parameter(models.Model):
    """Model to store calculation parameters"""
    head = models.CharField(max_length=100, unique=True)
    calvalue = models.DecimalField(max_digits=10, decimal_places=4)
    cap = models.DecimalField(max_digits=10, decimal_places=2)
    capamt = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Parameter"
        verbose_name_plural = "Parameters"
    
    def __str__(self):
        return self.head

class Employee(models.Model):
    """Model to store employee information"""
    employee_id = models.CharField(max_length=20, unique=True)
    employee_name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=[('M', 'Male'), ('F', 'Female')])
    bank_name = models.CharField(max_length=100)
    uan = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Employee"
        verbose_name_plural = "Employees"
    
    def __str__(self):
        return f"{self.employee_id} - {self.employee_name}"

class SalaryInput(models.Model):
    """Model to store salary input data"""
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='salary_inputs')
    monthly_salary = models.DecimalField(max_digits=10, decimal_places=2)
    pf_flag = models.CharField(max_length=1, choices=[('Y', 'Yes'), ('N', 'No')])
    leaves = models.IntegerField(default=0)
    extra = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tds = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    other_deduction = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    advance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    salary_month = models.ForeignKey(SalaryMonth, on_delete=models.CASCADE, related_name='salary_inputs')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Salary Input"
        verbose_name_plural = "Salary Inputs"
        unique_together = ['employee', 'salary_month']
    
    def __str__(self):
        return f"{self.employee.employee_id} - {self.salary_month}"

class SalaryOutput(models.Model):
    """Model to store calculated salary output data"""
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='salary_outputs')
    salary_month = models.ForeignKey(SalaryMonth, on_delete=models.CASCADE, related_name='salary_outputs')
    
    # Basic calculations
    n_basic_salary = models.DecimalField(max_digits=10, decimal_places=2)
    n_house_rent_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    ctc = models.DecimalField(max_digits=10, decimal_places=2)
    leaves_deduction = models.DecimalField(max_digits=10, decimal_places=2)
    salary_after_leave_deducted = models.DecimalField(max_digits=10, decimal_places=2)
    
    # PF calculations
    employee_provident_fund = models.DecimalField(max_digits=10, decimal_places=2)
    employer_provident_fund = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Allowances
    n_mobile_broadband_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    n_books_periodicals = models.DecimalField(max_digits=10, decimal_places=2)
    n_conveyance_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    n_washing_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    
    # ESIC calculations
    esic = models.DecimalField(max_digits=10, decimal_places=2)
    esic_employer_count = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Final calculations
    gross_salary = models.DecimalField(max_digits=10, decimal_places=2)
    advances = models.DecimalField(max_digits=10, decimal_places=2)
    net_earnings = models.DecimalField(max_digits=10, decimal_places=2)
    professional_tax = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Adjusted allowances
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2)
    house_rent_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    mobile_broadband_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    books_periodicals = models.DecimalField(max_digits=10, decimal_places=2)
    conveyance_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    washing_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Totals
    total_earnings = models.DecimalField(max_digits=10, decimal_places=2)
    total_deductions = models.DecimalField(max_digits=10, decimal_places=2)
    net_salary = models.DecimalField(max_digits=10, decimal_places=2)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Salary Output"
        verbose_name_plural = "Salary Outputs"
        unique_together = ['employee', 'salary_month']
    
    def __str__(self):
        return f"{self.employee.employee_id} - {self.salary_month} - Net: ₹{self.net_salary}"