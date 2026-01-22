/* static/js/main.js */

document.addEventListener("DOMContentLoaded", function() {
    
    // تسجيل مكتبة ScrollTrigger
    gsap.registerPlugin(ScrollTrigger);

    // 1. أنميشن الناف بار (ينزل من الأعلى بنعومة)
    gsap.from("nav", {
        y: -100,
        opacity: 0,
        duration: 1.2,
        ease: "power4.out"
    });

    // 2. أنميشن النصوص في الهيدر (الصفحة الرئيسية)
    const heroTexts = document.querySelectorAll(".hero-text");
    if (heroTexts.length > 0) {
        gsap.to(".hero-text", {
            opacity: 1,
            y: 0, // تعود لمكانها الطبيعي
            duration: 1.5,
            stagger: 0.3, // تتابع زمني بين كل عنصر
            ease: "power3.out",
            delay: 0.5
        });
    }

    // 3. أنميشن الأزرار في الهيدر
    const heroBtn = document.querySelector(".hero-btn");
    if (heroBtn) {
        gsap.to(".hero-btn", {
            opacity: 1,
            scale: 1,
            duration: 1,
            ease: "elastic.out(1, 0.5)",
            delay: 1.5
        });
    }

    // 4. أنميشن ظهور المنتجات عند السكرول (Scroll Reveal)
    const productCards = document.querySelectorAll('.product-card');
    if (productCards.length > 0) {
        productCards.forEach((card, index) => {
            gsap.fromTo(card, 
                { opacity: 0, y: 50 }, // الحالة الابتدائية
                {
                    opacity: 1,
                    y: 0,
                    duration: 1,
                    ease: "power2.out",
                    scrollTrigger: {
                        trigger: card,
                        start: "top 85%", // يبدأ عندما يصل العنصر لأسفل الشاشة
                        toggleActions: "play none none reverse" // تشغيل عند النزول وعكسه عند الصعود
                    },
                    delay: index * 0.1 // تأخير بسيط لجمالية التتابع
                }
            );
        });
    }

    // 5. أنميشن الداشبورد (للكروت)
    const statsCards = document.querySelectorAll('.stat-card');
    if (statsCards.length > 0) {
        gsap.from(statsCards, {
            opacity: 0,
            y: 20,
            duration: 0.8,
            stagger: 0.1,
            ease: "back.out(1.7)"
        });
    }
});