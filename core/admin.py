from django.contrib import admin

from .models import *

admin.site.register({Brand, Product, Comment, Image, Cart, Favorite_product, Order, Slider})
