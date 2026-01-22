// API MOCK (سيُستبدل لاحقًا بـ Django API)

const PRODUCTS = [
  {
    id: 1,
    name: "سرير مودرن",
    price: 1200,
    description: "سرير عصري بخامات عالية الجودة",
    images: [
      "/static/images/bed1.jpg",
      "/static/images/bed2.jpg"
    ],
    videos: [
      "/static/videos/bed1.mp4"
    ]
  },
  {
    id: 2,
    name: "سرير كلاسيك",
    price: 1500,
    description: "تصميم كلاسيكي فاخر من الخشب الطبيعي",
    images: [
      "/static/images/bed3.jpg"
    ],
    videos: []
  }
];

function getProducts() {
  return PRODUCTS;
}

function getProductById(id) {
  return PRODUCTS.find(p => p.id === id);
}
