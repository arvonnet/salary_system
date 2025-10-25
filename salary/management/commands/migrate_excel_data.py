from django.core.management.base import BaseCommand
from django.db import transaction
import pandas as pd
import os
from salary.models import Employee, SalaryInput, SalaryMonth, Parameter
from salary.services import SalaryCalculationService

class Command(BaseCommand):
    help = 'Migrate data from Excel files to Django database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--excel-path',
            type=str,
            default='../input',
            help='Path to Excel files directory'
        )
        parser.add_argument(
            '--settings-path',
            type=str,
            default='../settings',
            help='Path to settings Excel files directory'
        )
        parser.add_argument(
            '--clear-existing',
            action='store_true',
            help='Clear existing data before migration'
        )

    def handle(self, *args, **options):
        excel_path = options['excel_path']
        settings_path = options['settings_path']
        clear_existing = options['clear_existing']

        self.stdout.write(self.style.SUCCESS('Starting data migration...'))

        try:
            with transaction.atomic():
                if clear_existing:
                    self.clear_existing_data()

                # Migrate parameters
                self.migrate_parameters(settings_path)

                # Migrate salary month
                self.migrate_salary_month(excel_path)

                # Migrate employees and salary inputs
                self.migrate_employees_and_salary_inputs(excel_path)

                # Calculate salaries
                self.calculate_salaries()

            self.stdout.write(self.style.SUCCESS('Data migration completed successfully!'))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Migration failed: {str(e)}'))
            raise

    def clear_existing_data(self):
        """Clear existing data"""
        self.stdout.write('Clearing existing data...')
        SalaryInput.objects.all().delete()
        SalaryOutput.objects.all().delete()
        Employee.objects.all().delete()
        SalaryMonth.objects.all().delete()
        Parameter.objects.all().delete()

    def migrate_parameters(self, settings_path):
        """Migrate parameters from Excel file"""
        self.stdout.write('Migrating parameters...')
        
        parafile_path = os.path.join(settings_path, 'parafile.xlsx')
        if not os.path.exists(parafile_path):
            self.stdout.write(self.style.WARNING(f'Parameter file not found: {parafile_path}'))
            return

        df_params = pd.read_excel(parafile_path, header=0)
        
        for _, row in df_params.iterrows():
            Parameter.objects.get_or_create(
                head=row['head'],
                defaults={
                    'calvalue': row['calvalue'],
                    'cap': row['cap'],
                    'capamt': row['capamt']
                }
            )

        self.stdout.write(f'Migrated {len(df_params)} parameters')

    def migrate_salary_month(self, excel_path):
        """Migrate salary month from Excel file"""
        self.stdout.write('Migrating salary month...')
        
        monthfile_path = os.path.join(excel_path, 'salarymonth.xlsx')
        if not os.path.exists(monthfile_path):
            self.stdout.write(self.style.WARNING(f'Salary month file not found: {monthfile_path}'))
            return

        df_month = pd.read_excel(monthfile_path)
        
        if len(df_month) > 0:
            year = df_month['Salary_Year'].iloc[0]
            month = df_month['Salary_Month'].iloc[0]
            
            salary_month, created = SalaryMonth.objects.get_or_create(
                salary_year=year,
                salary_month=month
            )
            
            if created:
                self.stdout.write(f'Created salary month: {salary_month}')
            else:
                self.stdout.write(f'Salary month already exists: {salary_month}')

    def migrate_employees_and_salary_inputs(self, excel_path):
        """Migrate employees and salary inputs from Excel file"""
        self.stdout.write('Migrating employees and salary inputs...')
        
        salaryfile_path = os.path.join(excel_path, 'salaryinput.xlsx')
        if not os.path.exists(salaryfile_path):
            self.stdout.write(self.style.WARNING(f'Salary input file not found: {salaryfile_path}'))
            return

        df_salary = pd.read_excel(salaryfile_path)
        salary_month = SalaryMonth.objects.first()
        
        if not salary_month:
            self.stdout.write(self.style.ERROR('No salary month found. Please migrate salary month first.'))
            return

        employees_created = 0
        salary_inputs_created = 0

        for _, row in df_salary.iterrows():
            # Create or get employee
            employee, emp_created = Employee.objects.get_or_create(
                employee_id=row['Employee ID'],
                defaults={
                    'employee_name': row['Employee Name'],
                    'designation': row['Designation'],
                    'gender': row['Gender'],
                    'bank_name': row['Bank Name'],
                    'uan': row['UAN']
                }
            )
            
            if emp_created:
                employees_created += 1

            # Create salary input
            salary_input, sal_created = SalaryInput.objects.get_or_create(
                employee=employee,
                salary_month=salary_month,
                defaults={
                    'monthly_salary': row['Monthly Salary'],
                    'pf_flag': row['PF_flag'],
                    'leaves': row['Leaves'],
                    'extra': row['Extra'],
                    'tds': row['TDS'],
                    'other_deduction': row['Other Deduction'],
                    'advance': row['Advance']
                }
            )
            
            if sal_created:
                salary_inputs_created += 1

        self.stdout.write(f'Created {employees_created} employees and {salary_inputs_created} salary inputs')

    def calculate_salaries(self):
        """Calculate salaries for all employees"""
        self.stdout.write('Calculating salaries...')
        
        salary_month = SalaryMonth.objects.first()
        if not salary_month:
            self.stdout.write(self.style.ERROR('No salary month found.'))
            return

        results = SalaryCalculationService.calculate_all_salaries(salary_month)
        self.stdout.write(f'Calculated salaries for {len(results)} employees')
