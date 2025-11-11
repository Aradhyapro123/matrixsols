# orders/views.py
from django.shortcuts import render, redirect
from .forms import TopupOrderForm
from .models import TopupOrder

def create_topup(request):
    if request.method == 'POST':
        form = TopupOrderForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return render(request, 'orders/success.html')
    else:
        form = TopupOrderForm()
    return render(request, 'orders/topup_form.html', {'form': form})

def list_topups(request):
    orders = TopupOrder.objects.order_by('-created_at')
    return render(request, 'orders/topup_list.html', {'orders': orders})
