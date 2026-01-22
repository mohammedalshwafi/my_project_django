// إظهار السنة في الفوتر
document.querySelectorAll('#year, #year2').forEach(el => {
  if (el) el.textContent = new Date().getFullYear();
});

// زر القائمة للجوال
document.querySelectorAll('.menu-toggle').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelector('.main-nav').classList.toggle('open');
  });
});

// تسجيل الدخول
document.getElementById('loginForm')?.addEventListener('submit', e => {
  e.preventDefault();
  alert("تم تسجيل الدخول (محاكاة).");
});

// إنشاء حساب
document.getElementById('registerForm')?.addEventListener('submit', e => {
  e.preventDefault();
  const pw1 = document.getElementById('pw1').value;
  const pw2 = document.getElementById('pw2').value;
  if (pw1 !== pw2) { alert("كلمتا المرور غير متطابقتين"); return; }
  alert("تم إنشاء الحساب (محاكاة).");
});

// طلب شراء
document.getElementById('orderForm')?.addEventListener('submit', e => {
  e.preventDefault();
  alert("تم إرسال طلبك، سنتواصل معك قريبًا.");
});

// نموذج الاتصال
document.getElementById('contactForm')?.addEventListener('submit', e => {
  e.preventDefault();
  alert("تم إرسال رسالتك.");
});

// إضافة للسلة
function addToCart(productName) {
  alert(productName + " أضيف إلى السلة (محاكاة).");
}

// بحث عن المنتجات
document.getElementById('search')?.addEventListener('input', fu
  nction() {
  const query = this.value.toLowerCase();
  document.querySelectorAll('.product-card').forEach(card => {
    const title = card.querySelector('h3').textContent.toLowerCase();
    card.style.display = title.includes(query) ? '' : 'none';
  });
});

// فرز (محاكاة)
document.getElementById('sort')?.addEventListener('change', function() {
  alert("تم اختيار الفرز: " + this.value);
});

// عداد تنازلي للعرض
(function countdown() {
  const target = new Date();
  target.setDate(target.getDate() + 7);
  function update() {
    const now = new Date();
    const diff = Math.max(0, target - now);
    const d = Math.floor(diff / (1000*60*60*24));
    const h = Math.floor((diff / (1000*60*60)) % 24);
    const m = Math.floor((diff / (1000*60)) % 60);
    const s = Math.floor((diff / 1000) % 60);
    if (document.getElementById('days')) {
      document.getElementById('days').textContent = d;
      document.getElementById('hours').textContent = h;
      document.getElementById('minutes').textContent = m;
      document.getElementById('seconds').textContent = s;
    }
    if (diff > 0) setTimeout(update, 1000);
  }
  update();
})();