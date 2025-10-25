from django.core.management.base import BaseCommand
from salary.models import Employee, SalaryOutput, SalaryInput
from salary.services import SalaryCalculationService

class Command(BaseCommand):
    help = 'Check GS03 calculations'

    def handle(self, *args, **options):
        try:
            # Get GS03
            emp = Employee.objects.get(employee_id='GS03')
            self.stdout.write(f'Employee: {emp.employee_name} ({emp.employee_id})')
            self.stdout.write(f'Gender: {emp.gender}')
            
            # Get salary input
            salary_input = SalaryInput.objects.filter(employee=emp).first()
            if salary_input:
                self.stdout.write(f'\nSalary Input for {salary_input.salary_month}:')
                self.stdout.write(f'Monthly Salary: Rs {salary_input.monthly_salary}')
                self.stdout.write(f'PF Flag: {salary_input.pf_flag}')
                self.stdout.write(f'Leaves: {salary_input.leaves}')
                self.stdout.write(f'Extra: Rs {salary_input.extra}')
                self.stdout.write(f'TDS: Rs {salary_input.tds}')
                self.stdout.write(f'Other Deduction: Rs {salary_input.other_deduction}')
                self.stdout.write(f'Advance: Rs {salary_input.advance}')
            
            # Get salary output
            output = SalaryOutput.objects.filter(employee=emp).first()
            if output:
                self.stdout.write(f'\nSalary Output for {output.salary_month}:')
                self.stdout.write(f'Basic Salary: Rs {output.basic_salary}')
                self.stdout.write(f'House Rent Allowance: Rs {output.house_rent_allowance}')
                self.stdout.write(f'Employee PF: Rs {output.employee_provident_fund}')
                self.stdout.write(f'Employer PF: Rs {output.employer_provident_fund}')
                self.stdout.write(f'ESIC: Rs {output.esic}')
                self.stdout.write(f'ESIC Employer: Rs {output.esic_employer_count}')
                self.stdout.write(f'Professional Tax: Rs {output.professional_tax}')
                self.stdout.write(f'Leaves Deduction: Rs {output.leaves_deduction}')
                self.stdout.write(f'Total Earnings: Rs {output.total_earnings}')
                self.stdout.write(f'Total Deductions: Rs {output.total_deductions}')
                self.stdout.write(f'Net Salary: Rs {output.net_salary}')
                
                # Manual calculation check
                self.stdout.write(f'\n=== Manual Calculation Check ===')
                monthly_salary = float(salary_input.monthly_salary)
                month = output.salary_month.salary_month
                
                # Basic salary (40% of gross)
                basic_calc = monthly_salary * 0.4
                self.stdout.write(f'Basic Salary (40%): Rs {basic_calc}')
                
                # HRA (36% of gross)
                hra_calc = monthly_salary * 0.36
                self.stdout.write(f'HRA (36%): Rs {hra_calc}')
                
                # Professional tax
                prof_tax = SalaryCalculationService.calculate_professional_tax(emp.gender, monthly_salary, month)
                self.stdout.write(f'Professional Tax: Rs {prof_tax}')
                
                # Expected calculations for 40000 salary, PF Flag N
                self.stdout.write(f'\n=== Expected for Rs 40000, PF Flag N ===')
                self.stdout.write(f'Basic Salary should be: Rs {40000 * 0.4}')
                self.stdout.write(f'HRA should be: Rs {40000 * 0.36}')
                self.stdout.write(f'Employee PF should be: Rs 0 (PF Flag N)')
                self.stdout.write(f'Employer PF should be: Rs 0 (PF Flag N)')
                
            else:
                self.stdout.write('No salary output found')
                
        except Employee.DoesNotExist:
            self.stdout.write('GS03 not found')
        except Exception as e:
            self.stdout.write(f'Error: {str(e)}')


