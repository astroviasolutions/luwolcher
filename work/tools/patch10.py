import re
P1='/home/user/luwolcher/work/site/assets/index-B-Eix5hJ.js'
P2='/home/user/luwolcher/work/site/assets/Comissoes-CLwZ0Y2d.js'
def apply(path,pairs):
    s=open(path,encoding='utf-8').read()
    for old,new in pairs:
        assert s.count(old)==1,(path[-24:],s.count(old),old[:110])
        s=s.replace(old,new)
    open(path,'w',encoding='utf-8').write(s)

# ---- 1) cálculo central (Ir): bônus soma e desconto abate do "a pagar"; não contam como "pago"
apply(P1,[
 (r'''!String(e.note||``).includes(`[marcadas]`)).reduce((e,t)=>e+t.amount,0));return{barber:n,count:a.length,''',
  r'''!String(e.note||``).includes(`[marcadas]`)&&!/^(Bônus|Desconto)/i.test(String(e.note||``))).reduce((e,t)=>e+t.amount,0)),bo=G(t.filter(e=>e.barberId===n.id&&e.from>=r&&e.to<=i&&/^Bônus/i.test(String(e.note||``))).reduce((e,t)=>e+Number(t.amount||0),0)),de=G(t.filter(e=>e.barberId===n.id&&e.from>=r&&e.to<=i&&/^Desconto/i.test(String(e.note||``))).reduce((e,t)=>e+Number(t.amount||0),0));return{barber:n,count:a.length,'''),
 (r'''total:m,paid:h,due:G(Math.max(0,m-h)),revenue:''',
  r'''total:m,paid:h,bonus:bo,desc:de,due:G(Math.max(0,m+bo-de-h)),revenue:'''),
])

# ---- 2) tela de comissões
apply(P2,[
 # registrar adiantamento / bônus / desconto
 (r'''F=async()=>{let e=b(N.amount);await d.upsert(`payouts`,{barberId:N.r.barber.id,from:N.date,to:N.date,amount:e,paidAt:N.date,note:`Adiantamento${N.note.trim()?` · ${N.note.trim()}`:``}`},`Adiantamento de ${E(e)} registrado`),P(null)}''',
  r'''F=async()=>{let e=b(N.amount),lab=N.kind===`bonus`?`Bônus`:N.kind===`desconto`?`Desconto`:`Adiantamento`;await d.upsert(`payouts`,{barberId:N.r.barber.id,from:N.date,to:N.date,amount:e,paidAt:N.date,note:`${lab}${N.note.trim()?` · ${N.note.trim()}`:``}`},`${lab} de ${E(e)} registrado`),P(null)}'''),
 (r'''!/^Adiantamento/.test(e.note||``)''', r'''!/^(Adiantamento|Bônus|Desconto)/.test(e.note||``)'''),
 # Pagar: com bônus/desconto não marca vendas como pagas (o valor líquido vai no lançamento)
 (r'''z=async t=>{let r=[];if(R){let n=0;''', r'''z=async t=>{let r=[];if(R&&!(t.bonus>0||t.desc>0)){let n=0;'''),
 (r'''note:`Acerto ${T.label.toLowerCase()}${r.length?` ${n}`:``}`}''',
  r'''note:`Acerto ${T.label.toLowerCase()}${r.length?` ${n}`:``}${t.bonus>0||t.desc>0?` · inclui${t.bonus>0?` bônus ${E(t.bonus)}`:``}${t.desc>0?` desconto -${E(t.desc)}`:``}`:``}`}'''),
 # mensagem "Enviar" ao profissional
 (r'''✅ Já pago: ${E(n.paid)}\n➡️ A receber: ${E(n.due)}`''',
  r'''${n.bonus>0?`🎁 Bônus: ${E(n.bonus)}\n`:``}${n.desc>0?`➖ Desconto: ${E(n.desc)}\n`:``}✅ Já pago: ${E(n.paid)}\n➡️ A receber: ${E(n.due)}`'''),
 # ajuda do KPI
 (r'''help:`Comissão − já pago. É o valor que o botão Pagar registra.`''', r'''help:`Comissão + bônus − desconto − já pago. É o valor que o botão Pagar registra.`'''),
 # tabela: mostra bônus/desconto sob a comissão
 (r'''(0,A.jsx)(`td`,{className:`r`,children:(0,A.jsx)(`b`,{children:E(e.total)})})''',
  r'''(0,A.jsxs)(`td`,{className:`r`,children:[(0,A.jsx)(`b`,{children:E(e.total)}),e.bonus>0&&(0,A.jsxs)(`small`,{children:[`+ bônus `,E(e.bonus)]}),e.desc>0&&(0,A.jsxs)(`small`,{children:[`− desconto `,E(e.desc)]})]})'''),
 # botões
 (r'''(0,A.jsx)(u,{size:`sm`,variant:`ghost`,onClick:()=>P({r:e,amount:``,date:p(),note:``}),children:`Adiantamento`})''',
  r'''(0,A.jsx)(u,{size:`sm`,variant:`ghost`,onClick:()=>P({r:e,amount:``,date:p(),note:``}),children:`Adiantamento`}),(0,A.jsx)(u,{size:`sm`,variant:`ghost`,onClick:()=>P({r:e,amount:``,date:p(),note:``,kind:`bonus`}),children:`Bônus`}),(0,A.jsx)(u,{size:`sm`,variant:`ghost`,onClick:()=>P({r:e,amount:``,date:p(),note:``,kind:`desconto`}),children:`Desconto`})'''),
 # janela de lançamento
 (r'''title:`Adiantamento · ${N.r.barber.name}`''', r'''title:`${N.kind===`bonus`?`Bônus`:N.kind===`desconto`?`Desconto`:`Adiantamento`} · ${N.r.barber.name}`'''),
 (r'''children:`Registrar adiantamento`''', r'''children:N.kind===`bonus`?`Registrar bônus`:N.kind===`desconto`?`Registrar desconto`:`Registrar adiantamento`'''),
 (r'''children:`O adiantamento (vale) é descontado do "a pagar" do período que inclui a data. No acerto da semana, o botão "Pagar" já paga só o que falta.`''',
  r'''children:N.kind===`bonus`?`O bônus é SOMADO ao "a pagar" do período que inclui a data. Serve para qualquer bonificação (meta, indicação, gorjeta, etc.). Não altera a comissão das vendas.`:N.kind===`desconto`?`O desconto é ABATIDO do "a pagar" do período que inclui a data (ex.: material, falta, compra no salão). Não altera a comissão das vendas.`:`O adiantamento (vale) é descontado do "a pagar" do período que inclui a data. No acerto da semana, o botão "Pagar" já paga só o que falta.`'''),
 (r'''placeholder:`Ex.: vale em dinheiro, Pix`''', r'''placeholder:N.kind===`bonus`?`Ex.: meta batida, indicação, gorjeta`:N.kind===`desconto`?`Ex.: material, falta, compra no salão`:`Ex.: vale em dinheiro, Pix`'''),
 (r'''(0,A.jsxs)(`p`,{className:`muted small mt-sm`,children:[`A receber neste período antes do adiantamento: `,(0,A.jsx)(`b`,{children:E(N.r.due)}),b(N.amount)>N.r.due?` · o valor é maior que a comissão do período; o excedente fica registrado como pago.`:``]})''',
  r'''(0,A.jsxs)(`p`,{className:`muted small mt-sm`,children:[N.kind===`bonus`||N.kind===`desconto`?[`A pagar neste período agora: `,(0,A.jsx)(`b`,{children:E(N.r.due)}),` → depois: `,(0,A.jsx)(`b`,{children:E(Math.max(0,N.r.due+(N.kind===`bonus`?1:-1)*(b(N.amount)||0)))})]:[`A receber neste período antes do adiantamento: `,(0,A.jsx)(`b`,{children:E(N.r.due)}),b(N.amount)>N.r.due?` · o valor é maior que a comissão do período; o excedente fica registrado como pago.`:``]]})'''),
 # extrato da profissional: bônus/desconto nos números, "pago a mais" e sinais na lista
 (r'''(0,A.jsxs)(`div`,{children:[(0,A.jsx)(`b`,{children:E(e.total)}),` comissão`]}),''',
  r'''(0,A.jsxs)(`div`,{children:[(0,A.jsx)(`b`,{children:E(e.total)}),` comissão`]}),e.bonus>0&&(0,A.jsxs)(`div`,{children:[(0,A.jsxs)(`b`,{children:[`+`,E(e.bonus)]}),` bônus`]}),e.desc>0&&(0,A.jsxs)(`div`,{children:[(0,A.jsxs)(`b`,{children:[`−`,E(e.desc)]}),` desconto`]}),'''),
 (r'''N=D(e.paid-e.total)''', r'''N=D(e.paid-(e.total+(e.bonus||0)-(e.desc||0)))'''),
 (r'''_(e.paidAt),` · `,(0,A.jsx)(`b`,{children:E(e.amount)}),` · `,''',
  r'''_(e.paidAt),` · `,(0,A.jsxs)(`b`,{children:[/^Desconto/i.test(String(e.note||``))?`−`:/^Bônus/i.test(String(e.note||``))?`+`:``,E(e.amount)]}),` · `,'''),
])
print('ok')
