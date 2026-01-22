// Dashboard JS
console.log("Dashboard loaded");

// تأكيد قبل الحذف
document.querySelectorAll(".delete-btn").forEach(btn => {
  btn.addEventListener("click", e => {
    if (!confirm("هل أنت متأكد من الحذف؟")) {
      e.preventDefault();
    }
  });
});

// تغيير حالة الطلب (واجهة فقط)
document.querySelectorAll(".status").forEach(status => {
  status.addEventListener("click", () => {
    status.classList.toggle("completed");
  });
});
