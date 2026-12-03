'use strict';
const primitives = {View:'View',Text:'Text',Pressable:'Pressable'};
const h = (type,props,...children) => ({type,props:props||{},children:children.flat()});
function find(tree,id) {
  if (!tree || typeof tree !== 'object') return undefined;
  if (tree.props.testID === id) return tree;
  for (const child of tree.children) {const result=find(child,id);if(result)return result;}
}
module.exports={primitives,h,find};
