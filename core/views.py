from django.shortcuts import render,redirect
from core.models import Product, Order, Transaction

def homepage(request):

    products = Product.objects.all()
    orders = Order.objects.all()

    context = {
        'products': products,
        'orders': orders,
    }
    return render(request, 'index.html', context)


def buy_product(request, product_id):
    product = Product.objects.get(id=product_id)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > product.stock:
            return render(request, 'error.html', {'message': 'Insufficient stock available.'})
        
        order = Order.objects.create(product=product, quantity=quantity)
        product.stock -= quantity
        product.save()
        
        transaction = Transaction.objects.create(order=order, status='Pending')
        
        context = {
            'order': order,
            'transaction': transaction,
        }
        return render(request, 'order_confirmation.html', context)
    
    return render(request, 'buy_product.html', {'product': product})


def order_placed(request, t_id):
    transaction = Transaction.objects.get(id=t_id)
    transaction.transaction_id = f"TXNID{transaction.order.id}"
    transaction.status = 'Completed'
    transaction.save()
    order = transaction.order
    order.status = Order.Status.CONFIRMED
    order.save()
    return redirect('homepage')
    

