'use strict';
const MAX_QUANTITY = 10;
const MAX_PRICE = 100000000;
const money = cents => `R$ ${(cents / 100).toFixed(2).replace('.', ',')}`;
function validate(lines) {
  if (!Array.isArray(lines)) throw new TypeError('Expected cart lines');
  const seen = new Set();
  for (const l of lines) {
    if (!l || typeof l.id !== 'string' || !l.id || seen.has(l.id) || typeof l.name !== 'string' || !l.name ||
        !Number.isSafeInteger(l.priceCents) || l.priceCents < 0 || l.priceCents > MAX_PRICE ||
        !Number.isInteger(l.quantity) || l.quantity < 1 || l.quantity > MAX_QUANTITY) throw new RangeError('Invalid cart line');
    seen.add(l.id);
  }
}
function subtotal(lines) {
  validate(lines);
  const value = lines.reduce((sum, l) => sum + l.priceCents * l.quantity, 0);
  if (!Number.isSafeInteger(value)) throw new RangeError('Cart total overflow');
  return value;
}
function changeQuantity(lines, id, delta) {
  validate(lines);
  if (delta !== 1 && delta !== -1) throw new RangeError('Invalid delta');
  if (!lines.some(l => l.id === id)) throw new RangeError('Unknown item');
  return lines.map(l => l.id === id ? {...l, quantity: Math.max(1, Math.min(MAX_QUANTITY, l.quantity + delta))} : {...l});
}
const styles = {
  card: {backgroundColor:'#FFFFFF', borderRadius:16, padding:16, borderWidth:1, borderColor:'#E2E8F0', width:'100%'},
  title: {fontSize:18, fontWeight:'700', color:'#142638', marginBottom:12},
  row: {flexDirection:'row', alignItems:'center', justifyContent:'space-between', gap:8, marginBottom:12},
  name:{fontSize:15,color:'#142638',fontWeight:'600'}, detail:{fontSize:13,color:'#526578'},
  controls:{flexDirection:'row',alignItems:'center',gap:8},
  button:{width:44,height:44,borderRadius:12,backgroundColor:'#E8F1F2',alignItems:'center',justifyContent:'center'},
  buttonText:{fontSize:20,color:'#0D6865',fontWeight:'700'},
  total:{fontSize:18,fontWeight:'700',color:'#142638'},
};
// Adapter is dependency-injected so the same component tree is inspectable without a native runtime.
function createCartView(h, {View, Text, Pressable}) {
  return function CartView({lines,onChange}) {
    const total = subtotal(lines);
    return h(View,{testID:'cart-card',style:styles.card},
      h(Text,{testID:'cart-title',style:styles.title,accessibilityRole:'header'},'Seu pedido'),
      ...lines.map(l => h(View,{key:l.id,style:styles.row},
        h(View,{style:{flex:1}},h(Text,{style:styles.name},l.name),h(Text,{style:styles.detail},money(l.priceCents))),
        h(View,{style:styles.controls},
          h(Pressable,{testID:`minus-${l.id}`,accessibilityRole:'button',accessibilityLabel:`Diminuir ${l.name}`,accessibilityState:{disabled:l.quantity===1},disabled:l.quantity===1,style:styles.button,onPress:()=>onChange(l.id,-1)},h(Text,{style:styles.buttonText},'−')),
          h(Text,{testID:`quantity-${l.id}`,style:styles.name},String(l.quantity)),
          h(Pressable,{testID:`plus-${l.id}`,accessibilityRole:'button',accessibilityLabel:`Aumentar ${l.name}`,accessibilityState:{disabled:l.quantity===MAX_QUANTITY},disabled:l.quantity===MAX_QUANTITY,style:styles.button,onPress:()=>onChange(l.id,1)},h(Text,{style:styles.buttonText},'+'))))),
      h(View,{style:{...styles.row,marginBottom:0}},h(Text,{style:styles.name},'Subtotal'),h(Text,{testID:'cart-total',style:styles.total},money(total))));
  };
}
module.exports = {subtotal,changeQuantity,createCartView};
