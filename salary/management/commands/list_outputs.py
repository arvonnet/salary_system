from django.core.management.base import BaseCommand
from salary.models import SalaryOutput

class Command(BaseCommand):
    help = 'List salary output IDs'

    def handle(self, *args, **options):
        outputs = SalaryOutput.objects.all()
        self.stdout.write('Available Salary Output IDs:')
        for output in outputs:
            self.stdout.write(f'ID: {output.id}, Employee: {output.employee.employee_name}')
