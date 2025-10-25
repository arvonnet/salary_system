from django.core.management.base import BaseCommand
from django.db import transaction
from salary.models import Employee, SalaryMonth, Parameter, SalaryInput
from salary.services import SalaryCalculationService

class Command(BaseCommand):
    help = 'Create sample data for testing'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear-existing',
            action='store_true',
            help='Clear existing data before creating sample data'
        )

    def handle(self, *args, **options):
        clear_existing = options['clear_existing']

        self.stdout.write(self.style.SUCCESS('Creating sample data...'))

        try:
            with transaction.atomic():
                if clear_existing:
                    self.clear_existing_data()

                # Create parameters
                self.create_parameters()

                # Create salary month
                self.create_salary_month()

                # Create employees
                self.create_employees()

                # Create salary inputs
                self.create_salary_inputs()

                # Calculate salaries
                self.calculate_salaries()

            self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Failed to create sample data: {str(e)}'))
            raise

    def clear_existing_data(self):
        """Clear existing data"""
        self.stdout.write('Clearing existing data...')
        SalaryInput.objects.all().delete()
        Employee.objects.all().delete()
        SalaryMonth.objects.all().delete()
        Parameter.objects.all().delete()

    def create_parameters(self):
        """Create sample parameters"""
        self.stdout.write('Creating parameters...')
        
        parameters = [
            {'head': 'Employee Providend Fund', 'calvalue': 0.12, 'cap': 15000, 'capamt': 1800},
            {'head': 'Employer Providend Fund', 'calvalue': 0.12, 'cap': 15000, 'capamt': 1800},
            {'head': 'ESIC Employee', 'calvalue': 0.0075, 'cap': 21000, 'capamt': 157.5},
            {'head': 'ESIC Employer', 'calvalue': 0.0325, 'cap': 21000, 'capamt': 682.5},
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
        else:
            self.stdout.write(f'Salary month already exists: {salary_month}')

    def create_employees(self):
        """Create sample employees"""
        self.stdout.write('Creating employees...')
        
        employees_data = [
            {
                'employee_id': 'EMP001',
                'employee_name': 'John Doe',
                'designation': 'Software Engineer',
                'gender': 'M',
                'bank_name': 'HDFC Bank',
                'uan': '123456789012'
            },
            {
                'employee_id': 'EMP002',
                'employee_name': 'Jane Smith',
                'designation': 'Senior Developer',
                'gender': 'F',
                'bank_name': 'ICICI Bank',
                'uan': '123456789013'
            },
            {
                'employee_id': 'EMP003',
                'employee_name': 'Mike Johnson',
                'designation': 'Team Lead',
                'gender': 'M',
                'bank_name': 'SBI Bank',
                'uan': '123456789014'
            }
        ]
        
        for emp_data in employees_data:
            employee, created = Employee.objects.get_or_create(
                employee_id=emp_data['employee_id'],
                defaults=emp_data
            )
            
            if created:
                self.stdout.write(f'Created employee: {employee.employee_name}')

    def create_salary_inputs(self):
        """Create sample salary inputs"""
        self.stdout.write('Creating salary inputs...')
        
        salary_month = SalaryMonth.objects.first()
        employees = Employee.objects.all()
        
        salary_data = [
            {'monthly_salary': 50000, 'pf_flag': 'Y', 'leaves': 2, 'extra': 5000, 'tds': 2000, 'other_deduction': 500, 'advance': 1000},
            {'monthly_salary': 75000, 'pf_flag': 'Y', 'leaves': 1, 'extra': 3000, 'tds': 3000, 'other_deduction': 0, 'advance': 0},
            {'monthly_salary': 90000, 'pf_flag': 'Y', 'leaves': 0, 'extra': 10000, 'tds': 5000, 'other_deduction': 1000, 'advance': 2000},
        ]
        
        for i, employee in enumerate(employees):
            if i < len(salary_data):
                salary_input, created = SalaryInput.objects.get_or_create(
                    employee=employee,
                    salary_month=salary_month,
                    defaults=salary_data[i]
                )
                
                if created:
                    self.stdout.write(f'Created salary input for: {employee.employee_name}')

    def calculate_salaries(self):
        """Calculate salaries"""
        self.stdout.write('Calculating salaries...')
        
        salary_month = SalaryMonth.objects.first()
        results = SalaryCalculationService.calculate_all_salaries(salary_month)
        self.stdout.write(f'Calculated salaries for {len(results)} employees')
