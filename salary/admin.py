from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Employee, SalaryInput, SalaryOutput, SalaryMonth, Parameter

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'employee_name', 'designation', 'gender', 'bank_name', 'created_at']
    list_filter = ['gender', 'designation', 'created_at']
    search_fields = ['employee_id', 'employee_name', 'designation']
    ordering = ['employee_id']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('employee_id', 'employee_name', 'designation', 'gender')
        }),
        ('Bank Details', {
            'fields': ('bank_name', 'uan')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(SalaryMonth)
class SalaryMonthAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'salary_year', 'salary_month', 'month_days', 'created_at']
    list_filter = ['salary_year', 'salary_month']
    search_fields = ['salary_year', 'salary_month']
    ordering = ['-salary_year', '-salary_month']
    readonly_fields = ['created_at', 'updated_at', 'month_days']
    
    fieldsets = (
        ('Month Information', {
            'fields': ('salary_year', 'salary_month', 'month_days')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Parameter)
class ParameterAdmin(admin.ModelAdmin):
    list_display = ['head', 'calvalue', 'cap', 'capamt', 'created_at']
    list_filter = ['created_at']
    search_fields = ['head']
    ordering = ['head']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Parameter Details', {
            'fields': ('head', 'calvalue', 'cap', 'capamt')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(SalaryInput)
class SalaryInputAdmin(admin.ModelAdmin):
    list_display = ['employee', 'salary_month', 'monthly_salary', 'pf_flag', 'leaves', 'created_at']
    list_filter = ['salary_month', 'pf_flag', 'created_at']
    search_fields = ['employee__employee_id', 'employee__employee_name']
    ordering = ['-salary_month', 'employee']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Employee & Month', {
            'fields': ('employee', 'salary_month')
        }),
        ('Salary Details', {
            'fields': ('monthly_salary', 'pf_flag', 'leaves', 'extra')
        }),
        ('Deductions', {
            'fields': ('tds', 'other_deduction', 'advance')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(SalaryOutput)
class SalaryOutputAdmin(admin.ModelAdmin):
    list_display = ['employee', 'salary_month', 'net_salary', 'total_earnings', 'total_deductions', 'created_at']
    list_filter = ['salary_month', 'created_at']
    search_fields = ['employee__employee_id', 'employee__employee_name']
    ordering = ['-salary_month', 'employee']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Employee & Month', {
            'fields': ('employee', 'salary_month')
        }),
        ('Basic Calculations', {
            'fields': ('n_basic_salary', 'n_house_rent_allowance', 'ctc', 'leaves_deduction', 'salary_after_leave_deducted')
        }),
        ('Provident Fund', {
            'fields': ('employee_provident_fund', 'employer_provident_fund')
        }),
        ('Allowances', {
            'fields': ('n_mobile_broadband_allowance', 'n_books_periodicals', 'n_conveyance_allowance', 'n_washing_allowance')
        }),
        ('ESIC', {
            'fields': ('esic', 'esic_employer_count')
        }),
        ('Final Calculations', {
            'fields': ('gross_salary', 'advances', 'net_earnings', 'professional_tax')
        }),
        ('Adjusted Allowances', {
            'fields': ('basic_salary', 'house_rent_allowance', 'mobile_broadband_allowance', 'books_periodicals', 'conveyance_allowance', 'washing_allowance')
        }),
        ('Totals', {
            'fields': ('total_earnings', 'total_deductions', 'net_salary')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        # Make all calculation fields readonly since they should be calculated automatically
        if obj:  # Editing existing object
            return self.readonly_fields + [
                'n_basic_salary', 'n_house_rent_allowance', 'ctc', 'leaves_deduction', 'salary_after_leave_deducted',
                'employee_provident_fund', 'employer_provident_fund', 'n_mobile_broadband_allowance',
                'n_books_periodicals', 'n_conveyance_allowance', 'n_washing_allowance', 'esic', 'esic_employer_count',
                'gross_salary', 'advances', 'net_earnings', 'professional_tax', 'basic_salary',
                'house_rent_allowance', 'mobile_broadband_allowance', 'books_periodicals', 'conveyance_allowance',
                'washing_allowance', 'total_earnings', 'total_deductions', 'net_salary'
            ]
        return self.readonly_fields

# Customize admin site
admin.site.site_header = "Salary Management System"
admin.site.site_title = "Salary Admin"
admin.site.index_title = "Welcome to Salary Management System"