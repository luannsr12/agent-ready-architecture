import React, {useState} from 'react';
import {View, Text, Pressable, ScrollView, SafeAreaView, StatusBar, StyleSheet} from 'react-native';
const {subtotal,changeQuantity,createCartView} = require('./modules/cart/src');
const {createDeliveryView} = require('./modules/delivery/src');
const primitives = {View,Text,Pressable};
const Cart = createCartView(React.createElement,primitives);
const Delivery = createDeliveryView(React.createElement,primitives);
const initial = [{id:'meal',name:'Bowl da casa',priceCents:3890,quantity:1},{id:'juice',name:'Suco natural',priceCents:1290,quantity:1}];
export default function App() {
  const [lines,setLines] = useState(initial);
  const [mode,setMode] = useState('standard');
  return <SafeAreaView style={s.safe}><StatusBar barStyle="dark-content" backgroundColor="#F2F6F7"/>
    <ScrollView contentContainerStyle={s.scroll}>
      <View style={s.page}>
        <Text style={s.eyebrow}>AGENT READY  /  DEMO 01</Text>
        <Text style={s.heading} accessibilityRole="header">Checkout modular</Text>
        <Text style={s.subtitle}>Dois módulos independentes. Um contrato verificável por módulo.</Text>
        <Cart lines={lines} onChange={(id,delta)=>setLines(prev=>changeQuantity(prev,id,delta))}/>
        <Delivery subtotalCents={subtotal(lines)} mode={mode} onSelect={setMode}/>
        <View style={s.note}><Text style={s.noteTitle}>Ambiente de demonstração</Text><Text style={s.subtitle}>Sem pagamento ou pedido real. Experimente alterar a quantidade e a modalidade de entrega.</Text></View>
      </View>
    </ScrollView></SafeAreaView>;
}
const s=StyleSheet.create({safe:{flex:1,backgroundColor:'#F2F6F7'},scroll:{alignItems:'center',padding:20,paddingTop:32},page:{width:'100%',maxWidth:520,gap:16},eyebrow:{fontSize:11,fontWeight:'700',letterSpacing:2,color:'#0D6865'},heading:{fontSize:30,fontWeight:'800',color:'#142638'},subtitle:{fontSize:14,lineHeight:21,color:'#526578'},note:{padding:16,backgroundColor:'#E8F1F2',borderRadius:16,gap:6},noteTitle:{fontSize:14,fontWeight:'700',color:'#0D6865'}});
