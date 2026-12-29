D='/home/user/luwolcher/work/site/assets/'
def apply(f,pairs):
    s=open(D+f,encoding='utf-8').read()
    for old,new in pairs:
        assert s.count(old)==1,(f,s.count(old),old[:100])
        s=s.replace(old,new)
    open(D+f,'w',encoding='utf-8').write(s)

# ---- Financeiro (Lucro líquido): bônus entra como despesa; desconto abate
apply('Financeiro-Q2ccVIrP.js',[
 (r'''w=T(m-h-S-C-b);return{m:o,services:c,products:l,discounts:u,salesTotal:f,club:p,revenue:m,commissions:h,commissionsAvec:g,''',
  r'''bo=T(d((e.payouts||[]).filter(x=>x.paidAt>=n&&x.paidAt<=r&&/^Bônus/i.test(String(x.note||``))),x=>Number(x.amount||0))),de=T(d((e.payouts||[]).filter(x=>x.paidAt>=n&&x.paidAt<=r&&/^Desconto/i.test(String(x.note||``))),x=>Number(x.amount||0))),w=T(m-h-S-C-b-bo+de);return{m:o,services:c,products:l,discounts:u,salesTotal:f,club:p,revenue:m,commissions:h,bonus:bo,discountPay:de,commissionsAvec:g,'''),
 (r'''help:`Quanto das vendas do período é das profissionais. Comissões já quitadas na Avec não entram aqui, porque já estão nas despesas.`,value:w(V.commissions),sub:V.commissionsAvec?`+ ${w(V.commissionsAvec)} pagas na Avec (já nas despesas)`:`${(e=>V.revenue?`${Math.round(e/V.revenue*100)}%`:`—`)(V.commissions)} da receita`}''',
  r'''help:`Quanto das vendas do período é das profissionais, mais os bônus pagos e menos os descontos lançados na tela de Comissões. Comissões já quitadas na Avec não entram aqui, porque já estão nas despesas.`,value:w(V.commissions+V.bonus-V.discountPay),sub:[V.commissionsAvec?`+ ${w(V.commissionsAvec)} pagas na Avec (já nas despesas)`:`${(e=>V.revenue?`${Math.round(e/V.revenue*100)}%`:`—`)(V.commissions)} da receita`,V.bonus>0&&`inclui bônus ${w(V.bonus)}`,V.discountPay>0&&`− desconto ${w(V.discountPay)}`].filter(Boolean).join(` · `)}'''),
])

# ---- Relatórios (tela): margem da casa considera bônus/desconto das profissionais filtradas
apply('Relatorios-B-RrQ0M5.js',[
 (r''',V=v(L,e=>e.commissionTotal),H=v(L,e=>e.cardFee),''',
  r''',V=v(L,e=>e.commissionTotal),BX=v(e.payouts.filter(p=>be(p.barberId)&&p.paidAt>=F.from&&p.paidAt<=F.to&&/^Bônus/i.test(String(p.note||``))),p=>Number(p.amount||0))-v(e.payouts.filter(p=>be(p.barberId)&&p.paidAt>=F.from&&p.paidAt<=F.to&&/^Desconto/i.test(String(p.note||``))),p=>Number(p.amount||0)),H=v(L,e=>e.cardFee),'''),
 (r'''Margem da casa = faturamento − comissões − taxas do cartão (ainda sem as contas; o lucro final está em Lucro real).`,value:D(V),sub:`Margem da casa: ${D(z-V-H)}${H>0?` · taxas cartão ${D(H)}`:``}`''',
  r'''Margem da casa = faturamento − comissões − bônus + descontos das profissionais − taxas do cartão (ainda sem as contas; o lucro final está em Lucro real).`,value:D(V),sub:`Margem da casa: ${D(z-V-H-BX)}${BX!==0?` · ${BX>0?`bônus`:`descontos`} ${D(Math.abs(BX))}`:``}${H>0?` · taxas cartão ${D(H)}`:``}`'''),
 # PDF gerencial
 (r'''g=v(s,e=>e.commissionTotal),_=v(s,e=>e.discount),''',
  r'''g=v(s,e=>e.commissionTotal),bx=v(e.payouts.filter(p=>o.has(p.barberId)&&p.paidAt>=t&&p.paidAt<=n&&/^Bônus/i.test(String(p.note||``))),p=>Number(p.amount||0))-v(e.payouts.filter(p=>o.has(p.barberId)&&p.paidAt>=t&&p.paidAt<=n&&/^Desconto/i.test(String(p.note||``))),p=>Number(p.amount||0)),_=v(s,e=>e.discount),'''),
 (r'''[`Comissões`,D(g),X(g,f)],[`Margem da casa`,D(f-g)],''',
  r'''[`Comissões`,D(g),X(g,f)],...bx!==0?[[bx>0?`Bônus pagos`:`Descontos nas profissionais`,D(Math.abs(bx))]]:[],[`Margem da casa`,D(f-g-bx)],'''),
])
print('ok')
