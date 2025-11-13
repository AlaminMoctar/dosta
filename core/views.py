from django.shortcuts import render
from core.models import Product, Category, Vendor, Product_image, Product_review, Cart_order, CartOrder_item, Wishlist, Address


def index(request):
    produits = Product.objects.all() 

    context = {
        "produits": produits 
    }

    return render(request, 'core/index.html', context)

def category_list_view(request):
    categories = Category.objects.all()
    context = {
        "categories":categories 
    }
    return render(request, 'core/category_list.html', context)

def product_list_view(request):
    produits = Product.objects.filter(status_produit="Published")
    context = {
        "produits": produits 
    }

    return render(request, 'core/product_list.html', context)


def search_view(request):
    query = request.GET.get("q")

    produits = [] # Initialise une liste vide de produits
    if query: # Si une requête de recherche existe
        produits = Product.objects.filter(title__icontains=query).order_by("-date")
    context = {
        "produits": produits,
        "query": query,
    }
    return render(request, 'core/search.html', context)


def category_product_list_view(request, cid):
    category = Category.objects.get(cid=cid)
    product = Product.objects.filter(status_produit="Published", category=category)

    context = {
        "category": category,
        "product": product
    }

    return render(request, 'core/category_product_list.html', context)

def vendor_list_view(request):
    vendor = Vendor.objects.all
    
    context = {
        "vendor": vendor,
    }
    return render(request, 'core/vendors_list.html', context)

def vendor_detail_view(request, vid):
    vendor = Vendor.objects.get(vid=vid)
    
    context = {
        "vendor": vendor,
    }
    return render(request, 'core/vendor_detail.html', context)

def product_detail_view(request, pid):
    product = Product.objects.get(pid=pid)
    p_image = product.p_images.all()
    
    context = {
        "p": product,
        "p_image": p_image,
    }
    return render(request, 'core/product_detail.html', context, pid)