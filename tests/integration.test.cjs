const {test}=require('node:test');const assert=require('node:assert/strict');
const {subtotal,changeQuantity}=require('../modules/cart/src');const {quote}=require('../modules/delivery/src');
test('I01 — cart and delivery compose via cents, no direct dependency',()=>{const lines=[{id:'meal',name:'Bowl',priceCents:4000,quantity:1}];assert.equal(quote(subtotal(lines),'standard').totalCents,4790);const updated=changeQuantity(lines,'meal',1);assert.equal(quote(subtotal(updated),'standard').totalCents,8000);assert.equal(quote(subtotal(updated),'express').totalCents,9490);});
