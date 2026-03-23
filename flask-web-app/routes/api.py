from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from models import db, Product, Topping, Order, IceOption, SugarOption, SizeOption, BannerImage

api_bp = Blueprint('api', __name__)

@api_bp.route('/products')
def get_products():
    """API lấy danh sách sản phẩm"""
    category = request.args.get('category')
    featured = request.args.get('featured')
    
    query = Product.query
    
    if category:
        query = query.filter_by(category=category)
    
    if featured:
        query = query.filter_by(featured=True)
    
    products = query.all()
    return jsonify([product.to_dict() for product in products])

@api_bp.route('/products/<int:product_id>')
def get_product(product_id):
    """API lấy thông tin chi tiết sản phẩm"""
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict())

@api_bp.route('/toppings')
def get_toppings():
    """API lấy danh sách topping"""
    toppings = Topping.query.all()
    return jsonify([topping.to_dict() for topping in toppings])

@api_bp.route('/options')
def get_options():
    """API lấy tất cả options (ice, sugar, size)"""
    ice_options = IceOption.query.all()
    sugar_options = SugarOption.query.all()
    size_options = SizeOption.query.all()
    
    return jsonify({
        'iceOptions': [option.to_dict() for option in ice_options],
        'sugarOptions': [option.to_dict() for option in sugar_options],
        'sizeOptions': [option.to_dict() for option in size_options]
    })

@api_bp.route('/banners')
def get_banners():
    """API lấy danh sách banner"""
    banners = BannerImage.query.all()
    return jsonify([banner.to_dict() for banner in banners])

@api_bp.route('/orders')
@login_required
def get_user_orders():
    """API lấy danh sách đơn hàng của user"""
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.order_date.desc()).all()
    return jsonify([order.to_dict() for order in orders])

@api_bp.route('/orders/<int:order_id>')
@login_required
def get_order(order_id):
    """API lấy thông tin chi tiết đơn hàng"""
    order = Order.query.filter_by(id=order_id, user_id=current_user.id).first_or_404()
    return jsonify(order.to_dict())

@api_bp.route('/search')
def search_products():
    """API tìm kiếm sản phẩm"""
    query = request.args.get('q', '').strip()
    category = request.args.get('category')
    
    if not query:
        return jsonify([])
    
    search_query = Product.query.filter(Product.name.contains(query))
    
    if category:
        search_query = search_query.filter_by(category=category)
    
    products = search_query.all()
    return jsonify([product.to_dict() for product in products])

@api_bp.route('/categories')
def get_categories():
    """API lấy danh sách danh mục"""
    categories = db.session.query(Product.category).distinct().all()
    categories = [cat[0] for cat in categories]
    return jsonify(categories)

@api_bp.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@api_bp.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return jsonify({'error': 'Internal server error'}), 500
