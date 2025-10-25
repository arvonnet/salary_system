# Salary Management System - Django Version

A comprehensive Django-based salary management system that maintains all the original calculation logic from the standalone Python scripts.

## Features

- **Complete Salary Calculations**: All original calculation logic preserved
- **Employee Management**: Add, edit, and manage employee information
- **Salary Input Management**: Handle monthly salary inputs for each employee
- **Automatic Calculations**: Calculate salaries with all deductions and allowances
- **PDF Generation**: Generate salary slips (integrated with ReportLab)
- **Admin Interface**: Full Django admin interface for data management
- **REST API**: API endpoints for salary calculations
- **Data Migration**: Import data from existing Excel files

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Steps

1. **Navigate to the Django project directory:**
   ```bash
   cd salary_system
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser:**
   ```bash
   python manage.py createsuperuser
   ```

6. **Migrate existing Excel data (optional):**
   ```bash
   python manage.py migrate_excel_data --excel-path ../input --settings-path ../settings
   ```

7. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

8. **Access the application:**
   - Main application: http://127.0.0.1:8000/
   - Admin interface: http://127.0.0.1:8000/admin/

## Usage

### Dashboard
- View system statistics and quick actions
- Access all major features from the sidebar

### Employee Management
- Add new employees with their basic information
- Edit existing employee details
- View employee salary history

### Salary Processing
1. **Add Salary Month**: Create a new salary month (e.g., January 2024)
2. **Add Salary Inputs**: Enter salary data for each employee
3. **Calculate Salaries**: Run calculations to generate salary outputs
4. **Generate PDFs**: Create salary slip PDFs for employees

### Admin Interface
- Full CRUD operations for all models
- Bulk data management
- Advanced filtering and search

## API Endpoints

- `POST /api/calculate/` - Calculate salary for specific employee and month
- `GET /export/<month_id>/` - Export salary data for a month

## Data Models

### Core Models
- **Employee**: Employee basic information
- **SalaryMonth**: Salary month and year
- **Parameter**: Calculation parameters (PF, ESIC rates, etc.)
- **SalaryInput**: Monthly salary input data
- **SalaryOutput**: Calculated salary results

### Calculation Logic
All original calculation logic is preserved in `salary/services.py`:
- Professional tax calculation
- Provident Fund calculations
- ESIC calculations
- Allowance calculations
- Net salary computation

## File Structure

```
salary_system/
├── salary/                    # Main Django app
│   ├── models.py             # Database models
│   ├── views.py              # View functions
│   ├── forms.py              # Django forms
│   ├── admin.py              # Admin configuration
│   ├── services.py           # Salary calculation logic
│   └── management/commands/   # Custom management commands
├── templates/                # HTML templates
├── static/                   # Static files (CSS, JS)
├── requirements.txt          # Python dependencies
└── manage.py                # Django management script
```

## Migration from Standalone Scripts

The Django version maintains 100% compatibility with the original calculation logic:

1. **Same Calculations**: All formulas and logic preserved
2. **Same Parameters**: Uses identical parameter structure
3. **Same Results**: Produces identical salary calculations
4. **Enhanced Features**: Adds web interface, database persistence, and admin tools

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Collecting Static Files
```bash
python manage.py collectstatic
```

## Production Deployment

For production deployment, consider:
- Using PostgreSQL instead of SQLite
- Setting up proper logging
- Configuring static file serving
- Setting up email notifications
- Implementing proper security measures

## Support

This Django version maintains all the functionality of the original standalone scripts while adding:
- Web-based interface
- Database persistence
- User management
- API endpoints
- Admin interface
- Bulk operations

All salary calculations remain exactly the same as the original implementation.
