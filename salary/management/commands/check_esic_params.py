from django.core.management.base import BaseCommand
from salary.models import Parameter

class Command(BaseCommand):
    help = 'Check ESIC parameters'

    def handle(self, *args, **options):
        try:
            # Check ESIC parameters
            esic_emp = Parameter.objects.get(head='ESIC Employee')
            esic_emp_count = Parameter.objects.get(head='ESIC Employer')

            self.stdout.write('ESIC Employee:')
            self.stdout.write(f'  calvalue: {esic_emp.calvalue}')
            self.stdout.write(f'  cap: {esic_emp.cap}')
            self.stdout.write(f'  capamt: {esic_emp.capamt}')

            self.stdout.write('ESIC Employer:')
            self.stdout.write(f'  calvalue: {esic_emp_count.calvalue}')
            self.stdout.write(f'  cap: {esic_emp_count.cap}')
            self.stdout.write(f'  capamt: {esic_emp_count.capamt}')
            
            # Manual calculation
            basic = 40000 * 0.4  # 16000
            hra = 40000 * 0.36   # 14400
            mobile = 40000 * 0.06 # 2400
            books = 40000 * 0.06  # 2400
            esic_base = basic + hra + mobile + books
            
            self.stdout.write(f'\nManual ESIC calculation:')
            self.stdout.write(f'ESIC Base: {esic_base}')
            self.stdout.write(f'ESIC Employee (0.75%): {esic_base * 0.0075}')
            self.stdout.write(f'ESIC Employer (3.25%): {esic_base * 0.0325}')
            self.stdout.write(f'ESIC Cap: {esic_emp.cap}')
            self.stdout.write(f'ESIC Employee Cap: {min(esic_base * 0.0075, 157.5)}')
            self.stdout.write(f'ESIC Employer Cap: {min(esic_base * 0.0325, 682.5)}')
            
        except Exception as e:
            self.stdout.write(f'Error: {str(e)}')


