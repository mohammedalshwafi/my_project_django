let cart = [];

function addToCart(id) {
  const product = getProductById(id);
  cart.push(product);
  alert("تمت الإضافة إلى السلة");
}

function getCart() {
  return cart;
}
console.log("Cart page loaded");
