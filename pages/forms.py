# pages/forms.py
from django import forms
from .models import Product, Order
from django.contrib.auth.models import User

# 1. فورم تسجيل مستخدم جديد (Register Form)
class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label="كلمة المرور")
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="تأكيد كلمة المرور")

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password']

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password')
        p2 = cleaned_data.get('confirm_password')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("كلمات المرور غير متطابقة")

# 2. فورم إضافة منتج (للوحة التحكم)
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'price', 'old_price', 'description', 'image', 'stock', 'is_featured', 'label']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

# 3. فورم إتمام الطلب (Checkout Form)
class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['address'] # يمكن إضافة حقول أخرى لو اضفناها للمودل مثل الهاتف
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'price', 'old_price', 'description', 'image', 'stock', 'is_featured', 'label']
        
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full bg-white/5 border border-gray-700 text-white p-3 rounded-xl focus:border-royal-gold outline-none transition'}),
            'category': forms.Select(attrs={'class': 'w-full bg-white/5 border border-gray-700 text-white p-3 rounded-xl focus:border-royal-gold outline-none'}),
            'price': forms.NumberInput(attrs={'class': 'w-full bg-white/5 border border-gray-700 text-white p-3 rounded-xl focus:border-royal-gold outline-none'}),
            'old_price': forms.NumberInput(attrs={'class': 'w-full bg-white/5 border border-gray-700 text-white p-3 rounded-xl focus:border-royal-gold outline-none'}),
            'stock': forms.NumberInput(attrs={'class': 'w-full bg-white/5 border border-gray-700 text-white p-3 rounded-xl focus:border-royal-gold outline-none'}),
            'label': forms.Select(attrs={'class': 'w-full bg-white/5 border border-gray-700 text-white p-3 rounded-xl focus:border-royal-gold outline-none'}),
            'description': forms.Textarea(attrs={'class': 'w-full bg-white/5 border border-gray-700 text-white p-3 rounded-xl focus:border-royal-gold outline-none', 'rows': 4}),
            'is_featured': forms.CheckboxInput(attrs={'class': 'w-5 h-5 accent-royal-gold'}),
            'image': forms.FileInput(attrs={'class': 'w-full text-gray-400 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-royal-gold file:text-black hover:file:bg-white'}),
        }