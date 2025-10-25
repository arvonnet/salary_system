from django.core.management.base import BaseCommand
from salary.models import SalaryOutput
from salary.pdf_service import SalarySlipPDFService

class Command(BaseCommand):
    help = 'Test PDF generation'

    def handle(self, *args, **options):
        try:
            # Get the first salary output
            salary_output = SalaryOutput.objects.first()
            if not salary_output:
                self.stdout.write(self.style.ERROR('No salary output found. Please create some data first.'))
                return
            
            self.stdout.write(f'Testing PDF generation for: {salary_output.employee.employee_name}')
            
            # Generate PDF
            pdf_service = SalarySlipPDFService()
            response = pdf_service.generate_pdf(salary_output)
            
            # Save to file for testing
            filename = f"test_salary_slip_{salary_output.employee.employee_id}.pdf"
            with open(filename, 'wb') as f:
                f.write(response.content)
            
            self.stdout.write(self.style.SUCCESS(f'PDF generated successfully: {filename}'))
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error generating PDF: {str(e)}'))
