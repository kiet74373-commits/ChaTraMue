// Main JavaScript for ChaTraMue website
document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'))
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl)
    });

    // Initialize toasts
    var toastElList = [].slice.call(document.querySelectorAll('.toast'))
    var toastList = toastElList.map(function (toastEl) {
        return new bootstrap.Toast(toastEl)
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        const alerts = document.querySelectorAll('.alert-dismissible');
        alerts.forEach(function(alert) {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);

    // Shopping cart functions
    updateCartDisplay();
});

// Cart Management
let cart = JSON.parse(localStorage.getItem('chatramue_cart')) || [];

function addToCart(product, options = {}) {
    const cartItem = {
        id: product.id,
        cartId: `${product.id}_${options.size || 'M'}_${Date.now()}`,
        name: product.name,
        price: product.price,
        image: product.image,
        quantity: options.quantity || 1,
        size: options.size || 'M',
        iceLevel: options.iceLevel || 50,
        sugarLevel: options.sugarLevel || 50,
        selectedToppings: options.selectedToppings || [],
        toppingsPrice: options.toppingsPrice || 0,
        totalPrice: calculateItemPrice(product.price, options)
    };

    // Send to server
    fetch('/add-to-cart', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            productId: product.id,
            quantity: cartItem.quantity,
            size: cartItem.size,
            sizeMultiplier: getSizeMultiplier(cartItem.size),
            iceLevel: cartItem.iceLevel,
            sugarLevel: cartItem.sugarLevel,
            selectedToppings: cartItem.selectedToppings,
            toppingsPrice: cartItem.toppingsPrice
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification('Đã thêm vào giỏ hàng!', 'success');
            updateCartDisplay();
        } else {
            showNotification(data.message || 'Có lỗi xảy ra', 'error');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Có lỗi xảy ra khi thêm vào giỏ hàng', 'error');
    });
}

function calculateItemPrice(basePrice, options) {
    const sizeMultiplier = getSizeMultiplier(options.size || 'M');
    const toppingsPrice = options.toppingsPrice || 0;
    return Math.round((basePrice * sizeMultiplier) + toppingsPrice);
}

function getSizeMultiplier(size) {
    const multipliers = {
        'S': 0.8,
        'M': 1.0,
        'L': 1.2
    };
    return multipliers[size] || 1.0;
}

function updateCartQuantity(cartId, action) {
    fetch('/update-cart', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            cartId: cartId,
            action: action
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            location.reload(); // Reload to update cart display
        } else {
            showNotification('Có lỗi xảy ra khi cập nhật giỏ hàng', 'error');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Có lỗi xảy ra', 'error');
    });
}

function updateCartDisplay() {
    // This will be handled by the server-side template
    // Just update the cart count badge if needed
    const cartCountElement = document.getElementById('cart-count');
    if (cartCountElement) {
        // Cart count is already rendered by server
    }
}

// Notification System
function showNotification(message, type = 'info') {
    // Create toast notification
    const toastHtml = `
        <div class="toast align-items-center text-white bg-${type === 'error' ? 'danger' : type} border-0" role="alert" aria-live="assertive" aria-atomic="true">
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        </div>
    `;
    
    // Add to toast container
    let toastContainer = document.querySelector('.toast-container');
    if (!toastContainer) {
        toastContainer = document.createElement('div');
        toastContainer.className = 'toast-container position-fixed top-0 end-0 p-3';
        toastContainer.style.zIndex = '1055';
        document.body.appendChild(toastContainer);
    }
    
    toastContainer.insertAdjacentHTML('beforeend', toastHtml);
    
    // Show the toast
    const toastElement = toastContainer.lastElementChild;
    const toast = new bootstrap.Toast(toastElement);
    toast.show();
    
    // Remove from DOM after hidden
    toastElement.addEventListener('hidden.bs.toast', function() {
        toastElement.remove();
    });
}

// Form Validation
function validateForm(formElement) {
    const inputs = formElement.querySelectorAll('input[required], textarea[required], select[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('is-invalid');
            isValid = false;
        } else {
            input.classList.remove('is-invalid');
        }
    });
    
    return isValid;
}

// Product Search
function searchProducts(query) {
    if (query.length < 2) return;
    
    fetch(`/api/search?q=${encodeURIComponent(query)}`)
        .then(response => response.json())
        .then(products => {
            displaySearchResults(products);
        })
        .catch(error => {
            console.error('Search error:', error);
        });
}

function displaySearchResults(products) {
    // Implementation depends on where search results should be displayed
    console.log('Search results:', products);
}

// Utility Functions
function formatCurrency(amount) {
    return new Intl.NumberFormat('vi-VN', {
        style: 'currency',
        currency: 'VND'
    }).format(amount);
}

function formatNumber(number) {
    return new Intl.NumberFormat('vi-VN').format(number);
}

// Loading States
function showLoading(element) {
    element.classList.add('loading');
    element.disabled = true;
}

function hideLoading(element) {
    element.classList.remove('loading');
    element.disabled = false;
}

// Image Lazy Loading
function lazyLoadImages() {
    const images = document.querySelectorAll('img[data-src]');
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.remove('lazy');
                imageObserver.unobserve(img);
            }
        });
    });

    images.forEach(img => imageObserver.observe(img));
}

// Initialize lazy loading if images exist
if (document.querySelectorAll('img[data-src]').length > 0) {
    lazyLoadImages();
}
