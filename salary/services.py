from decimal import Decimal, ROUND_HALF_UP
from django.db import transaction
from .models import SalaryInput, SalaryOutput, Parameter, SalaryMonth
import calendar

class SalaryCalculationService:
    """Service class containing all salary calculation logic from the original script"""
    
    @staticmethod
    def round_whole(number):
        """Round number to whole number"""
        return int(Decimal(str(number)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))
    
    @staticmethod
    def calculate_professional_tax(gender, monthly_salary, month):
        """Calculate professional tax based on gender and salary"""
        if gender == "M":
            if monthly_salary <= 7500:
                return 0
            elif 7501 <= monthly_salary <= 10000:
                return 175
            else:
                if month == 2:  # February
                    return 300
                else:
                    return 200
        elif gender == "F":
            if monthly_salary <= 25000:
                return 0
            else:
                if month == 2:  # February
                    return 300
                else:
                    return 200
        else:
            return 0
    
    @staticmethod
    def calculate_pf_contribution_with_flag(salary_input, parafile_data, head, monthly_salary, n_house_rent_allowance, leaves_deduction):
        """Calculate provident fund contribution considering PF_flag - EXACTLY like geeksa.py"""
        param_data = parafile_data.get(head)
        if not param_data:
            return 0
            
        calcval = param_data['calvalue']
        pfcap = param_data['cap']
        capamt = param_data['capamt']
        
        if salary_input.pf_flag == 'Y':
            # Calculate the base amount for PF calculation (EXACTLY like geeksa.py)
            base_amount = (monthly_salary - n_house_rent_allowance + salary_input.extra - leaves_deduction)
            if base_amount < pfcap:
                return base_amount * calcval
            else:
                return capamt
        else:
            return 0
    
    @staticmethod
    def get_parameters_dict():
        """Get all parameters as a dictionary for easy lookup"""
        parameters = Parameter.objects.all()
        param_dict = {}
        for param in parameters:
            param_dict[param.head] = {
                'calvalue': param.calvalue,
                'cap': param.cap,
                'capamt': param.capamt
            }
        return param_dict
    
    @staticmethod
    def calculate_salary_for_input(salary_input):
        """Calculate salary for a single salary input"""
        salary_month = salary_input.salary_month
        month_days = salary_month.month_days
        
        # Get parameters
        parafile_data = SalaryCalculationService.get_parameters_dict()
        
        # Step 1: Calculate basic salary structure (EXACTLY like geeksa.py)
        monthly_salary = SalaryCalculationService.round_whole(salary_input.monthly_salary)
        
        # Calculate basic salary (40% of gross salary)
        n_basic_salary = monthly_salary * Decimal('0.4')
        
        # Calculate house rent allowances (36% of gross salary)
        n_house_rent_allowance = monthly_salary * Decimal('0.36')
        
        # Get CTC
        ctc = SalaryCalculationService.round_whole(monthly_salary * 12)
        
        # Get Leave deduction
        leaves_deduction = SalaryCalculationService.round_whole(
            (monthly_salary / month_days) * salary_input.leaves
        )
        
        salary_after_leave_deducted = SalaryCalculationService.round_whole(
            monthly_salary - leaves_deduction
        )
        
        # Step 2: Calculate PF contributions (EXACTLY like geeksa.py)
        employee_pf = SalaryCalculationService.calculate_pf_contribution_with_flag(
            salary_input, parafile_data, 'Employee Providend Fund', 
            monthly_salary, n_house_rent_allowance, leaves_deduction
        )
        employee_pf = SalaryCalculationService.round_whole(employee_pf)
        
        employer_pf = SalaryCalculationService.calculate_pf_contribution_with_flag(
            salary_input, parafile_data, 'Employer Providend Fund',
            monthly_salary, n_house_rent_allowance, leaves_deduction
        )
        employer_pf = SalaryCalculationService.round_whole(employer_pf)
        
        # Calculate mobile and broadband allowances (6% of gross salary)
        n_mobile_broadband_allowance = salary_input.monthly_salary * Decimal('0.06')
        
        # Calculate books and periodicals allowances (6% of gross salary)
        n_books_periodicals = salary_input.monthly_salary * Decimal('0.06')
        
        # Calculate Conveyance Allowance allowances (6% of gross salary)
        n_conveyance_allowance = salary_input.monthly_salary * Decimal('0.06')
        
        # Calculate Washing Allowance allowances (6% of gross salary)
        n_washing_allowance = salary_input.monthly_salary * Decimal('0.06')
        
        # Step 3: Calculate ESIC (EXACTLY like geeksa.py)
        esic_param = parafile_data.get('ESIC Employee', {})
        esic_calcval = esic_param.get('calvalue', 0)
        esic_cap = esic_param.get('cap', 0)
        esic_capamt = esic_param.get('capamt', 0)
        
        esic_base = (n_basic_salary + n_house_rent_allowance + 
                    n_mobile_broadband_allowance + n_books_periodicals)
        
        # ESIC calculation exactly like geeksa.py: x * calcval if x < cap else capamt
        if esic_base < esic_cap:
            esic = esic_base * esic_calcval
        else:
            esic = esic_capamt
        esic = SalaryCalculationService.round_whole(esic)
        
        # Calculate employer's ESIC contribution
        esic_employer_param = parafile_data.get('ESIC Employer', {})
        esic_employer_calcval = esic_employer_param.get('calvalue', 0)
        esic_employer_cap = esic_employer_param.get('cap', 0)
        esic_employer_capamt = esic_employer_param.get('capamt', 0)
        
        if esic_base < esic_employer_cap:
            esic_employer_count = esic_base * esic_employer_calcval
        else:
            esic_employer_count = esic_employer_capamt
        esic_employer_count = SalaryCalculationService.round_whole(esic_employer_count)
        
        # Calculate gross salary (salary - employee's provident fund contribution)
        gross_salary = monthly_salary - employer_pf - esic_employer_count
        
        # Calculate other deductions
        tds = SalaryCalculationService.round_whole(salary_input.tds)
        other_deduction = SalaryCalculationService.round_whole(salary_input.other_deduction)
        advances = SalaryCalculationService.round_whole(salary_input.advance)
        
        # Calculate Net Earnings = monthly salary - provident fund - leave amount
        net_earnings = SalaryCalculationService.round_whole(gross_salary - leaves_deduction)
        
        # Calculate professional tax for each employee
        professional_tax = SalaryCalculationService.calculate_professional_tax(
            salary_input.employee.gender, net_earnings, salary_month.salary_month
        )
        professional_tax = SalaryCalculationService.round_whole(professional_tax)
        
        # Calculate adjusted allowances (matching original logic)
        basic_salary = SalaryCalculationService.round_whole(
            n_basic_salary - (employer_pf * Decimal('0.40')) - (esic_employer_count * Decimal('0.40'))
        )
        
        house_rent_allowance = SalaryCalculationService.round_whole(
            n_house_rent_allowance - (employer_pf * Decimal('0.36')) - (esic_employer_count * Decimal('0.36'))
        )
        
        mobile_broadband_allowance = SalaryCalculationService.round_whole(
            n_mobile_broadband_allowance - (employer_pf * Decimal('0.06')) - (esic_employer_count * Decimal('0.06'))
        )
        
        books_periodicals = SalaryCalculationService.round_whole(
            n_books_periodicals - (employer_pf * Decimal('0.06')) - (esic_employer_count * Decimal('0.06'))
        )
        
        conveyance_allowance = SalaryCalculationService.round_whole(
            n_conveyance_allowance - (employer_pf * Decimal('0.06')) - (esic_employer_count * Decimal('0.06'))
        )
        
        washing_allowance = SalaryCalculationService.round_whole(
            n_washing_allowance - (employer_pf * Decimal('0.06')) - (esic_employer_count * Decimal('0.06'))
        )
        
        # Total Earnings
        total_earnings = SalaryCalculationService.round_whole(
            basic_salary + house_rent_allowance + mobile_broadband_allowance + 
            books_periodicals + conveyance_allowance + washing_allowance + salary_input.extra
        )
        
        # Total Deductions
        total_deductions = SalaryCalculationService.round_whole(
            employee_pf + esic + tds + professional_tax + leaves_deduction + other_deduction
        )
        
        # Net Salary
        net_salary = SalaryCalculationService.round_whole(total_earnings - total_deductions)
        
        # Create or update salary output
        salary_output, created = SalaryOutput.objects.get_or_create(
            employee=salary_input.employee,
            salary_month=salary_month,
            defaults={
                'n_basic_salary': n_basic_salary,
                'n_house_rent_allowance': n_house_rent_allowance,
                'ctc': ctc,
                'leaves_deduction': leaves_deduction,
                'salary_after_leave_deducted': salary_after_leave_deducted,
                'employee_provident_fund': employee_pf,
                'employer_provident_fund': employer_pf,
                'n_mobile_broadband_allowance': n_mobile_broadband_allowance,
                'n_books_periodicals': n_books_periodicals,
                'n_conveyance_allowance': n_conveyance_allowance,
                'n_washing_allowance': n_washing_allowance,
                'esic': esic,
                'esic_employer_count': esic_employer_count,
                'gross_salary': gross_salary,
                'advances': advances,
                'net_earnings': net_earnings,
                'professional_tax': professional_tax,
                'basic_salary': basic_salary,
                'house_rent_allowance': house_rent_allowance,
                'mobile_broadband_allowance': mobile_broadband_allowance,
                'books_periodicals': books_periodicals,
                'conveyance_allowance': conveyance_allowance,
                'washing_allowance': washing_allowance,
                'total_earnings': total_earnings,
                'total_deductions': total_deductions,
                'net_salary': net_salary,
            }
        )
        
        if not created:
            # Update existing record
            salary_output.n_basic_salary = n_basic_salary
            salary_output.n_house_rent_allowance = n_house_rent_allowance
            salary_output.ctc = ctc
            salary_output.leaves_deduction = leaves_deduction
            salary_output.salary_after_leave_deducted = salary_after_leave_deducted
            salary_output.employee_provident_fund = employee_pf
            salary_output.employer_provident_fund = employer_pf
            salary_output.n_mobile_broadband_allowance = n_mobile_broadband_allowance
            salary_output.n_books_periodicals = n_books_periodicals
            salary_output.n_conveyance_allowance = n_conveyance_allowance
            salary_output.n_washing_allowance = n_washing_allowance
            salary_output.esic = esic
            salary_output.esic_employer_count = esic_employer_count
            salary_output.gross_salary = gross_salary
            salary_output.advances = advances
            salary_output.net_earnings = net_earnings
            salary_output.professional_tax = professional_tax
            salary_output.basic_salary = basic_salary
            salary_output.house_rent_allowance = house_rent_allowance
            salary_output.mobile_broadband_allowance = mobile_broadband_allowance
            salary_output.books_periodicals = books_periodicals
            salary_output.conveyance_allowance = conveyance_allowance
            salary_output.washing_allowance = washing_allowance
            salary_output.total_earnings = total_earnings
            salary_output.total_deductions = total_deductions
            salary_output.net_salary = net_salary
            salary_output.save()
        
        return salary_output
    
    @staticmethod
    @transaction.atomic
    def calculate_all_salaries(salary_month):
        """Calculate salaries for all employees for a given month"""
        salary_inputs = SalaryInput.objects.filter(salary_month=salary_month)
        results = []
        
        for salary_input in salary_inputs:
            # Add calculated fields to salary_input for calculation
            salary_input.n_house_rent_allowance = salary_input.monthly_salary * Decimal('0.36')
            salary_input.leaves_deduction = SalaryCalculationService.round_whole(
                (salary_input.monthly_salary / salary_month.month_days) * salary_input.leaves
            )
            
            salary_output = SalaryCalculationService.calculate_salary_for_input(salary_input)
            results.append(salary_output)
        
        return results
