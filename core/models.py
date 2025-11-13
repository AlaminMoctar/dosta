from django.db import models
from shortuuid.django_fields import ShortUUIDField
from django.utils.html import mark_safe
from userauths.models import User

STATUS_CHOIX= (
    {"process", "Processing"},
    {"shipped", "Shipped"},
    {"deliverred", "Deliverred"},
)

STATUS= (
    {"draft", "Draft"},
    {"desabled", "Desabled"},
    {"in_review", "In_Review"},
    {"rejected", "Rejected"},
    {"published", "Published"},
)

RATING= (
    {1, "★☆☆☆☆"},
    {2, "★★☆☆☆"},
    {3, "★★★☆☆"},
    {4, "★★★★☆"},
    {5, "★★★★★"},
)



def user_directory_file (instance, filename):
    return 'user_{0}/{1}'.format(instance.user.id, filename)


class Category(models.Model):
    cid = ShortUUIDField(unique=True, max_length=100, length=10, prefix="cat", alphabet="abcdefgh12345") 
    title = models.CharField(max_length=250, default="food")
    image = models.ImageField(upload_to="category", default="category.png")

    class Meta: 
        verbose_name_plural = "Categories"

    def category_image(self):
        return mark_safe('<img src="%s" width="50" heigth="50" />' % (self.image.url))   
    def __str__(self):
        return self.title
    
class Tag(models.Model):
    pass    
    
class Vendor(models.Model):
    vid = ShortUUIDField(unique=True, max_length=100, length=10, prefix="ven", alphabet="abcdefgh12345") 
    title = models.CharField(max_length=250, default="Vendeur1")
    description = models.TextField(null=True, blank=True, default="this is ") 
    image = models.ImageField(upload_to=user_directory_file, default='img5.jpg') 
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True) 
    address = models.CharField(max_length=100, default="123 Niamey")
    contact = models.CharField(max_length=100, default="+227 (486) 966")
    chat_resp_time = models.CharField(max_length=100, default="100")
    shipping_ontime = models.CharField(max_length=100, default="100")
    authentic_rating = models.CharField(max_length=100, default="100")
    day_return = models.CharField(max_length=100, default="100")
    warranty_period = models.CharField(max_length=100, default="100")
     
    class Meta: 
        verbose_name_plural = "Vendors"

    def vendeur_image(self):
        return mark_safe('<img src="%s" width="50" heigth="50" />' % (self.image.url))   
    def __str__(self):
        return self.title 
    
class Product(models.Model):
    pid = ShortUUIDField(unique=True, max_length=100, length=10, prefix="pro", alphabet="abcdefgh12345") 
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True) 
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True) 
    title = models.CharField(max_length=250, default="Produit1")   
    image = models.ImageField(upload_to=user_directory_file, default='product.jpg')  
    description = models.TextField(null=True, blank=True, default="this is product")
    price = models.DecimalField(max_digits=9999999,decimal_places=2, default="1.99")
    old_price = models.DecimalField(max_digits=9999999,decimal_places=2, default="2.99")
    specification = models.TextField(null=True, blank=True)
    status_produit = models.CharField(choices=STATUS, max_length=10, default="in_review")
    status = models.BooleanField(default=True)
    in_stock = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    digital = models.BooleanField(default=False)
    sku = ShortUUIDField(unique=True, max_length=100, length=10, prefix="sku", alphabet="1234567890") 
    date = models.DateTimeField(auto_now_add=True)
    update = models.DateTimeField(null=True, blank=True)

    class Meta: 
        verbose_name_plural = "products"

    def produit_image(self):
        return mark_safe('<img src="%s" width="50" heigth="50" />' % (self.image.url))

    def __str__(self):
        return self.title

    def get_pourcentage(self):
        new_price = (self.price / self.old_price)* 100
        return new_price 

class Product_image(models.Model):
    image = models.ImageField(upload_to="product_images",default='icon.png')
    produit = models.ForeignKey(Product, related_name="p_images", on_delete=models.SET_NULL, null=True)
    date = models.DateTimeField(auto_now_add=True)
    class Meta: 
        verbose_name_plural = "Product_images"

class Cart_order(models.Model):
    user   = models.ForeignKey(User,on_delete=models.SET_NULL, null=True)
    price = models.DecimalField(max_digits=9999999,decimal_places=2, default="1.99")
    paid_status = models.BooleanField(default=False)
    order_date = models.DateTimeField(auto_now_add=True)
    status_produit = models.CharField(choices=STATUS_CHOIX, max_length=30, default="processing")

    class Meta: 
        verbose_name_plural = "Cart_order"

class CartOrder_item(models.Model):
    title = models.CharField(max_length=250, default="cartorder1")
    invoice_no = models.CharField(max_length=200)
    status_produit = models.CharField(max_length=200)
    order = models.ForeignKey(Cart_order, on_delete=models.CASCADE)
    item = models.CharField(max_length=200)
    image = models.CharField(max_length=200)
    qantity = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=9999999,decimal_places=2, default="1.99")
    total = models.DecimalField(max_digits=9999999,decimal_places=2, default="1.99")

    class Meta: 
        verbose_name_plural = "cartorder_item"

    def order_image(self):
        return mark_safe('<img src="/media/%s" width="50" heigth="50" />' % (self.image))

class Product_review(models.Model):
    user = models.ForeignKey(User,on_delete=models.SET_NULL, null=True)
    produit = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    review = models.TextField()
    rating = models.IntegerField(choices=RATING, default=None)
    date = models.DateTimeField(auto_now_add=True)        

    class Meta: 
        verbose_name_plural = "produit_reviews"

    def __str__(self):
        return self.produit.title
    def get_rating(self):
        return self.rating

class Wishlist(models.Model):
    user  = models.ForeignKey(User,on_delete=models.SET_NULL, null=True)
    produit = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    date = models.DateTimeField(auto_now_add=True)

    class Meta: 
        verbose_name_plural = "wishlist"
    def __str__(self):
        return self.produit.title  

class Address(models.Model):
    user = models.ForeignKey(User,on_delete=models.SET_NULL, null=True)
    address = models.CharField(max_length=100, null=True)
    status = models.BooleanField(default=False)

    class Meta: 
        verbose_name_plural = "address"             