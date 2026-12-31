const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const nodes={filter:{value:'all'}}
const context={assert,document:{getElementById:id=>nodes[id]??={style:{},children:[]}}}
vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0]+`
assert.equal(D.rows.length,1000)
for(const r of D.rows){
 const a=explain(r[1])
 assert.ok(Math.abs(predict(r[1])-r[3])<1e-12)
 assert.ok(Math.abs(a.reduce((s,v)=>s+v,predict(D.mean))-r[3])<1e-12)
}
for(const [i,f] of ['tn','fp','fn','tp','diff','all'].entries()){
 $('filter').value=f;list()
 if(i<4)assert.equal(items.length,D.model[i])
 assert.ok(items.length>0)
 select(items.at(-1))
 const old=$('score').textContent
 $('x0').value=selected[1][0]===10?0:10;update()
 assert.notEqual($('score').textContent,old)
 $('reset').onclick();assert.equal($('score').textContent,old)
}
assert.equal(csv().split('\\n').length,1001)
`,context)
console.log('Passed 1,000 prediction and explanation checks, filter counts, input changes, reset and CSV.')
