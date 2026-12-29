const {chromium}=require('playwright');
const b64=o=>Buffer.from(JSON.stringify(o)).toString('base64url');
const uid='11111111-1111-1111-1111-111111111111';
const jwt=b64({alg:'HS256',typ:'JWT'})+'.'+b64({sub:uid,role:'authenticated',aud:'authenticated',exp:Math.floor(Date.now()/1000)+36000,email:'t@t.com'})+'.sig';
const sess={access_token:jwt,refresh_token:'r',expires_in:36000,expires_at:Math.floor(Date.now()/1000)+36000,token_type:'bearer',user:{id:uid,aud:'authenticated',role:'authenticated',email:'t@t.com',app_metadata:{},user_metadata:{}}};
const client={id:'c1',name:'Mariana Teste',phone:'41999990000',birthday:null,anamnese:{},created_at:new Date().toISOString(),updated_at:new Date().toISOString()};
(async()=>{
 const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:740,height:800}}); const p=await ctx.newPage();
 const errs=[]; p.on('pageerror',e=>errs.push(e.message)); p.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text().slice(0,150))});
 await ctx.addInitScript(([k,v])=>localStorage.setItem(k,v),['sb-xdvnoxliymhtayvsljlj-auth-token',JSON.stringify(sess)]);
 await p.route(/supabase\.co/,async r=>{
  const u=r.request().url(), m=r.request().method(), h={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*','content-type':'application/json'};
  if(m==='OPTIONS') return r.fulfill({status:200,headers:h,body:''});
  const single=/vnd.pgrst.object/.test(r.request().headers()['accept']||'');
  if(u.includes('/auth/v1/user')) return r.fulfill({status:200,headers:h,body:JSON.stringify(sess.user)});
  if(u.includes('/rest/v1/staff')){const row={id:'s1',user_id:uid,role:'admin',name:'Teste',barber_id:null,email:'t@t.com'};return r.fulfill({status:200,headers:h,body:JSON.stringify(single?row:[row])});}
  if(u.includes('/rest/v1/settings')) return r.fulfill({status:200,headers:h,body:JSON.stringify(single?{}:[{}])});
  if(u.includes('/rest/v1/services')) return r.fulfill({status:200,headers:h,body:JSON.stringify([{id:'sv1',name:'Escova cabelo longo',price:85,commission:60,duration:60,active:true,online:true,order:1,category:'Cabelo'},{id:'sv2',name:'Pedicure',price:47,commission:80,duration:45,active:true,online:true,order:2,category:'Unhas'}])});
  if(u.includes('/rest/v1/payouts')){ global.payouts=global.payouts||[]; global.calls=global.calls||[];
    if(m==='POST'){const body=JSON.parse(r.request().postData()||'{}'); const row=Array.isArray(body)?body[0]:body; row.id='p'+(global.payouts.length+1); global.payouts.push(row); global.calls.push('POST payouts '+JSON.stringify({amount:row.amount,note:row.note})); return r.fulfill({status:201,headers:h,body:JSON.stringify(single?row:[row])});}
    return r.fulfill({status:200,headers:h,body:JSON.stringify(single?(global.payouts[0]||null):global.payouts)}); }
  if(u.includes('settle')||(m==='PATCH'&&u.includes('/rest/v1/sales'))){ (global.calls=global.calls||[]).push('SETTLE '+m+' '+u.split('/').pop().slice(0,40)); return r.fulfill({status:200,headers:h,body:single?'null':'[]'}); }
  if(u.includes('/rest/v1/sales')) return r.fulfill({status:200,headers:h,body:JSON.stringify([{id:'sa1',date:new Date().toISOString().slice(0,10),commission_settled:null,commission_paid_at:null,time:'13:32:00',barber_id:'b1',client_id:null,client_name:'asheley barbosa',items:[{qty:1,name:'escova cabelo longo',type:'service',price:85,refId:'sv1',commission:40.8,commissionBase:85,commissionRate:60}],subtotal:85,discount:17,total:68,payment:'pix',commission_total:40.8,created_at:new Date().toISOString()}])});
  if(u.includes('/rest/v1/barbers')) return r.fulfill({status:200,headers:h,body:JSON.stringify([{id:'b1',name:'Monique',active:true,sort:1,service_rate:null,product_rate:null}])});
  if(u.includes('/rest/v1/clients')) return r.fulfill({status:200,headers:h,body:JSON.stringify([client])});
  if(u.includes('/rest/v1/rpc/server_now')) return r.fulfill({status:200,headers:h,body:JSON.stringify(new Date().toISOString())});
  if(u.includes('/rest/v1/')) return r.fulfill({status:200,headers:h,body:single?'null':'[]'});
  return r.fulfill({status:200,headers:h,body:'{}'});
 });
 await p.goto('http://localhost:8766/#/painel',{waitUntil:'networkidle'}); await p.waitForTimeout(2500);

 const T=async()=>(await p.innerText('body')).replace(/\n+/g,' | ').slice(0,350);


 const T2=async()=>(await p.innerText('body')).replace(/\n+/g,' | ');
 await p.goto('http://localhost:8766/#/painel/comissoes'); await p.waitForTimeout(2800);
 const linha=async(t)=>{const b=await T2(); const k=b.indexOf('PROFISSIONAL'); console.log(t,'->',b.slice(k,k+260));};
 await linha('0) inicial');
 console.log('botões:', JSON.stringify(await p.locator('.comm-acts').first().getByRole('button').allInnerTexts()), '+ links:', await p.locator('.comm-acts a').count());
 // bônus
 await p.getByRole('button',{name:'Bônus'}).first().click(); await p.waitForTimeout(500);
 console.log('modal:', (await p.locator('.modal').last().innerText()).replace(/\n+/g,' | ').slice(0,330));
 await p.locator('.modal').last().locator('input').nth(0).fill('100'); await p.locator('.modal').last().locator('input').nth(2).fill('meta batida');
 await p.getByRole('button',{name:'Registrar bônus'}).click(); await p.waitForTimeout(1500);
 await linha('1) após bônus 100');
 // desconto
 await p.getByRole('button',{name:'Desconto'}).first().click(); await p.waitForTimeout(500);
 await p.locator('.modal').last().locator('input').nth(0).fill('20'); await p.locator('.modal').last().locator('input').nth(2).fill('material');
 await p.getByRole('button',{name:'Registrar desconto'}).click(); await p.waitForTimeout(1500);
 await linha('2) após desconto 20');
 // pagar
 await p.getByRole('button',{name:'Pagar',exact:true}).first().click(); await p.waitForTimeout(1200);
 const dlg=await p.locator('.modal').count(); if(dlg){ const btn=p.locator('.modal').last().getByRole('button'); const n=await btn.count(); for(let k=0;k<n;k++){const t=await btn.nth(k).innerText(); if(/Registrar mesmo assim|Confirmar|Pagar/i.test(t)){await btn.nth(k).click();break;}} await p.waitForTimeout(1200);}
 await linha('3) após Pagar');
 console.log('chamadas ao servidor:', JSON.stringify(global.calls));
 await p.screenshot({path:process.env.S+'/h17.png',fullPage:true});
 await b.close();})();
