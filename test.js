let fs=require('fs'),vm=require('vm'),assert=require('assert')
for(let name of ['Sales']){
 let dom={},document={getElementById:id=>dom[id]??={selectedIndex:0}};
 let code=fs.readFileSync(name+'.html','utf8').split('<script>')[1].split('</script>')[0]
 vm.runInNewContext(code+`
 for(let i=0;i<d.metrics.length;i++){
 el('f3').selectedIndex=i
 for(let j=0;j<3;j++){
 for(let v of unique(d.rows,j)){
 Object.assign(el('f'+j),{selectedIndex:1,value:v});draw()
 assert(!/NaN|undefined|Infinity/.test(el('cards').innerHTML+el('trend').innerHTML+el('groups').innerHTML))
 assert(el('trend').innerHTML.includes('class=row'))
 }
 el('f'+j).selectedIndex=0
 }}
 resetAll()`,{document,assert})
 console.log(name,dom.cards.innerHTML.replace(/<[^>]+>/g,' '))
}
