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
  if(u.includes('/rest/v1/barbers')) return r.fulfill({status:200,headers:h,body:JSON.stringify([{id:'b1',name:'Luciane Wolcher',active:true,sort:1}])});
  if(u.includes('/rest/v1/clients')&&m==='GET'&&u.includes('select=anamnese')){const fr={anamnese:{prontuario:global.mode==='merge'?[{id:'srv1',date:'2026-11-30',text:'registro feito em outro aparelho',author:'Gestão'}]:[]},notes:''}; return r.fulfill({status:200,headers:h,body:JSON.stringify(single?fr:[fr])});}
  if(u.includes('/rest/v1/clients')&&m==='POST'&&global.mode==='fail') return r.fulfill({status:500,headers:h,body:JSON.stringify({message:'erro de teste do servidor'})});
  if(u.includes('/rest/v1/clients')&&m==='POST'&&global.mode==='mismatch'){const body=JSON.parse(r.request().postData()||'{}'); const row=Array.isArray(body)?body[0]:body; row.anamnese={...row.anamnese,prontuario:[]}; return r.fulfill({status:200,headers:h,body:JSON.stringify(single?row:[row])});}
  if(u.includes('/rest/v1/clients')&&m==='POST'){const body=JSON.parse(r.request().postData()||'{}'); (global.posts=global.posts||[]).push(body); const row=Array.isArray(body)?body[0]:body; return r.fulfill({status:200,headers:h,body:JSON.stringify(single?row:[row])});}
  if(u.includes('/rest/v1/clients')) return r.fulfill({status:200,headers:h,body:JSON.stringify([client])});
  if(u.includes('/rest/v1/rpc/server_now')) return r.fulfill({status:200,headers:h,body:JSON.stringify(new Date().toISOString())});
  if(u.includes('/rest/v1/')) return r.fulfill({status:200,headers:h,body:single?'null':'[]'});
  return r.fulfill({status:200,headers:h,body:'{}'});
 });
 await p.goto('http://localhost:8766/#/painel',{waitUntil:'networkidle'}); await p.waitForTimeout(2500);

 const T=async()=>(await p.innerText('body')).replace(/\n+/g,' | ').slice(0,350);



 const abre=async()=>{ await p.goto('about:blank'); await p.goto('http://localhost:8766/#/painel/clientes'); await p.waitForTimeout(2200); await p.getByText('Mariana Teste').first().click(); await p.waitForTimeout(700); await p.getByText(/^Prontuário/).first().click(); await p.waitForTimeout(300); };
 const add=async(t)=>{ await p.locator('.pront-add textarea').fill(t); await p.getByRole('button',{name:'Adicionar ao prontuário'}).click(); };
 const posts=()=>(global.posts||[]);
 global.mode='ok'; await abre();
 await p.getByText(/^Cadastro/).first().click(); await p.waitForTimeout(200);
 await p.locator('textarea').first().fill('observação nova não salva'); await p.waitForTimeout(200);
 const fechaFicha=()=>p.locator('.modal-head .icon-btn').first().click();
 await fechaFicha(); await p.waitForTimeout(500);
 console.log('S3 aviso aberto; modais =', await p.locator('.modal-bg').count());
 await p.getByRole('button',{name:'Voltar'}).click(); await p.waitForTimeout(500);
 console.log('S3 após "Voltar": modais =', await p.locator('.modal-bg').count(), '| texto preservado:', await p.locator('textarea').first().inputValue().catch(()=>'(sem textarea)'));
 await fechaFicha(); await p.waitForTimeout(400);
 await p.getByRole('button',{name:'Sair sem salvar'}).click(); await p.waitForTimeout(700);
 console.log('S3 após "Sair sem salvar": modais =', await p.locator('.modal-bg').count());
 // sem alterações: X fecha direto
 await p.getByText('Mariana Teste').first().click(); await p.waitForTimeout(600); await fechaFicha(); await p.waitForTimeout(500);
 console.log('S3b sem alterações, X fecha direto: modais =', await p.locator('.modal-bg').count());
 await b.close();})();
