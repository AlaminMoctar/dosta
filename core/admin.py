from django.contrib import admin
from core.models import Product, Category, Vendor, Product_image, Product_review, Cart_order, CartOrder_item, Wishlist, Address

class Produit_images_Admin(admin.TabularInline):
    model = Product_image


class Produit_Admin(admin.ModelAdmin):
    inlines = [Produit_images_Admin]
    list_display = [ 'user','title', 'produit_image', 'price', 'featured','status_produit', 'pid']

class Category_Admin(admin.ModelAdmin):
    list_display = ['title', 'category_image']

class Vendeur_Admin(admin.ModelAdmin):
    list_display = ['title', 'vendeur_image'] 

class Cartorder_Admin(admin.ModelAdmin):
    list_display = ['user','price', 'paid_status','order_date','status_produit']       


class CartorderItems_Admin(admin.ModelAdmin):
    list_display = ['order','invoice_no', 'price', 'item','image','qantity', 'total']   

class Produitreview_Admin(admin.ModelAdmin):
    list_display = ['user','produit', 'review','date','rating']  

class wishlist_Admin(admin.ModelAdmin):
    list_display = ['user','produit','date']    

class Address_Admin(admin.ModelAdmin):
    list_display = ['user','address','status']    


admin.site.register(Product, Produit_Admin)
admin.site.register(Category, Category_Admin)
admin.site.register(Vendor, Vendeur_Admin)
admin.site.register(Cart_order, Cartorder_Admin)
admin.site.register(CartOrder_item, CartorderItems_Admin)
admin.site.register(Product_review, Produitreview_Admin)
admin.site.register(Wishlist, wishlist_Admin)
admin.site.register(Address, Address_Admin)