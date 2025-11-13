from django.urls import path
from core.views import category_list_view, index, product_detail_view, search_view, category_product_list_view, product_list_view, vendor_detail_view, vendor_list_view


app_name = "core"

urlpatterns = [
    path ('', index, name="index"),
    path ('search/', search_view, name="search"),
    path ('category/', category_list_view, name="category_list"),
    path ('produits/',  product_list_view, name="product_list"),
    path ('product/<pid>/',  product_detail_view, name="product_detail"),
    path ('category/<cid>/',  category_product_list_view, name=" category_product_list"),
    path ('vendors/',  vendor_list_view, name="vendor_list"),
    path ('vendor/<vid>/',  vendor_detail_view, name="vendor_detail"),
 
]