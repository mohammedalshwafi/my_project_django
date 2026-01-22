from django.db import models
from django.contrib.auth.models import User

# 1. جدول الأقسام (Category)
# العلاقة: القسم الواحد يحتوي على عدة منتجات (One-To-Many)
class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="اسم القسم")
    image = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name="صورة القسم")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "قسم"
        verbose_name_plural = "الأقسام"


# 2. جدول المنتجات (Product)
# العلاقة: يرتبط بجدول Category (ForeignKey)
class Product(models.Model):
    # خيارات لحالة المنتج (يظهر شريط صغير على الصورة)
    LABEL_CHOICES = (
        ('N', 'جديد (New)'),
        ('B', 'الأكثر مبيعاً (Best Seller)'),
        ('S', 'خصم (Sale)'),
    )

    name = models.CharField(max_length=200, verbose_name="اسم المنتج")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="القسم")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="السعر الحالي")
    old_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="السعر القديم (للخصم)")
    description = models.TextField(verbose_name="وصف المنتج")
    
    # الصور
    image = models.ImageField(upload_to='products/', verbose_name="الصورة الرئيسية")
    
    # خصائص إضافية
    label = models.CharField(choices=LABEL_CHOICES, max_length=1, blank=True, null=True, verbose_name="علامة مميزة")
    is_featured = models.BooleanField(default=False, verbose_name="عرض في الرئيسية؟") # هل يظهر في الصفحة الأولى؟
    stock = models.IntegerField(default=10, verbose_name="الكمية المتوفرة")
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "منتج"
        verbose_name_plural = "المنتجات"
        ordering = ['-created_at']


# 3. جدول الطلبات (Order)
# العلاقة: يرتبط بالمستخدم User (ForeignKey)
class Order(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'قيد الانتظار'),
        ('Processing', 'جاري التجهيز'),
        ('Shipped', 'تم الشحن'),
        ('Delivered', 'تم التوصيل'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="العميل")
    ordered_date = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الطلب")
    complete = models.BooleanField(default=False, verbose_name="مكتمل؟")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending', verbose_name="حالة الطلب")
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name="عنوان التوصيل")

    def __str__(self):
        return f"Order #{self.id} - {self.user.username}"

    # دالة لحساب إجمالي الفاتورة كاملة
    @property
    def get_cart_total(self):
        orderitems = self.orderitem_set.all()
        total = sum([item.get_total for item in orderitems])
        return total

    class Meta:
        verbose_name = "طلب"
        verbose_name_plural = "الطلبات"


# 4. جدول عناصر الطلب (OrderItem)
# هذا الجدول الوسيط يربط الطلب بالمنتجات (Many-To-Many Logic)
# يحتوي على ForeignKey للمنتج و ForeignKey للطلب
class OrderItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, verbose_name="المنتج")
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name="الطلب")
    quantity = models.IntegerField(default=1, null=True, blank=True, verbose_name="الكمية")
    date_added = models.DateTimeField(auto_now_add=True)

    # دالة لحساب سعر الكمية لهذا المنتج (مثلاً: 2 كراسي * 100 دولار = 200)
    @property
    def get_total(self):
        if self.product:
            return self.product.price * self.quantity
        return 0

    def __str__(self):
        return f"{self.quantity} of {self.product.name}"