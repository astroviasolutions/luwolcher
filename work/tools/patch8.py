import re
p='/home/user/luwolcher/work/site/assets/index-B-Eix5hJ.js'
s=open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(s.count(old),old[:100])
    s=s.replace(old,new)

# ---------- 1) texto novo (seções 4 a 9) ----------
TXT='''4. DECLARAÇÃO DE CIÊNCIA SOBRE DIAGNÓSTICO E TRATAMENTO

Declaro que recebi explicações sobre minha avaliação, diagnóstico estético, indicação do tratamento e técnica proposta, tendo conhecimento dos benefícios esperados, limitações, contraindicações, possíveis reações e riscos envolvidos. Declaro que tive oportunidade de esclarecer minhas dúvidas e que compreendi as informações fornecidas pelo profissional responsável.

5. POSSÍVEIS INTERCORRÊNCIAS E RISCOS

Estou ciente de que procedimentos estéticos podem apresentar intercorrências imediatas ou tardias, dependendo da técnica, do produto utilizado e da resposta individual do meu organismo. Entre as possíveis intercorrências, quando aplicáveis ao procedimento realizado, estão:
• Vermelhidão, inchaço, dor, sensibilidade e hematomas;
• Reações alérgicas e processos inflamatórios;
• Infecções e formação de nódulos;
• Reações inflamatórias tardias, que podem ocorrer dias, semanas ou meses após o procedimento;
• Formação de abscessos e outras complicações infecciosas;
• Assimetria, irregularidades e alterações estéticas;
• Migração do produto para áreas não desejadas, quando aplicável;
• Alterações de sensibilidade e outras reações específicas da técnica utilizada.

Estou ciente de que determinadas reações inflamatórias tardias podem exigir investigação, acompanhamento médico e tratamento prolongado, que poderá se estender por aproximadamente três meses ou mais, conforme a gravidade e a resposta individual. O tratamento poderá envolver medicamentos específicos, inclusive anti-inflamatórios e corticosteroides, quando houver indicação e prescrição médica, além de outras medidas necessárias. Compreendo que não é possível prever integralmente a resposta do organismo nem garantir a ausência de complicações.

6. SINAIS DE ALERTA E ORIENTAÇÃO PARA INTERCORRÊNCIAS

Estou ciente de que devo entrar em contato com a Dra. Luciane Wolcher diante de qualquer reação inesperada ou alteração após o procedimento, especialmente nas primeiras 24 horas. Devo procurar avaliação profissional imediatamente caso apresente:
• Dor intensa, progressiva ou fora do esperado;
• Inchaço excessivo ou que aumente rapidamente;
• Vermelhidão intensa, calor local ou secreção;
• Febre ou sinais sugestivos de infecção;
• Formação de nódulos, endurecimentos ou alterações incomuns;
• Alteração de cor da pele, palidez ou manchas arroxeadas;
• Qualquer alteração visual, dor ocular ou alteração de visão;
• Qualquer outro sintoma que cause preocupação.

Estou ciente de que alterações visuais, dor ocular, dificuldade para respirar ou engolir e outros sintomas graves exigem atendimento de emergência imediato, sem aguardar retorno da clínica.

7. RESPONSABILIDADE E CUIDADOS PÓS-PROCEDIMENTO

Comprometo-me a seguir corretamente todas as orientações fornecidas, comparecer aos retornos indicados e comunicar qualquer alteração relacionada ao procedimento. Estou ciente de que o descumprimento das recomendações poderá comprometer os resultados e aumentar os riscos de intercorrências.

8. RESULTADOS E EXPECTATIVAS

Compreendo que os resultados variam conforme as características individuais, condições de saúde, resposta biológica e cuidados realizados. Estou ciente de que não existe garantia de resultado específico, prazo exato de recuperação ou resultado definitivo.

9. AUTORIZAÇÃO E CONSENTIMENTO

Declaro que tenho pleno conhecimento do diagnóstico, tratamento proposto, produtos utilizados, possíveis reações, riscos e intercorrências explicados pelo profissional responsável. Declaro que todas as informações foram expressamente apresentadas e compreendidas por mim, inclusive quanto à possibilidade de reações inflamatórias tardias, formação de abscessos, necessidade de tratamentos prolongados e, quando aplicável, migração do produto para áreas não desejadas. Assim sendo, de forma livre, consciente e voluntária, AUTORIZO A REALIZAÇÃO DO TRATAMENTO, conforme as condições, técnicas e informações que me foram apresentadas e por mim aceitas. Declaro, ainda, que tive a oportunidade de esclarecer todas as minhas dúvidas e que recebi informações suficientes para tomar minha decisão.'''
assert '`' not in TXT and '${' not in TXT
a=s.index('xw=`'); b=s.index('`,Sw=[[',a)
s=s[:a]+'xw=`'+TXT+s[b:]

# ---------- 2) etiqueta de rastreabilidade: + validade e quantidade ----------
rep("Sw=[[`label`,`Nome ou modelo comercial`],[`lot`,`Número do lote`],[`code`,`Código do produto`],[`maker`,`Nome do fabricante`],[`anvisa`,`Número do registro ANVISA`]]",
    "Sw=[[`label`,`Nome ou modelo comercial`],[`lot`,`Número do lote`],[`code`,`Código do produto`],[`maker`,`Nome do fabricante`],[`anvisa`,`Registro na ANVISA`],[`valid`,`Validade (dd/mm/aaaa)`],[`qty`,`Quantidade utilizada`]]")

# ---------- 3) PDF novo (layout do termo geral enviado pela Lu) ----------
DW=r'''async function Dw(e,t=null){let n=new TS({unit:`mm`,format:`a4`,compress:!0}),L=15,R=195,y=16,NAVY=[27,58,102],BLUE=[47,109,181],GRAY=[68,68,68],LINE=[184,203,221],INK=[20,20,20],D=s=>s?String(s).split(`-`).reverse().join(`/`):``,F=(b,sz,c)=>{n.setFont(`helvetica`,b?`bold`:`normal`),n.setFontSize(sz),n.setTextColor(...c)},need=h=>{y+h>279&&(n.addPage(),y=16)},head=s=>{need(14),y+=3,F(1,10.5,NAVY),n.text(s,L,y),y+=5},para=(s,ind=0)=>{F(0,9.2,GRAY);for(let l of n.splitTextToSize(s,R-L-ind))need(5),n.text(l,L+ind,y),y+=4.5;y+=1.5},bullet=s=>{F(0,9.2,GRAY);let a=n.splitTextToSize(s.replace(/^•\s*/,``),R-L-6);a.forEach((l,i)=>{need(5),i===0&&n.text(`•`,L+1.5,y),n.text(l,L+6,y),y+=4.5}),y+=.6},part=(x,yy,lab,val,w)=>{F(0,8.6,GRAY),n.text(lab,x,yy+5.4);let xv=x+n.getTextWidth(lab)+1.5;if(val){let sz=8.8;for(F(0,sz,INK);n.getTextWidth(String(val))>w&&sz>6.4;)sz-=.4,F(0,sz,INK);n.text(String(val),xv,yy+5.4)}else n.setDrawColor(...LINE),n.setLineWidth(.25),n.line(xv,yy+5.9,xv+w,yy+5.9);return xv+w+5},box=rows=>{let h=8.4;need(h*rows.length+3);let top=y;n.setDrawColor(...LINE),n.setLineWidth(.25),n.rect(L,top,R-L,h*rows.length),rows.forEach((r,i)=>{let yy=top+i*h;i>0&&(n.setDrawColor(...LINE),n.line(L,yy,R,yy));let x=L+3;for(let[lab,val,w]of r)x=part(x,yy,lab,val,w)}),y=top+h*rows.length+2},tr=e.trace||{};
F(1,15,NAVY),n.text(`CLÍNICA LU WOLCHER ESTÉTICA AVANÇADA`,105,y+4,{align:`center`}),F(1,10.5,BLUE),n.text(`TERMO GERAL DE CONSENTIMENTO LIVRE E ESCLARECIDO`,105,y+11,{align:`center`}),y+=20;
head(`1. IDENTIFICAÇÃO DO(A) PACIENTE`),box([[[`Nome completo:`,e.name,128]],[[`CPF:`,e.cpf,46],[`Data de nascimento:`,e.birth,38]],[[`Telefone:`,fr(e.phone||``),120]]]);
head(`2. IDENTIFICAÇÃO DO PROCEDIMENTO`),box([[[`Procedimento realizado:`,e.procedure,112]],[[`Região tratada:`,e.areas,52],[`Data:`,D(e.date),34]],[[`Profissional responsável:`,e.pro,104]]]);
head(`3. IDENTIFICAÇÃO E RASTREABILIDADE DO PRODUTO UTILIZADO`),box([[[`Nome ou modelo comercial:`,tr.label,110]],[[`Número do lote:`,tr.lot,52],[`Código do produto:`,tr.code,40]],[[`Nome do fabricante:`,tr.maker,120]],[[`Registro na ANVISA:`,tr.anvisa,52],[`Validade:`,tr.valid,40]],[[`Quantidade utilizada:`,tr.qty,120]]]);
let buf=[],flush=()=>{buf.length&&(para(buf.join(` `)),buf=[])};for(let ln of String(e.text||xw).replace(/\r/g,``).split(`\n`)){let tl=ln.trim();tl?/^\d{1,2}\.\s+\S/.test(tl)&&tl===tl.toUpperCase()?(flush(),head(tl)):tl.startsWith(`•`)?(flush(),bullet(tl)):buf.push(tl):flush()}flush();
need(78),head(`10. ASSINATURAS`);let[o,s,c]=String(e.date||``).split(`-`),city=e.city||`Colombo`;F(0,9.2,GRAY),n.text(e.date?`${city} – PR, ${c} de ${Cw[Number(s)-1]||``} de ${o}.`:`${city} – PR, ______ de ______________________________ de __________.`,L,y+1),y+=5;
let top=y,rh=[7,8.4,16,4,7,8.4,8.4],ys=[top];rh.forEach(h=>ys.push(ys[ys.length-1]+h));n.setDrawColor(...LINE),n.setLineWidth(.25),n.rect(L,top,R-L,ys[7]-top);for(let i=1;i<7;i++)i!==4&&n.line(L,ys[i],R,ys[i]);F(0,8.8,GRAY),n.text(`PACIENTE`,L+3,ys[0]+4.8),n.text(`PROFISSIONAL RESPONSÁVEL`,L+3,ys[4]+4.8),part(L+3,ys[1],`Nome completo:`,e.name,128),part(L+3,ys[5],`Nome:`,e.pro,128);let xa=L+3+(F(0,8.6,GRAY),n.getTextWidth(`Assinatura:`))+1.5;F(0,8.6,GRAY),n.text(`Assinatura:`,L+3,ys[2]+10.4),t?(()=>{try{n.addImage(t,`PNG`,xa+2,ys[2]+1,58,14)}catch{}})():(n.setDrawColor(...LINE),n.line(xa,ys[2]+11,xa+120,ys[2]+11));let xr=part(L+3,ys[6],`Registro profissional:`,e.proReg,52);part(xr,ys[6],`Assinatura:`,``,52);y=ys[7]+7;
F(1,8,NAVY),n.text(`CLÍNICA LU WOLCHER ESTÉTICA AVANÇADA`,105,y,{align:`center`}),F(0,8,GRAY),n.text(`Rua Manoel Ribas, 1060 – Colombo/PR`,105,y+4,{align:`center`});
let d=null;if(t){let r=new Date;d=(await Ew(JSON.stringify({...e,signature:t,signedAt:r.toISOString()}))).slice(0,12).toUpperCase().match(/.{4}/g).join(`-`),n.setPage(n.getNumberOfPages()),n.setFont(`helvetica`,`normal`),n.setFontSize(7),n.setTextColor(110,110,120),n.text(`Assinado eletronicamente na tela em ${r.toLocaleString(`pt-BR`,{dateStyle:`short`,timeStyle:`short`})} · Código de verificação: ${d} · ${qr.shopName}`,105,281.5,{align:`center`})}
for(let i=1;i<=n.getNumberOfPages();i++)n.setPage(i),n.setDrawColor(...LINE),n.setLineWidth(.2),n.line(L,285,R,285),n.setFont(`helvetica`,`normal`),n.setFontSize(8),n.setTextColor(120,120,120),n.text(`Clínica Lu Wolcher Estética Avançada`,L,290),n.text(`Página ${i}`,R,290,{align:`right`});
return{blob:n.output(`blob`),code:d}}'''
a=s.index('async function Dw(e,t=null){'); b=s.index('function Ow({onChange:e}){',a)
s=s[:a]+DW+s[b:]

# ---------- 4) formulário: novos campos ----------
rep("[c,l]=(0,d.useState)({name:e.name||``,birth:or(e.birthday),cpf:``,pro:s?.name||o[0]?.name||``,areas:``,product:``,procedure:``,text:xw,city:`Colombo`,date:K(),trace:Object.fromEntries(Sw.map(([e])=>[e,``]))})",
    "[c,l]=(0,d.useState)({name:e.name||``,birth:or(e.birthday),cpf:``,phone:q(e.phone||``).startsWith(`sem`)?``:q(e.phone||``),proReg:(()=>{try{return localStorage.getItem(`lw-proreg:`+(s?.name||o[0]?.name||``))||``}catch{return``}})(),pro:s?.name||o[0]?.name||``,areas:``,procedure:``,text:xw,city:`Colombo`,date:K(),trace:Object.fromEntries(Sw.map(([e])=>[e,``]))})")
a=s.index("children:[(0,X.jsxs)(`div`,{className:`form-grid`,children:[(0,X.jsx)($,{label:`Paciente`,className:`span-2`")
b=s.index("(0,X.jsxs)(`span`,{className:`field-label mt`,children:[`Etiqueta de rastreabilidade do produto `",a)
FORM="children:[(0,X.jsxs)(`div`,{className:`form-grid`,children:[(0,X.jsx)($,{label:`Paciente`,className:`span-2`,children:(0,X.jsx)(`input`,{value:c.name,onChange:e=>_(`name`,e.target.value)})}),(0,X.jsx)($,{label:`Data de nascimento`,children:(0,X.jsx)(`input`,{value:c.birth,onChange:e=>_(`birth`,e.target.value),placeholder:`dd/mm/aaaa`})}),(0,X.jsx)($,{label:`CPF`,hint:`Só vai no PDF, não fica na ficha`,children:(0,X.jsx)(`input`,{inputMode:`numeric`,value:c.cpf,onChange:e=>_(`cpf`,e.target.value),placeholder:`000.000.000-00`})}),(0,X.jsx)($,{label:`Telefone`,children:(0,X.jsx)(`input`,{inputMode:`tel`,value:fr(c.phone),onChange:e=>_(`phone`,q(e.target.value).slice(0,11)),placeholder:`(41) 99999-9999`})}),(0,X.jsx)($,{label:`Procedimento realizado`,className:`span-2`,children:(0,X.jsx)(`input`,{value:c.procedure,onChange:e=>_(`procedure`,e.target.value),placeholder:`Ex.: preenchimento labial`})}),(0,X.jsx)($,{label:`Região tratada`,children:(0,X.jsx)(`input`,{value:c.areas,onChange:e=>_(`areas`,e.target.value),placeholder:`Ex.: lábios, nariz`})}),(0,X.jsx)($,{label:`Data`,children:(0,X.jsx)(`input`,{type:`date`,value:c.date,max:K(),onChange:e=>e.target.value&&_(`date`,e.target.value)})}),(0,X.jsx)($,{label:`Profissional responsável`,children:(0,X.jsxs)(`select`,{value:c.pro,onChange:e=>{_(`pro`,e.target.value);try{_(`proReg`,localStorage.getItem(`lw-proreg:`+e.target.value)||``)}catch{}},children:[o.map(e=>(0,X.jsx)(`option`,{value:e.name,children:e.name},e.id)),c.pro&&!o.some(e=>e.name===c.pro)&&(0,X.jsx)(`option`,{children:c.pro})]})}),(0,X.jsx)($,{label:`Registro profissional`,hint:`Fica guardado para a próxima vez`,children:(0,X.jsx)(`input`,{value:c.proReg,onChange:e=>{_(`proReg`,e.target.value);try{localStorage.setItem(`lw-proreg:`+c.pro,e.target.value)}catch{}},placeholder:`Ex.: CRBM, COREN, CRO…`})}),(0,X.jsx)($,{label:`Cidade`,children:(0,X.jsx)(`input`,{value:c.city,onChange:e=>_(`city`,e.target.value)})})]}),"
s=s[:a]+FORM+s[b:]
rep("[`Etiqueta de rastreabilidade do produto `,(0,X.jsx)(`small`,{className:`muted`,children:`(opcional: o que vem na caixa)`})]",
    "[`3. Identificação e rastreabilidade do produto `,(0,X.jsx)(`small`,{className:`muted`,children:`(opcional: o que vem na caixa)`})]")
rep("label:`Texto do termo`,hint:`Pode ajustar para cada procedimento. Linha em branco separa os parágrafos.`",
    "label:`Texto do termo (seções 4 a 9)`,hint:`Texto oficial da clínica. Só ajuste se for preciso. Linha em branco separa os parágrafos; linhas com • viram lista.`")
open(p,'w',encoding='utf-8').write(s); print('ok')
