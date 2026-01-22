from django.contrib import admin
# استدعاء الجداول من ملف models.py
from .models import Category, Product, Order, OrderItem

# 1. تسجيل جدول الأقسام
admin.site.register(Category)

# 2. تسجيل جدول المنتجات (مع تحسين العرض)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'stock', 'is_featured') # الأعمدة التي تظهر في القائمة
    list_editable = ('price', 'stock', 'is_featured') # إمكانية التعديل السريع
    search_fields = ('name',) # مربع بحث
    list_filter = ('category', 'is_featured') # فلتر جانبي

admin.site.register(Product, ProductAdmin)

# 3. تسجيل جدول الطلبات
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'ordered_date', 'complete')
    list_filter = ('status', 'ordered_date')

admin.site.register(Order, OrderAdmin)

# 4. تسجيل عناصر الطلب (اختياري، لكن مفيد للمراقبة)
admin.site.register(OrderItem)

# --- تحسينات جمالية للوحة التحكم (اختياري) ---
admin.site.site_header = "إدارة متجر Luxe Home"
admin.site.site_title = "لوحة تحكم المتجر"
admin.site.index_title = "أهلاً بك في إدارة المنتجات والطلبات"