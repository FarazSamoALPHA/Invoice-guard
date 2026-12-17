
let rows=[];
const cols=['invoice_id','po_number','vendor','quantity','unit_price','amount','issues','unusual_amount'];
function show(d){
  rows=d.flagged;$('ai').textContent='';
  stats([['Invoices',d.total],['Review ke liye',rows.length],['Flagged amount',rows.reduce((s,r)=>s+(r.amount||0),0).toLocaleString()]]);
  const v={};rows.forEach(r=>v[r.vendor]=(v[r.vendor]||0)+1);bars('chart',Object.entries(v));
  table('results',rows,cols);
}
async function load(){show(await call('/demo'));}
async function upload(){
  const f=new FormData();
  for(const n of ['orders','invoices']){if(!$(n).files[0]){$('msg').textContent='Dono CSV chunein';return;}f.append(n,$(n).files[0]);}
  show(await call('/check',{method:'POST',body:f}));
}
function download(){
  const q=v=>'"'+String(v??'').replace(/^[=+@-]/,"'$&").replace(/"/g,'""')+'"';
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([[cols,...rows.map(r=>cols.map(c=>r[c]))].map(l=>l.map(q).join(',')).join('\n')]));
  a.download='flagged.csv';a.click();
}
async function explain(){$('ai').textContent=(await post('/explain',rows)).text;}
load();
