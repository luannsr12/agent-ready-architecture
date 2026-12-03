'use strict';
const money = cents => `R$ ${(cents / 100).toFixed(2).replace('.', ',')}`;
function quote(subtotalCents, mode) {
  if (!Number.isSafeInteger(subtotalCents) || subtotalCents < 0) throw new RangeError('Invalid subtotal');
  if (mode !== 'standard' && mode !== 'express') throw new RangeError('Unknown delivery mode');
  const feeCents = mode === 'express' ? 1490 : subtotalCents >= 8000 ? 0 : 790;
  const totalCents = subtotalCents + feeCents;
  if (!Number.isSafeInteger(totalCents)) throw new RangeError('Total overflow');
  return {feeCents,totalCents};
}
const styles = {
  card:{backgroundColor:'#FFFFFF',borderRadius:16,padding:16,borderWidth:1,borderColor:'#E2E8F0',width:'100%'},
  title:{fontSize:18,fontWeight:'700',color:'#142638',marginBottom:12},
  option:{minHeight:56,borderRadius:12,borderWidth:1,padding:12,marginBottom:8,flexDirection:'row',alignItems:'center',justifyContent:'space-between'},
  label:{fontSize:15,fontWeight:'600',color:'#142638'},detail:{fontSize:13,color:'#526578'},
  total:{fontSize:18,fontWeight:'700',color:'#142638'},
};
function createDeliveryView(h,{View,Text,Pressable}) {
  return function DeliveryView({subtotalCents,mode,onSelect}) {
    const selectedQuote = quote(subtotalCents,mode);
    return h(View,{testID:'delivery-card',style:styles.card},
      h(Text,{testID:'delivery-title',style:styles.title,accessibilityRole:'header'},'Entrega'),
      ...[['standard','Padrão','35–50 min'],['express','Expressa','15–25 min']].map(([id,label,eta])=>{
        const selected = id === mode, {feeCents} = quote(subtotalCents,id);
        return h(Pressable,{key:id,testID:`delivery-${id}`,accessibilityRole:'radio',accessibilityLabel:label,accessibilityState:{checked:selected},onPress:()=>onSelect(id),style:{...styles.option,borderColor:selected?'#0D6865':'#E2E8F0',backgroundColor:selected?'#E8F1F2':'#FFFFFF'}},
          h(View,null,h(Text,{style:styles.label},label),h(Text,{style:styles.detail},eta)),h(Text,{style:styles.label},feeCents===0?'Grátis':money(feeCents)));
      }),
      h(View,{style:{flexDirection:'row',justifyContent:'space-between',marginTop:8}},h(Text,{style:styles.label},'Total com entrega'),h(Text,{testID:'delivery-total',style:styles.total},money(selectedQuote.totalCents))));
  };
}
module.exports = {quote,createDeliveryView};
