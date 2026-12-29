from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from shop.models import Product
from .cart import Cart
from django.views.decorators.http import require_POST
from django.contrib import messages
# Create your views here.


@require_POST
def add_to_cart(request, product_id):
    try:
        cart = Cart(request)
        product = get_object_or_404(Product, id=product_id)
        cart.add(product)
        context = {
            'item_count': len(cart),
            'total_price': cart.get_total_price()
        }
        return JsonResponse(context)

    except:
        return JsonResponse({'error':'Invalid request'})



def card_detail(request):
    cart = Cart(request)
    quantity_products = len(cart)
    discount_applied = bool(request.session.get('discount_code'))

    context = {
        'cart': cart,
        'quantity_products': quantity_products,
        'discount_applied': discount_applied
    }
    return render(request, 'cart/card_detail.html',context)

@require_POST
def update_quantity(request):
    itemid = request.POST.get('item_id')
    action = request.POST.get('action')
    try:
        product = get_object_or_404(Product, id=itemid)
        cart = Cart(request)
        if action == 'add':
            cart.add(product)
        elif action == 'decrease':
            cart.decrease(product)
        context = {
            'item_count': len(cart),
            'quantity': cart.cart[itemid]['quantity'],
            # 'total':cart.cart[itemid]['quantity'] * cart.cart[itemid]['price'],
            'total':cart.cart[itemid]['quantity'] * product.new_price,
            'total_price': cart.get_total_price(),
            'final_price': cart.get_final_price(),
            'success': True
        }
        return JsonResponse(context)
    except:
        return JsonResponse({'success':False,'error':'item not found'})

@require_POST
def remove_item(request):
    itemid = request.POST.get('item_id')
    try:
        product = get_object_or_404(Product, id=itemid)
        cart = Cart(request)
        cart.remove(product)

        context = {
            'item_count': len(cart),
            'total_price': cart.get_total_price(),
            'final_price': cart.get_final_price(),
            'success': True
        }
        return JsonResponse(context)
    except:
        return JsonResponse({'success': False, 'error': 'item not found'})


