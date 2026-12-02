p='/home/user/luwolcher/work/site/assets/index-B-Eix5hJ.js'
s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:100])
    s=s.replace(old,new)

# 1) avisos de erro ficam 12 s na tela (antes: 2,8 s para tudo)
rep("c({msg:e,tone:t,k:Date.now()}),setTimeout(()=>c(e=>e&&Date.now()-e.k>2500?null:e),2800)},[])",
    "c({msg:e,tone:t,k:Date.now()});let L=t===`bad`?12e3:2800;setTimeout(()=>c(e=>e&&Date.now()-e.k>L-300?null:e),L)},[])")

# 2) busca da versão mais recente da ficha no servidor (só leitura)
rep("async upsert(e,t){if(e===`clients`&&s===`barber`){",
    "async clientFresh(e){if(s===`barber`)return null;let t=await n.from(`clients`).select(`anamnese,notes`).eq(`id`,e).maybeSingle();return t.error?null:t.data},async upsert(e,t){if(e===`clients`&&s===`barber`){")

# 3) gravação segura da ficha: preserva registros de prontuário feitos em outro aparelho e CONFERE a resposta do servidor
rep("function Gw({c:e,onClose:t,restricted:n=!1,initialTab:r=`cadastro`}){",
    "async function Zs(a,pay,msg,o={}){let fr=await su.clientFresh?.(pay.id).catch(()=>null),local=pay.anamnese?.prontuario||[],known=pay.__known||new Set,extra=(fr?.anamnese?.prontuario||[]).filter(e=>e&&e.id&&!known.has(e.id)&&!local.some(x=>x.id===e.id)),merged=extra.length?[...local,...extra]:local,body={...pay,anamnese:{...o.onlyPront&&fr?.anamnese?fr.anamnese:pay.anamnese,prontuario:merged}};delete body.__known;let rr=await a.upsert(`clients`,body,null),back=rr?.anamnese?.prontuario;if(Array.isArray(back)&&merged.some(x=>!back.some(y=>y.id===x.id)))throw a.notify(`ATENÇÃO: o servidor não confirmou todos os registros do prontuário. Não saia desta tela e toque em Salvar de novo.`,`bad`),Error(`prontuario nao confirmado`);return msg&&a.notify(`${msg} ✓`),{row:rr,prontuario:merged}}function Gw({c:e,onClose:t,restricted:n=!1,initialTab:r=`cadastro`}){")

# 4) Salvar grande da ficha usa a gravação segura
rep("if(await a.upsert(`clients`,{...Kw(s),...n?{}:{name:l,phone:d},notes:c,anamnese:{...u,prontuario:(u.prontuario||[]).map(({_new:e,...t})=>t)},birthday:g||s.birthday||``,credit:r},`Cliente atualizado`),!n&&(",
    "if(await Zs(a,{...Kw(s),...n?{}:{name:l,phone:d},notes:c,anamnese:{...u,prontuario:(u.prontuario||[]).map(({_new:e,...t})=>t)},birthday:g||s.birthday||``,credit:r,__known:new Set((u.prontuario||[]).map(e=>e.id))},`Cliente atualizado`),!n&&(")

# 5) prontuário usa a gravação segura (mescla com o servidor e confere)
rep("I=async e=>{let t=e.map(({_new:e,...t})=>t),n=i.clients.find(e=>e.id===s.id)||s;await a.upsert(`clients`,{...Kw(n),anamnese:{...n.anamnese||{},...u,prontuario:t}},`Prontuário salvo`),p(`prontuario`,t)},",
    "I=async e=>{let t=e.map(({_new:e,...t})=>t),n=i.clients.find(e=>e.id===s.id)||s,rz=await Zs(a,{...Kw(n),anamnese:{...n.anamnese||{},...u,prontuario:t},__known:new Set((u.prontuario||[]).map(e=>e.id))},`Prontuário salvo`,{onlyPront:!0});p(`prontuario`,rz.prontuario)},")

# 6) ficha: clique fora não fecha; sair com alterações não salvas pede confirmação
rep("ee=async()=>{if(window.__pront?.has()){",
    "__sn=JSON.stringify([w,E,c,m,{...u,prontuario:0}]),__zr=(0,d.useRef)(__sn),__close=async()=>{(__zr.current!==JSON.stringify([w,E,c,m,{...u,prontuario:0}])||window.__pront?.has?.())&&!await a.confirm(`Há alterações NÃO salvas nesta ficha (ou um texto de prontuário ainda não adicionado). Se sair agora, elas serão perdidas.`,`Sair sem salvar`)||t()},ee=async()=>{if(window.__pront?.has()){")
rep("(0,X.jsxs)(ip,{open:!0,onClose:t,title:s.name,footer:(0,X.jsx)(Q,{block:!0,onClick:ee,children:`Salvar`})",
    "(0,X.jsxs)(ip,{open:!0,lock:!0,onClose:__close,title:s.name,footer:(0,X.jsx)(Q,{block:!0,onClick:ee,children:`Salvar`})")
open(p,'w',encoding='utf-8').write(s); print('ok')
