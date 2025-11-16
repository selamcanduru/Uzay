from django.contrib import admin
from .models import MenuItem
from .models import MenuItem, RestaurantInfo

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['emoji', 'name', 'price', 'category', 'is_popular']
    list_filter = ['category', 'is_popular']
    search_fields = ['name', 'description']
    list_editable = ['price', 'is_popular']
    ordering = ['category', 'name']

    @admin.register(RestaurantInfo)
    class RestaurantInfoAdmin(admin.ModelAdmin):
         list_display = ['name', 'phone1', 'address']
    
    def has_add_permission(self, request):
        # Sadece 1 tane olsun
        return not RestaurantInfo.objects.exists()