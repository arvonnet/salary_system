from django.core.management.base import BaseCommand
from django.db import transaction
from salary.models import Employee, SalaryMonth, Parameter, SalaryInput, SalaryOutput
from salary.services import SalaryCalculationService

class Command(BaseCommand):
    help = 'Create test data matching the image values'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Creating test data matching image values...'))

        try:
            with transaction.atomic():
                # Clear existing data
                SalaryInput.objects.all().delete()
                SalaryOutput.objects.all().delete()
                Employee.objects.all().delete()
                SalaryMonth.objects.all().delete()
                Parameter.objects.all().delete()

                # Create parameters
                self.create_parameters()

                # Create salary month
                self.create_salary_month()

                # Create employee matching image data
                self.create_test_employee()

                # Create salary input matching image data
                self.create_test_salary_input()

                # Calculate salaries
                self.calculate_salaries()

            self.stdout.write(self.style.SUCCESS('Test data created successfully!'))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Failed to create test data: {str(e)}'))
            raise

    def create_parameters(self):
        """Create sample parameters"""
        self.stdout.write('Creating parameters...')
        
        parameters = [
            {'head': 'Employee Providend Fund', 'calvalue': 0.12, 'cap': 15000, 'capamt': 1800},
            {'head': 'Employer Providend Fund', 'calvalue': 0.12, 'cap': 15000, 'capamt': 1800},
            {'head': 'ESIC Employee', 'calvalue': 0.0075, 'cap': 21000, 'capamt': 0.0},  # Match original database
            {'head': 'ESIC Employer', 'calvalue': 0.0325, 'cap': 21000, 'capamt': 0.0},  # Match original database
        ]
        
        for param_data in parameters:
            Parameter.objects.get_or_create(
                head=param_data['head'],
                defaults=param_data
            )

    def create_salary_month(self):
        """Create sample salary month"""
        self.stdout.write('Creating salary month...')
        
        salary_month, created = SalaryMonth.objects.get_or_create(
            salary_year=2024,
            salary_month=10
        )
        
        if created:
            self.stdout.write(f'Created salary month: {salary_month}')

    def create_test_employee(self):
        """Create employee matching image data"""
        self.stdout.write('Creating test employee...')
        
        employee_data = {
            'employee_id': 'GS03',
            'employee_name': 'Abhijeet Kiran Ahirrao',
            'designation': 'CFO',
            'gender': 'M',
            'bank_name': 'ICICI Bank',
            'uan': 'ABCD123465'
        }
        
        employee, created = Employee.objects.get_or_create(
            employee_id=employee_data['employee_id'],
            defaults=employee_data
        )
        
        if created:
            self.stdout.write(f'Created employee: {employee.employee_name}')

    def create_test_salary_input(self):
        """Create salary input matching image data"""
        self.stdout.write('Creating test salary input...')
        
        salary_month = SalaryMonth.objects.first()
        employee = Employee.objects.first()
        
        # Values from the image: 40000, 0.0, 0, 0, 0, 0.0 CFO, M, ICICI Bank ABCD123465 N
        salary_data = {
            'monthly_salary': 40000,
            'pf_flag': 'N',  # N from image
            'leaves': 0,
            'extra': 0,
            'tds': 0,
            'other_deduction': 0,
            'advance': 0
        }
        
        salary_input, created = SalaryInput.objects.get_or_create(
            employee=employee,
            salary_month=salary_month,
            defaults=salary_data
        )
        
        if created:
            self.stdout.write(f'Created salary input for: {employee.employee_name}')

    def calculate_salaries(self):
        """Calculate salaries"""
        self.stdout.write('Calculating salaries...')
        
        salary_month = SalaryMonth.objects.first()
        results = SalaryCalculationService.calculate_all_salaries(salary_month)
        self.stdout.write(f'Calculated salaries for {len(results)} employees')
