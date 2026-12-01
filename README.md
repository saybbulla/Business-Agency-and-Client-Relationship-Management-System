# Business Agency CRM
Original landing page assets retained; dynamic service catalogue replaces static pricing. Separate responsive portal. Demo contact details in original template must be replaced before publishing.

## Windows setup
Open this folder (manage.py) in VS Code PowerShell.
```
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
Run database.sql as MySQL root after changing its example password. Set DB_PASSWORD in .env to the same value and replace SECRET_KEY with a random secret. For local SQLite instead set DB_ENGINE=sqlite. Then:
```
python manage.py makemigrations crm
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ and /admin/. Public registration creates clients only. Admin creates employees in Users, edits role to Employee, leaves staff unchecked. Superuser manages all records. A delegated admin requires staff flag, admin role and appropriate Django model permissions; use superuser for initial setup. Create projects with client and assigned employees, tasks with assigned employee, invoices and service requests in admin. Client logs in at /accounts/login/ and requests services; employee updates assigned task status; both see their scoped projects and can upload documents. Client invoices are downloadable PDFs. Paid status is manually managed, not payment processing. Dashboard shows project counts and paid invoice totals; admin lists support searches and filters. Notifications are generated for new bookings and task status updates. Password reset email is printed to development console; configure SMTP for actual delivery.

## API
POST /api/token/ with username/password, POST /api/token/refresh/ with refresh. Send Authorization: Bearer ACCESS_TOKEN. GET /api/services/ (public), /api/projects/, /api/tasks/, /api/bookings/, /api/invoices/ (authenticated and scoped). APIs are read-only; mutations use portal forms or Django admin.

## Verification
Run python manage.py test (MySQL test DB privileges required, or use SQLite). Initial migration is generated locally via makemigrations. Syntax checked only in authoring environment; Django/MySQL and browser runtime not verified. Before production configure HTTPS, DEBUG=0, unique secret, allowed hosts, SMTP, upload scanning, rate limits, backups and proper static hosting. Never expose private_uploads via a public media route. Original frontend uses external font/icon/Swiper resources and needs internet for those. Demo prices are not real quotations. No payment gateway, advanced financial analytics, or automated email notifications.
