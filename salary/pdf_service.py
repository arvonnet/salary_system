from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from django.http import HttpResponse
from django.conf import settings
import os

class SalarySlipPDFService:
    """Service for generating professional salary slip PDFs"""
    
    def __init__(self):
        self.page_width = 595  # A4 width
        self.page_height = 842  # A4 height
        self.margin = 50
        
    def generate_pdf(self, salary_output):
        """Generate PDF for a salary output"""
        try:
            # Create response
            response = HttpResponse(content_type='application/pdf')
            filename = f"{salary_output.employee.employee_id}_{salary_output.salary_month.salary_year}_{salary_output.salary_month.salary_month}.pdf"
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            
            # Create PDF using SimpleDocTemplate for better formatting
            doc = SimpleDocTemplate(response, pagesize=A4, 
                                 rightMargin=self.margin, leftMargin=self.margin,
                                 topMargin=self.margin, bottomMargin=self.margin)
            
            # Build the content
            story = []
            story.extend(self._create_header(salary_output))
            story.extend(self._create_employee_details(salary_output))
            story.extend(self._create_salary_table(salary_output))
            story.extend(self._create_footer())
            
            # Build PDF
            doc.build(story)
            return response
            
        except Exception as e:
            # Return error response
            error_response = HttpResponse(f"Error generating PDF: {str(e)}", content_type='text/plain')
            error_response.status_code = 500
            return error_response
    
    def _create_header(self, salary_output):
        """Create the header section"""
        styles = getSampleStyleSheet()
        
        # Company name
        company_style = ParagraphStyle(
            'CompanyName',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=colors.darkblue,
            alignment=TA_CENTER,
            spaceAfter=20
        )
        
        # Salary slip title
        title_style = ParagraphStyle(
            'SalarySlipTitle',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.black,
            alignment=TA_CENTER,
            spaceAfter=30
        )
        
        story = [
            Paragraph("GEEKS SOLUTIONS", company_style),
            Paragraph("SALARY SLIP", title_style),
            Spacer(1, 20)
        ]
        
        return story
    
    def _create_employee_details(self, salary_output):
        """Create employee details section"""
        styles = getSampleStyleSheet()
        
        # Employee details style
        detail_style = ParagraphStyle(
            'EmployeeDetail',
            parent=styles['Normal'],
            fontSize=10,
            alignment=TA_LEFT,
            spaceAfter=5
        )
        
        # Create employee details table
        employee_data = [
            ['Employee ID:', salary_output.employee.employee_id],
            ['Employee Name:', salary_output.employee.employee_name],
            ['Designation:', salary_output.employee.designation],
            ['Bank:', salary_output.employee.bank_name],
            ['UAN:', salary_output.employee.uan],
            ['Gender:', salary_output.employee.gender],
        ]
        
        # Add salary month info
        month_name = salary_output.salary_month.get_salary_month_display()
        salary_period = f"{month_name} {salary_output.salary_month.salary_year}"
        
        employee_table = Table(employee_data, colWidths=[120, 200])
        employee_table.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 0),
            ('TOPPADDING', (0, 0), (-1, -1), 5),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ]))
        
        story = [
            employee_table,
            Spacer(1, 20),
            Paragraph(f"<b>Salary Period:</b> {salary_period}", detail_style),
            Spacer(1, 20)
        ]
        
        return story
    
    def _create_salary_table(self, salary_output):
        """Create the main salary details table"""
        styles = getSampleStyleSheet()
        
        # Get salary input data
        salary_input = salary_output.employee.salary_inputs.first()
        extra = float(salary_input.extra) if salary_input else 0
        tds = float(salary_input.tds) if salary_input else 0
        other_deduction = float(salary_input.other_deduction) if salary_input else 0
        
        # Earnings data
        earnings_data = [
            ['EARNINGS', 'AMOUNT (Rs)', 'DEDUCTIONS', 'AMOUNT (Rs)'],
            ['Basic Salary', f"{float(salary_output.basic_salary):.2f}",
             'Employee PF', f"{float(salary_output.employee_provident_fund):.2f}"],
            ['House Rent Allowance', f"{float(salary_output.house_rent_allowance):.2f}",
             'ESIC', f"{float(salary_output.esic):.2f}"],
            ['Mobile & Broadband', f"{float(salary_output.mobile_broadband_allowance):.2f}",
             'Professional Tax', f"{float(salary_output.professional_tax):.2f}"],
            ['Books & Periodicals', f"{float(salary_output.books_periodicals):.2f}",
             'Leaves Deduction', f"{float(salary_output.leaves_deduction):.2f}"],
            ['Conveyance Allowance', f"{float(salary_output.conveyance_allowance):.2f}",
             'TDS', f"{tds:.2f}"],
            ['Washing Allowance', f"{float(salary_output.washing_allowance):.2f}",
             'Other Deduction', f"{other_deduction:.2f}"],
            ['Extra', f"{extra:.2f}", '', ''],
            ['', '', '', ''],
            ['TOTAL EARNINGS', f"{float(salary_output.total_earnings):.2f}",
             'TOTAL DEDUCTIONS', f"{float(salary_output.total_deductions):.2f}"],
            ['', '', '', ''],
            ['NET SALARY', f"Rs {float(salary_output.net_salary):.2f}", '', '']
        ]
        
        # Create table
        salary_table = Table(earnings_data, colWidths=[120, 80, 120, 80])
        salary_table.setStyle(TableStyle([
            # Header row
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            
            # Data rows
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('ALIGN', (1, 1), (1, -1), 'RIGHT'),  # Amount columns right-aligned
            ('ALIGN', (3, 1), (3, -1), 'RIGHT'),  # Amount columns right-aligned
            ('ALIGN', (0, 1), (0, -1), 'LEFT'),   # Description columns left-aligned
            ('ALIGN', (2, 1), (2, -1), 'LEFT'),   # Description columns left-aligned
            
            # Grid lines
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            
            # Total rows styling
            ('BACKGROUND', (0, 9), (-1, 9), colors.lightgrey),
            ('BACKGROUND', (0, 11), (-1, 11), colors.lightblue),
            ('FONTNAME', (0, 9), (-1, 9), 'Helvetica-Bold'),
            ('FONTNAME', (0, 11), (-1, 11), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 9), (-1, 9), 11),
            ('FONTSIZE', (0, 11), (-1, 11), 12),
            
            # Padding
            ('TOPPADDING', (0, 1), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
            ('LEFTPADDING', (0, 1), (-1, -1), 8),
            ('RIGHTPADDING', (0, 1), (-1, -1), 8),
        ]))
        
        story = [
            salary_table,
            Spacer(1, 30)
        ]
        
        return story
    
    def _create_footer(self):
        """Create footer section"""
        styles = getSampleStyleSheet()
        
        footer_style = ParagraphStyle(
            'Footer',
            parent=styles['Normal'],
            fontSize=8,
            alignment=TA_CENTER,
            textColor=colors.grey,
            spaceBefore=20
        )
        
        story = [
            Spacer(1, 20),
            Paragraph("This is a computer generated salary slip.", footer_style),
            Paragraph("No signature required.", footer_style),
            Paragraph("For any queries, please contact HR Department.", footer_style)
        ]
        
        return story