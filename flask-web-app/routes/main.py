from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from flask_login import login_required, current_user
from models import db, Product, Topping, Order, OrderItem, IceOption, SugarOption, SizeOption, BannerImage
import json

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home():
    """Trang chủ"""
    featured_products = Product.query.filter_by(featured=True).all()
    banner_images = BannerImage.query.all()
    
    return render_template('home.html', 
                         featured_products=featured_products,
                         banners=banner_images)

@main_bp.route('/products')
def products():
    """Trang danh sách sản phẩm"""
    category = request.args.get('category', '')
    search = request.args.get('search', '')
    
    query = Product.query
    
    if category:
        query = query.filter_by(category=category)
    
    if search:
        query = query.filter(Product.name.contains(search))
    
    products = query.all()
    categories = db.session.query(Product.category).distinct().all()
    categories = [cat[0] for cat in categories]
    
    return render_template('products.html', 
                         products=products,
                         categories=categories,
                         current_category=category,
                         search_term=search)

@main_bp.route('/product/<slug>')
def product_detail(slug):
    """Trang chi tiết sản phẩm"""
    product = Product.query.filter_by(slug=slug).first_or_404()
    toppings = Topping.query.all()
    ice_options = IceOption.query.all()
    sugar_options = SugarOption.query.all()
    size_options = SizeOption.query.all()
    
    return render_template('product_detail.html',
                         product=product,
                         toppings=toppings,
                         ice_options=ice_options,
                         sugar_options=sugar_options,
                         size_options=size_options)

@main_bp.route('/cart')
def cart():
    """Trang giỏ hàng"""
    cart_items = session.get('cart', [])
    total = sum(item.get('totalPrice', 0) * item.get('quantity', 1) for item in cart_items)
    
    return render_template('cart.html', cart_items=cart_items, total=total)

@main_bp.route('/add-to-cart', methods=['POST'])
def add_to_cart():
    """Thêm sản phẩm vào giỏ hàng"""
    data = request.get_json()
    product_id = data.get('productId')
    quantity = data.get('quantity', 1)
    
    product = Product.query.get(product_id)
    if not product:
        return jsonify({'success': False, 'message': 'Sản phẩm không tồn tại'})
    
    # Tính toán giá
    base_price = product.price
    size_multiplier = data.get('sizeMultiplier', 1.0)
    toppings_price = data.get('toppingsPrice', 0)
    total_price = int((base_price * size_multiplier) + toppings_price)
    
    cart_item = {
        'id': product.id,
        'cartId': f"{product.id}_{data.get('size', 'M')}_{len(session.get('cart', []))}",
        'name': product.name,
        'price': base_price,
        'image': product.image,
        'quantity': quantity,
        'size': data.get('size', 'M'),
        'iceLevel': data.get('iceLevel', 50),
        'sugarLevel': data.get('sugarLevel', 50),
        'selectedToppings': data.get('selectedToppings', []),
        'toppingsPrice': toppings_price,
        'totalPrice': total_price
    }
    
    # Thêm vào session
    if 'cart' not in session:
        session['cart'] = []
    
    session['cart'].append(cart_item)
    session.modified = True
    
    return jsonify({'success': True, 'message': 'Đã thêm vào giỏ hàng'})

@main_bp.route('/update-cart', methods=['POST'])
def update_cart():
    """Cập nhật giỏ hàng"""
    data = request.get_json()
    cart_id = data.get('cartId')
    action = data.get('action')  # 'increase', 'decrease', 'remove'
    
    if 'cart' not in session:
        return jsonify({'success': False, 'message': 'Giỏ hàng trống'})
    
    cart = session['cart']
    for item in cart:
        if item.get('cartId') == cart_id:
            if action == 'increase':
                item['quantity'] += 1
            elif action == 'decrease':
                item['quantity'] = max(1, item['quantity'] - 1)
            elif action == 'remove':
                cart.remove(item)
            break
    
    session['cart'] = cart
    session.modified = True
    
    return jsonify({'success': True})

@main_bp.route('/checkout')
@login_required
def checkout():
    """Trang thanh toán"""
    cart_items = session.get('cart', [])
    if not cart_items:
        flash('Giỏ hàng trống', 'warning')
        return redirect(url_for('main.cart'))
    
    total = sum(item.get('totalPrice', 0) * item.get('quantity', 1) for item in cart_items)
    
    return render_template('checkout.html', 
                         cart_items=cart_items, 
                         total=total,
                         user=current_user)

@main_bp.route('/place-order', methods=['POST'])
@login_required
def place_order():
    """Đặt hàng"""
    cart_items = session.get('cart', [])
    if not cart_items:
        flash('Giỏ hàng trống', 'warning')
        return redirect(url_for('main.cart'))
    
    # Lấy thông tin khách hàng từ form
    customer_info = {
        'fullName': request.form.get('fullName'),
        'phone': request.form.get('phone'),
        'address': request.form.get('address'),
        'note': request.form.get('note', '')
    }
    
    # Tính tổng tiền
    total = sum(item.get('totalPrice', 0) * item.get('quantity', 1) for item in cart_items)
    
    # Tạo đơn hàng
    order = Order(
        user_id=current_user.id,
        total=total
    )
    order.set_customer_info(customer_info)
    
    db.session.add(order)
    db.session.flush()  # Để lấy order.id
    
    # Tạo order items
    for item in cart_items:
        order_item = OrderItem(
            order_id=order.id,
            product_id=item['id'],
            quantity=item['quantity'],
            price=item['price'],
            size=item.get('size', 'M'),
            ice_level=item.get('iceLevel', 50),
            sugar_level=item.get('sugarLevel', 50),
            toppings_price=item.get('toppingsPrice', 0),
            total_price=item['totalPrice']
        )
        order_item.set_selected_toppings(item.get('selectedToppings', []))
        db.session.add(order_item)
    
    db.session.commit()
    
    # Xóa giỏ hàng
    session.pop('cart', None)
    
    flash('Đặt hàng thành công!', 'success')
    return redirect(url_for('main.order_success', order_id=order.id))

@main_bp.route('/order-success/<int:order_id>')
@login_required
def order_success(order_id):
    """Trang đặt hàng thành công"""
    order = Order.query.filter_by(id=order_id, user_id=current_user.id).first_or_404()
    return render_template('order_success.html', order=order)

@main_bp.route('/profile')
@login_required
def profile():
    """Trang thông tin cá nhân"""
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.order_date.desc()).all()
    return render_template('profile.html', user=current_user, orders=orders)

@main_bp.route('/about')
def about():
    """Trang giới thiệu"""
    return render_template('about.html')

@main_bp.route('/contact')
def contact():
    """Trang liên hệ"""
    return render_template('contact.html')
