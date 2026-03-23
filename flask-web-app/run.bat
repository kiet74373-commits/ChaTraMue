@echo off
echo Starting ChaTraMue Flask Application...
echo.

echo 1. Make sure XAMPP MySQL is running
echo 2. Database should be initialized with init_database.sql
echo 3. Installing Python packages...
echo.

pip install -r requirements.txt

echo.
echo Starting Flask application...
python app.py

pause
