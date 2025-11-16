from django.db import models

class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ('kahvalti', 'Kahvaltı'),
        ('icecek', 'İçecekler'),
        ('tatli', 'Tatlılar'),
    ]
    
    name = models.CharField(max_length=100, verbose_name="Ürün Adı")
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Fiyat")
    description = models.TextField(verbose_name="Açıklama")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name="Kategori")
    is_popular = models.BooleanField(default=False, verbose_name="Popüler mi?")
    emoji = models.CharField(max_length=10, default="🍽️", verbose_name="Emoji")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Menü Ürünü"
        verbose_name_plural = "Menü Ürünleri"
        ordering = ['category', 'name']
    
    def __str__(self):
        return f"{self.emoji} {self.name} - ₺{self.price}"
    

    '''Hakkimizda kisminin hazirlanmasi'''
class RestaurantInfo(models.Model):
    name = models.CharField(max_length=100, default="Uzay Kahvaltı & Kafe", verbose_name="Restoran Adı")
    description = models.TextField(verbose_name="Açıklama")
    address = models.TextField(verbose_name="Adres")
    phone1 = models.CharField(max_length=20, verbose_name="Telefon 1")
    phone2 = models.CharField(max_length=20, blank=True, verbose_name="Telefon 2")
    email = models.EmailField(blank=True, verbose_name="E-posta")
    
    # Çalışma Saatleri
    breakfast_start = models.TimeField(default="08:00", verbose_name="Kahvaltı Başlangıç")
    breakfast_end = models.TimeField(default="12:00", verbose_name="Kahvaltı Bitiş")
    cafe_start = models.TimeField(default="12:00", verbose_name="Kafe Başlangıç")
    cafe_end = models.TimeField(default="22:00", verbose_name="Kafe Bitiş")
    
    # Sosyal Medya
    instagram = models.URLField(blank=True, verbose_name="Instagram")
    facebook = models.URLField(blank=True, verbose_name="Facebook")
    twitter = models.URLField(blank=True, verbose_name="Twitter")
    
    class Meta:
        verbose_name = "Restoran Bilgisi"
        verbose_name_plural = "Restoran Bilgileri"
    
    def __str__(self):
        return self.name
    