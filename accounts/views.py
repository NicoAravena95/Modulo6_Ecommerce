from django.shortcuts import render

# Create your views here.

from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'accounts/home.html')

@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')

@login_required
def productos(request):
    productos_list = [
        {'nombre': 'Manzana Fuji', 'precio': 1200, 'stock': 50},
        {'nombre': 'Pera de agua', 'precio': 900, 'stock': 30},
        {'nombre': 'Naranja', 'precio': 800, 'stock': 80},
        {'nombre': 'Uva sin pepas', 'precio': 1500, 'stock': 10},
        {'nombre': 'Kiwi', 'precio': 1100, 'stock': 25},
    ]
    return render(request, 'accounts/productos.html', {'productos': productos_list})
