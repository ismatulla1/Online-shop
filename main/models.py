from django.db import models
from django.db.models import TextChoices

class ColorChoices(TextChoices):
    BLACK = 'black', 'Black'
    WHITE = 'white', 'White'
    RED = 'red', 'Red'
    BLUE = 'blue', 'Blue'
    GREEN = 'green', 'Green'
    YELLOW = 'yellow', 'Yellow'
    ORANGE = 'orange', 'Orange'
    PURPLE = 'purple', 'Purple'
    PINK = 'pink', 'Pink'
    GRAY = 'gray', 'Gray'


class DeliveryTimeChoices(TextChoices):
    SAME_DAY = 'same_day', 'Same Day'
    ONE_TWO_DAYS = '1_2_days', '1–2 Days'
    TWO_THREE_DAYS = '2_3_days', '2–3 Days'
    THREE_FOUR_DAYS = '3_4_days', '3–4 Days'
    FOUR_FIVE_DAYS = '4_5_days', '4–5 Days'
    FIVE_SEVEN_DAYS = '5_7_days', '5–7 Days'
    ONE_TWO_WEEKS = '1_2_weeks', '1–2 Weeks'
    TWO_THREE_WEEKS = '2_3_weeks', '2–3 Weeks'
    ONE_MONTH = '1_month', '1 Month'
    TWO_MONTHS = '2_months', '2 Months'
    

class Category(models.Model):
    name = models.CharField(max_length=50)
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.FileField(upload_to='image/category')

    def __str__(self):
        return self.name
    

class SubCategory(models.Model):
    name = models.CharField(max_length=100)
    image = models.FileField(upload_to='image/sub-category')
    color = models.CharField(max_length=50,choices=ColorChoices.choices,default=ColorChoices.BLACK)
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name="subcategory")

    def __str__(self):
        return self.name
    

class Product(models.Model):
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=8,decimal_places=2)
    description = models.TextField()
    main_image = models.FileField(upload_to='image/product')
    color = models.CharField(max_length=50,choices=ColorChoices.choices,default=ColorChoices.WHITE)
    quantity = models.PositiveIntegerField(default=1)
    country = models.ForeignKey('Country',on_delete=models.CASCADE,related_name='product')
    guarantee = models.PositiveSmallIntegerField(default=1)
    delivery_time = models.CharField(max_length=30,choices=DeliveryTimeChoices.choices,default=DeliveryTimeChoices.THREE_FOUR_DAYS)
    review = models.PositiveIntegerField(default=0)
    size =  models.CharField

