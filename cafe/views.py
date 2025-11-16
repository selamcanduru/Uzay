from django.shortcuts import render
from .models import MenuItem, RestaurantInfo

def home(request):
    menu_items = MenuItem.objects.all()
    
    kahvalti_items = menu_items.filter(category='kahvalti')
    icecek_items = menu_items.filter(category='icecek')
    tatli_items = menu_items.filter(category='tatli')
    
    # Restoran bilgilerini çek
    try:
        restaurant_info = RestaurantInfo.objects.first()
    except:
        restaurant_info = None
    
    context = {
        'menu_items': menu_items,
        'kahvalti_items': kahvalti_items,
        'icecek_items': icecek_items,
        'tatli_items': tatli_items,
        'restaurant_info': restaurant_info,
    }
    
    return render(request, 'cafe/home.html', context)