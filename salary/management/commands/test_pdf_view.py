from django.core.management.base import BaseCommand
from django.test import RequestFactory
from salary.models import SalaryOutput
from salary.views import salary_slip_pdf

class Command(BaseCommand):
    help = 'Test PDF view'

    def handle(self, *args, **options):
        try:
            # Get the first salary output
            salary_output = SalaryOutput.objects.first()
            if not salary_output:
                self.stdout.write(self.style.ERROR('No salary output found.'))
                return
            
            self.stdout.write(f'Testing PDF view for: {salary_output.employee.employee_name} (ID: {salary_output.id})')
            
            # Create a mock request
            factory = RequestFactory()
            request = factory.get(f'/salary-outputs/{salary_output.id}/pdf/')
            
            # Call the view
            response = salary_slip_pdf(request, pk=salary_output.id)
            
            self.stdout.write(f'Response status: {response.status_code}')
            self.stdout.write(f'Response content type: {response.get("Content-Type", "Not set")}')
            self.stdout.write(f'Response content length: {len(response.content)} bytes')
            
            if response.status_code == 200:
                self.stdout.write(self.style.SUCCESS('PDF view working correctly!'))
            else:
                self.stdout.write(self.style.ERROR(f'PDF view returned status {response.status_code}'))
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error testing PDF view: {str(e)}'))
            import traceback
            traceback.print_exc()
