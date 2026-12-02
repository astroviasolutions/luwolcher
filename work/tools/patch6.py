p='/home/user/luwolcher/work/site/assets/index-B-Eix5hJ.js'
s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:90])
    s=s.replace(old,new)
# 1) Jw: expõe "tem texto pendente" e "adicionar agora"; avisa na tela e destaca o botão
rep("_=[...e].sort((e,t)=>(t.date||``).localeCompare(e.date||``));return(0,X.jsxs)(`div`,{className:`pront`,children:[(0,X.jsxs)(`div`,{className:`pront-add`,children:[(0,X.jsx)(`input`,{type:`date`,value:o,onChange:e=>s(e.target.value)}),(0,X.jsx)(`textarea`,{rows:3,value:i,onChange:e=>a(e.target.value),placeholder:`Procedimento, produto, lote/validade, parâmetros, reações, orientações…`}),(0,X.jsx)(Q,{size:`sm`,variant:`ghost`,icon:_f,disabled:u||!i.trim(),onClick:m,children:u?`Salvando…`:`Adicionar ao prontuário`})]})",
    "_=[...e].sort((e,t)=>(t.date||``).localeCompare(e.date||``));return(0,d.useEffect)(()=>(window.__pront={has:()=>!!i.trim(),flush:m},()=>{window.__pront=void 0}),[i,o,e,t]),(0,X.jsxs)(`div`,{className:`pront`,children:[(0,X.jsxs)(`div`,{className:`pront-add`,children:[(0,X.jsx)(`input`,{type:`date`,value:o,onChange:e=>s(e.target.value)}),(0,X.jsx)(`textarea`,{rows:3,value:i,onChange:e=>a(e.target.value),placeholder:`Procedimento, produto, lote/validade, parâmetros, reações, orientações…`}),i.trim()&&(0,X.jsx)(`small`,{className:`form-err`,role:`alert`,children:`Este texto ainda NÃO foi salvo. Toque em \"Adicionar ao prontuário\".`}),(0,X.jsx)(Q,{size:`sm`,variant:i.trim()?void 0:`ghost`,icon:_f,disabled:u||!i.trim(),onClick:m,children:u?`Salvando…`:`Adicionar ao prontuário`})]})")
# 2) Salvar principal: se há texto de prontuário digitado e não adicionado, adiciona ele em vez de descartar
rep("ee=async()=>{let e=i.clients.find(e=>e.id===s.id)||s,r=await tm(",
    "ee=async()=>{if(window.__pront?.has()){try{await window.__pront.flush(),a.notify(`Registro adicionado ao prontuário. Toque em Salvar de novo para gravar o restante da ficha.`)}catch(e){a.notify(e.message||`Não foi possível salvar o prontuário`,`bad`)}return}let e=i.clients.find(e=>e.id===s.id)||s,r=await tm(")
open(p,'w',encoding='utf-8').write(s); print('ok')
