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
 // S1: falha do servidor -> aviso de erro fica na tela por vários segundos
 global.mode='fail'; await abre(); await add('texto S1'); await p.waitForTimeout(5000);
 console.log('S1 aviso de erro ainda visível após 5 s:', (await p.innerText('body')).includes('erro de teste do servidor'));
 // S2: clique fora não fecha a ficha
 global.mode='ok'; await abre(); await p.mouse.click(4,4); await p.waitForTimeout(500);
 console.log('S2 ficha segue aberta após clicar fora:', await p.locator('.modal-bg').count()===1);
 // S3: alteração não salva + X pede confirmação
 await p.getByText(/^Cadastro/).first().click(); await p.waitForTimeout(200);
 await p.locator('textarea').first().fill('observação nova não salva'); await p.waitForTimeout(200);
 await p.locator('.modal-head .icon-btn').last().click(); await p.waitForTimeout(500);
 const txt=await p.innerText('body'); console.log('S3 pergunta ao sair com alteração:', txt.includes('NÃO salvas'));
 await p.getByRole('button',{name:/Cancelar|Continuar|Voltar/}).first().click().catch(()=>{}); await p.waitForTimeout(400);
 console.log('S3 ficha continua aberta após cancelar:', await p.locator('.modal-bg').count()>=1 && (await p.innerText('body')).includes('observação nova'));
 // S4: registro de outro aparelho é preservado
 global.mode='merge'; global.posts=[]; await abre(); await add('texto S4 novo'); await p.waitForTimeout(1200);
 const last=posts()[posts().length-1]; const ids=((last&&last.anamnese&&last.anamnese.prontuario)||[]).map(e=>e.text);
 console.log('S4 gravou:', JSON.stringify(ids)); console.log('S4 lista na tela:', (await p.locator('.pront').innerText()).includes('outro aparelho'));
 // S5: servidor não confirma -> erro
 global.mode='mismatch'; await abre(); await add('texto S5'); await p.waitForTimeout(1500);
 console.log('S5 avisa que servidor não confirmou:', (await p.innerText('body')).includes('não confirmou'));
 await b.close();})();
