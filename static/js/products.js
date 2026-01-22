const grid = document.getElementById("productsGrid");

const products = getProducts();

products.forEach(product => {
  const card = document.createElement("div");
  card.className = "product-card";

  card.innerHTML = `
    <img src="${product.images[0]}" />
    <h3>${product.name}</h3>
    <p>${product.price} $</p>
    <a href="/products/detail.html?id=${product.id}" class="btn-outline">
      عرض التفاصيل
    </a>
  `;

  grid.appendChild(card);
});
