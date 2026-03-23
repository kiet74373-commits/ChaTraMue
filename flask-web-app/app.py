from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash
import json
import os
from config import Config
from models import db, User, Product, Topping, Order, OrderItem, IceOption, SugarOption, SizeOption, BannerImage

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize extensions
    db.init_app(app)
    
    # Initialize Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Vui lòng đăng nhập để truy cập trang này.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Import and register blueprints
    from routes.main import main_bp
    from routes.auth import auth_bp
    from routes.api import api_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # Add custom template filters
    @app.template_filter('category_name')
    def category_name_filter(category):
        """Convert category slug to display name"""
        category_names = {
            'tra-sua': 'Trà Sữa',
            'tra-truyen-thong': 'Trà Truyền Thống', 
            'tra-trai-cay': 'Trà Trái Cây',
            'tra-hoa': 'Trà Hoa',
            'tra-da': 'Trà Đá',
            'nuoc-ep': 'Nước Ép'
        }
        return category_names.get(category, category.replace('-', ' ').title())
    
    @app.template_filter('vietnam_datetime')
    def vietnam_datetime_filter(dt):
        """Format datetime for Vietnam timezone"""
        if dt is None:
            return ""
        # If datetime is naive (no timezone), assume it's already Vietnam time
        return dt.strftime('%d/%m/%Y %H:%M')
    
    return app

def init_database(app):
    """Initialize database with sample data"""
    with app.app_context():
        # Create all tables (wrap in try/except to show helpful error messages)
        try:
            db.create_all()
        except Exception as e:
            # Import here to avoid top-level dependency if not needed
            from sqlalchemy.exc import OperationalError

            if isinstance(e, OperationalError):
                print("Database connection failed:", e)
                print("Hint: set DB_PASSWORD or DATABASE_URL environment variable to point to your database.")
                print("Skipping database initialization due to connection error.")
                return
            else:
                # Unexpected error — re-raise so it's visible
                raise
        
        # Check if data already exists
        if Product.query.first() is not None:
            print("Database already initialized")
            return
        
        print("Initializing database with sample data...")
        
        # Load data from db.json
        json_file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                                     'Chatramue-Website-Demo-main', 'db.json')
        
        if os.path.exists(json_file_path):
            with open(json_file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Add products
            for product_data in data.get('products', []):
                product = Product(
                    id=int(product_data['id']),
                    slug=product_data['slug'],
                    name=product_data['name'],
                    price=product_data['price'],
                    image=product_data['image'],
                    description=product_data['description'],
                    category=product_data['category'],
                    featured=product_data['featured']
                )
                product.set_available_toppings(product_data.get('availableToppings', []))
                db.session.add(product)
            
            # Add toppings
            for topping_data in data.get('toppings', []):
                topping = Topping(
                    id=topping_data['id'],
                    name=topping_data['name'],
                    price=topping_data['price']
                )
                db.session.add(topping)
            
            # Add ice options
            for ice_data in data.get('iceOptions', []):
                ice_option = IceOption(
                    id=ice_data['id'],
                    name=ice_data['name'],
                    value=ice_data['value']
                )
                db.session.add(ice_option)
            
            # Add sugar options
            for sugar_data in data.get('sugarOptions', []):
                sugar_option = SugarOption(
                    id=sugar_data['id'],
                    name=sugar_data['name'],
                    value=sugar_data['value']
                )
                db.session.add(sugar_option)
            
            # Add size options
            for size_data in data.get('sizeOptions', []):
                size_option = SizeOption(
                    id=size_data['id'],
                    name=size_data['name'],
                    value=size_data['value'],
                    price_multiplier=size_data['priceMultiplier']
                )
                db.session.add(size_option)
            
            # Add banner images
            for banner_data in data.get('bannerImages', []):
                banner = BannerImage(
                    id=int(banner_data['id']),
                    src=banner_data['src']
                )
                db.session.add(banner)
            
            # Create a default admin user
            admin_user = User(
                email='admin@chatramue.com',
                full_name='Administrator',
                phone='0123456789',
                address='123 Đường ABC, Quận 1, TP.HCM'
            )
            admin_user.set_password('admin123')
            db.session.add(admin_user)
            
            db.session.commit()
            print("Database initialized successfully!")
        else:
            print(f"Warning: db.json not found at {json_file_path}")

if __name__ == '__main__':
    app = create_app()
    init_database(app)
    app.run(debug=True)
