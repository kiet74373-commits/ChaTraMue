from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User
import re

auth_bp = Blueprint('auth', __name__)

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate Vietnamese phone number"""
    pattern = r'^(0|\+84)[3|5|7|8|9][0-9]{8}$'
    return re.match(pattern, phone) is not None

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Đăng nhập"""
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        remember = bool(request.form.get('remember'))
        
        # Validation
        if not email or not password:
            flash('Vui lòng nhập đầy đủ email và mật khẩu', 'error')
            return render_template('auth/login.html')
        
        if not validate_email(email):
            flash('Email không hợp lệ', 'error')
            return render_template('auth/login.html')
        
        # Find user
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password):
            login_user(user, remember=remember)
            flash(f'Chào mừng {user.full_name}!', 'success')
            
            # Redirect to next page or home
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            return redirect(url_for('main.home'))
        else:
            flash('Email hoặc mật khẩu không đúng', 'error')
    
    return render_template('auth/login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Đăng ký"""
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        full_name = request.form.get('full_name', '').strip()
        phone = request.form.get('phone', '').strip()
        address = request.form.get('address', '').strip()
        
        # Validation
        errors = []
        
        if not all([email, password, confirm_password, full_name, phone]):
            errors.append('Vui lòng điền đầy đủ thông tin bắt buộc')
        
        if not validate_email(email):
            errors.append('Email không hợp lệ')
        
        if len(password) < 6:
            errors.append('Mật khẩu phải có ít nhất 6 ký tự')
        
        if password != confirm_password:
            errors.append('Mật khẩu xác nhận không khớp')
        
        if not validate_phone(phone):
            errors.append('Số điện thoại không hợp lệ')
        
        if len(full_name) < 2:
            errors.append('Họ tên phải có ít nhất 2 ký tự')
        
        # Check if email already exists
        if User.query.filter_by(email=email).first():
            errors.append('Email này đã được đăng ký')
        
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('auth/register.html')
        
        # Create new user
        user = User(
            email=email,
            full_name=full_name,
            phone=phone,
            address=address
        )
        user.set_password(password)
        
        try:
            db.session.add(user)
            db.session.commit()
            
            # Auto login after registration
            login_user(user)
            flash(f'Đăng ký thành công! Chào mừng {user.full_name}!', 'success')
            return redirect(url_for('main.home'))
        
        except Exception as e:
            db.session.rollback()
            flash('Có lỗi xảy ra khi đăng ký. Vui lòng thử lại.', 'error')
            print(f"Registration error: {e}")
    
    return render_template('auth/register.html')

@auth_bp.route('/logout')
@login_required
def logout():
    """Đăng xuất"""
    logout_user()
    flash('Đã đăng xuất thành công', 'info')
    return redirect(url_for('main.home'))

@auth_bp.route('/update-profile', methods=['POST'])
@login_required
def update_profile():
    """Cập nhật thông tin cá nhân"""
    full_name = request.form.get('full_name', '').strip()
    phone = request.form.get('phone', '').strip()
    address = request.form.get('address', '').strip()
    
    # Validation
    errors = []
    
    if not all([full_name, phone]):
        errors.append('Vui lòng điền đầy đủ họ tên và số điện thoại')
    
    if not validate_phone(phone):
        errors.append('Số điện thoại không hợp lệ')
    
    if len(full_name) < 2:
        errors.append('Họ tên phải có ít nhất 2 ký tự')
    
    if errors:
        for error in errors:
            flash(error, 'error')
        return redirect(url_for('main.profile'))
    
    # Update user info
    try:
        current_user.full_name = full_name
        current_user.phone = phone
        current_user.address = address
        
        db.session.commit()
        flash('Cập nhật thông tin thành công!', 'success')
    
    except Exception as e:
        db.session.rollback()
        flash('Có lỗi xảy ra khi cập nhật. Vui lòng thử lại.', 'error')
        print(f"Profile update error: {e}")
    
    return redirect(url_for('main.profile'))

@auth_bp.route('/change-password', methods=['POST'])
@login_required
def change_password():
    """Đổi mật khẩu"""
    current_password = request.form.get('current_password', '')
    new_password = request.form.get('new_password', '')
    confirm_password = request.form.get('confirm_password', '')
    
    # Validation
    errors = []
    
    if not all([current_password, new_password, confirm_password]):
        errors.append('Vui lòng điền đầy đủ thông tin')
    
    if not current_user.check_password(current_password):
        errors.append('Mật khẩu hiện tại không đúng')
    
    if len(new_password) < 6:
        errors.append('Mật khẩu mới phải có ít nhất 6 ký tự')
    
    if new_password != confirm_password:
        errors.append('Mật khẩu xác nhận không khớp')
    
    if errors:
        for error in errors:
            flash(error, 'error')
        return redirect(url_for('main.profile'))
    
    # Update password
    try:
        current_user.set_password(new_password)
        db.session.commit()
        flash('Đổi mật khẩu thành công!', 'success')
    
    except Exception as e:
        db.session.rollback()
        flash('Có lỗi xảy ra khi đổi mật khẩu. Vui lòng thử lại.', 'error')
        print(f"Password change error: {e}")
    
    return redirect(url_for('main.profile'))
