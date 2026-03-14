let cart=[]
let total=0
function addTocart(product,price){
    cart.push=(product)
    total=total+price
    document.getElementById("cart-count").innerText=cart.length;
    document.getElementById("total-price").innerText=total;
    alert("product+addTocart");
}










