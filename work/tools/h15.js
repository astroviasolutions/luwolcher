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
 await ctx.addInitScript(()=>{for(const k of ['keys','values','entries','assign','fromEntries','getOwnPropertyNames']){const o=Object[k];Object[k]=function(a,...r){if(a==null){console.log('NULLARG '+k+' '+new Error().stack.split('\n').slice(1,5).join(' <- '))}return o.call(Object,a,...r)}}});
 p.on('console',m=>{if(m.text().startsWith('NULLARG'))console.log(m.text().slice(0,700))});
 await p.route(/supabase\.co/,async r=>{
  const u=r.request().url(), m=r.request().method(), h={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*','content-type':'application/json'};
  if(m==='OPTIONS') return r.fulfill({status:200,headers:h,body:''});
  const single=/vnd.pgrst.object/.test(r.request().headers()['accept']||'');
  if(u.includes('/auth/v1/user')) return r.fulfill({status:200,headers:h,body:JSON.stringify(sess.user)});
  if(u.includes('/rest/v1/staff')){const row={id:'s1',user_id:uid,role:'admin',name:'Teste',barber_id:null,email:'t@t.com'};return r.fulfill({status:200,headers:h,body:JSON.stringify(single?row:[row])});}
  if(u.includes('/rest/v1/settings')) return r.fulfill({status:200,headers:h,body:JSON.stringify(single?{}:[{}])});
  if(u.includes('/rest/v1/services')) return r.fulfill({status:200,headers:h,body:JSON.stringify([{id:'sv1',name:'Escova cabelo longo',price:85,commission:60,duration:60,active:true,online:true,order:1,category:'Cabelo'},{id:'sv2',name:'Pedicure',price:47,commission:80,duration:45,active:true,online:true,order:2,category:'Unhas'}])});
  if(u.includes('/rest/v1/barbers')) return r.fulfill({status:200,headers:h,body:JSON.stringify([{id:'b1',name:'Luciane Wolcher',active:true,sort:1}])});
  if(u.includes('/storage/v1/object/anexos')&&m==='POST'){const buf=(r.request().postDataBuffer()||Buffer.alloc(0)); global.pdfBuf=buf; return r.fulfill({status:200,headers:h,body:JSON.stringify({Key:'anexos/x'})});}
  if(u.includes('/rest/v1/client_files')&&m==='POST') return r.fulfill({status:201,headers:h,body:JSON.stringify({id:'f1',client_id:'c1',name:'Termo.pdf',path:'c1/x',mime:'application/pdf',size:1,created_by:'T',created_at:new Date().toISOString()})});
  if(u.includes('/rest/v1/clients')&&m==='POST'){const body=JSON.parse(r.request().postData()||'{}'); (global.posts=global.posts||[]).push(body); const row=Array.isArray(body)?body[0]:body; return r.fulfill({status:200,headers:h,body:JSON.stringify(single?row:[row])});}
  if(u.includes('/rest/v1/clients')) return r.fulfill({status:200,headers:h,body:JSON.stringify([client])});
  if(u.includes('/rest/v1/rpc/server_now')) return r.fulfill({status:200,headers:h,body:JSON.stringify(new Date().toISOString())});
  if(u.includes('/rest/v1/')) return r.fulfill({status:200,headers:h,body:single?'null':'[]'});
  return r.fulfill({status:200,headers:h,body:'{}'});
 });
 await p.goto('http://localhost:8766/#/painel',{waitUntil:'networkidle'}); await p.waitForTimeout(2500);

 const T=async()=>(await p.innerText('body')).replace(/\n+/g,' | ').slice(0,350);



 await p.goto('http://localhost:8766/#/painel/clientes'); await p.waitForTimeout(3000);
 await p.getByText('Mariana Teste').first().click(); await p.waitForTimeout(800);
 await p.getByText('Termos',{exact:true}).first().click(); await p.waitForTimeout(500);
 await p.getByText(/Novo termo/).first().click(); await p.waitForTimeout(900);
 const f=(l,v)=>p.getByLabel(l).first().fill(v);
 await p.locator('.modal').last().locator('input').nth(0).fill('Paciente Exemplo');
 await p.getByPlaceholder('000.000.000-00').fill('000.000.000-00');
 await p.getByPlaceholder('Ex.: preenchimento labial').fill('Exemplo de procedimento');
 await p.getByPlaceholder('Ex.: lábios, nariz').fill('Lábios');
 await p.getByPlaceholder(/CRBM/).fill('CRBM 12345');
 const tr=p.locator('.modal').last().locator('.form-grid').nth(1).locator('input');
 const vals=['Produto Exemplo','LOTE-0000','COD-0000','Fabricante Exemplo','0000000000','15/08/2028','1 seringa (1 ml)'];
 for(let k=0;k<vals.length;k++) await tr.nth(k).fill(vals[k]);
 const cv=p.locator('canvas').first(); await cv.scrollIntoViewIfNeeded(); const cb=await cv.boundingBox();
 await p.mouse.move(cb.x+40,cb.y+60); await p.mouse.down(); await p.mouse.move(cb.x+120,cb.y+100,{steps:8}); await p.mouse.move(cb.x+200,cb.y+50,{steps:8}); await p.mouse.move(cb.x+260,cb.y+90,{steps:8}); await p.mouse.up(); await p.waitForTimeout(300);
 await p.getByRole('button',{name:'Salvar termo assinado'}).first().click(); await p.waitForTimeout(5000);
 const body=(await p.innerText('body')); const idx=body.search(/Não foi possível|Error|erro|undefined|is not/i); console.log('MSG:', idx>=0?body.slice(Math.max(0,idx-100),idx+200).replace(/\n+/g,' | '):'(nenhuma mensagem de erro visível)'); console.log('toast:', await p.locator('.toast').allInnerTexts());
 const buf=global.pdfBuf; if(buf){ const a=buf.indexOf('%PDF'); const z=buf.lastIndexOf('%%EOF'); require('fs').writeFileSync(process.env.S+'/termo_novo.pdf', buf.subarray(a,z+5)); console.log('PDF salvo, KB:',Math.round((z+5-a)/1024)); } else console.log('sem PDF capturado');
 console.log('resultado:', (await p.locator('.modal').last().innerText()).replace(/\n+/g,' | ').slice(0,200)); console.log('erros:',errs.slice(0,4));
 await b.close();})();
