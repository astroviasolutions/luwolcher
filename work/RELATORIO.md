# Lu Wolcher — correções (cópia de trabalho, NADA publicado, NADA alterado no banco)
Base: backup de 20/11/2026. Cópia corrigida: work/site (só index-B-Eix5hJ.js, index-9FCotthv.css e 3 imagens mudam).

1) Logo — criados com os nomes exatos que o JS pede: assets/mark-CaUFCnYV.png (azul, fundo transparente),
   mark-light-LLRPwY3v.png (branca), icon-fDp8y_3X.jpg. Base: icon-512.png do site. Sem alterar JS.
   Pendente: banner-BiWX_T0e.jpg (fundo do topo da página pública) — não existe arquivo-fonte; precisa da foto original.
2) Agendamento — modal "Novo agendamento": cliente sem WhatsApp (sem telefone e sem últimos 4 dígitos) trava o botão
   Agendar e mostra aviso fixo dentro do modal. Ao salvar o WhatsApp pela ficha ("Adicionar WhatsApp"), libera.
   Cliente nova (digitada) já exigia WhatsApp com 10+ dígitos.
3) Termo — botão agora sempre aparece clicável ("Salvar (falta assinar)" -> "Salvar termo assinado"), avisa na tela se faltar
   assinatura; quadro de assinatura se inicializa no 1º toque se nasceu com largura 0; rodapé do modal não encolhe.
   NÃO reproduzido (sem Firefox 115 aqui): é correção defensiva; testar no aparelho do vídeo.
4) Fichas — 307 com chaves antigas; 249 já têm as novas espelhadas; 54 só antigas. sql/04_fichas_formato_antigo.sql
   acrescenta só as chaves novas que faltam (backup + reversão incluídos). Não aplicado.

5) (21/11) Termo "não salva / precisa sair e entrar": logs do Supabase mostram 0 uploads recusados pelo servidor; todos os PDFs têm 3,1–3,4 MB
   (jsPDF sem compressão + assinatura PNG) e há rajadas de 401 ao voltar do 2º plano (token vencido).
   Correção: PDF comprimido (teste: 2,1 MB -> 39 KB), renovação da sessão antes do upload e até 3 tentativas em falha de rede/token.

6) (21/11) v3: botão "Salvar termo assinado" também dentro do corpo do termo, logo abaixo da assinatura (rodapé do modal ficava
   fora da tela em janelas baixas no Windows/Chrome); clique fora do modal do termo não fecha mais (perdia a assinatura).

7) (22/11) v4: causa real do termo "desenquadrado" e do clique-fora que fechava tudo: o termo abre DENTRO do modal da ficha; a animação
   "both" do modal da ficha (tema v2) mantinha transform ativo e fazia o termo posicionar-se pela caixa da ficha (e não pela tela);
   o clique "fora" caía no fundo da ficha e fechava tudo. Correção só em CSS (animation-fill-mode:backwards).
   Testado em navegador com Supabase simulado: termo cobre a tela (0,0,740x800), clique fora não fecha, salvar gera PDF de ~113 KB.

8) (25/11) v5: Caixa — desconto por item (serviço/produto), ao lado do acréscimo que já existia (botão ↗ da linha): campo "Desconto R$ ou %"
   + motivo. O preço do item passa a ser base + acréscimo − desconto, e a comissão já sai sobre esse valor (testado: 85 −20% = 68; comissão 60% = R$ 40,80).
   Aparece também no detalhe da venda. NÃO feito ainda: profissional por item no caixa (exige dividir a venda por profissional; ver proposta).

9) (02/12) v7: Prontuário — o texto só era gravado ao tocar em "Adicionar ao prontuário"; tocar no "Salvar" grande da ficha descartava o texto digitado sem aviso.
   Agora: aviso vermelho "Este texto ainda NÃO foi salvo", botão destacado e o "Salvar" grande passa a adicionar o texto (e avisa para tocar de novo no restante).
   Dados (leitura): 110 registros de prontuário desde 08/10, todos por "Gestão Lu Wolcher"; nenhuma profissional (6 contas) nem recepção gravou; servidor sem erros em 01/12 (33 POST clients = 200).

10) (02/12) v8 — blindagem da ficha (cadastro, observações, anamnese, prontuário): (a) avisos de erro ficam 12 s na tela (antes 2,8 s);
    (b) clique fora da ficha não fecha mais; sair com alterações não salvas (ou texto de prontuário não adicionado) pede confirmação;
    (c) gravação da ficha busca a versão atual no servidor e PRESERVA registros de prontuário feitos em outro aparelho (antes sobrescrevia com cópia velha);
    (d) após gravar, confere a resposta do servidor e avisa em vermelho se um registro não foi confirmado.
    Testes (Playwright + Supabase simulado): work/tools/h12.js e h14.js — falha do servidor, clique fora, sair sem salvar, mescla com outro aparelho, servidor não confirma.

11) (02/12) v9 — Termo geral de consentimento atualizado conforme PDF da cliente (termo_geral_consentimento_lu_wolcher.pdf): 10 seções (identificação, procedimento,
    rastreabilidade com validade e quantidade, ciência, riscos, sinais de alerta, cuidados, resultados, autorização, assinaturas), PDF de 2 páginas com o mesmo layout.
    Campos novos: telefone, região tratada, profissional responsável + registro profissional (guardado por profissional), validade e quantidade do produto.
    Texto editável (seções 4 a 9). Termos já assinados não mudam. Nome do arquivo segue "Termo de consentimento - Nome - data.pdf".
    Amostra: work/AMOSTRA-termo-geral-novo-dados-ficticios.pdf. Teste: work/tools/h15.js.

12) (28/12) v10 — Mensagens de WhatsApp (cuidados, confirmação, lembrete) indo para a cliente errada. Causas encontradas no código:
    (a) o telefone gravado no AGENDAMENTO tinha prioridade sobre o da FICHA (Am: u=n||t?.phone; botões Pedir confirmação/Lembrar usavam o.clientPhone);
    (b) sem número válido o link virava wa.me/?text=... (WhatsApp abre a lista de contatos, fácil escolher errado);
    (c) agendar digitando um nome com WhatsApp que já pertence a outra ficha só mostrava uma dica discreta.
    Correções: ficha primeiro; mostra "Vai para: nome · número" e alerta se nome/telefone não batem; número inválido => wa.me/0 (falha visível) e botão some;
    agendamento com WhatsApp de outra ficha pede confirmação. NÃO verificado nos dados reais (conector Supabase apontando para outro projeto em 28/12).

13) (29/12) v11 — Comissões: botões "Bônus" e "Desconto" ao lado de Pagar/Adiantamento. Bônus soma e desconto abate do "a pagar" (comissão + bônus − desconto − pago);
    ficam registrados na tabela payouts com a observação iniciada por "Bônus"/"Desconto" (SEM alterar o banco) e não contam como "pago". Pagar com bônus/desconto registra o valor líquido
    e não marca as vendas individuais como pagas. Aparece na tabela, no extrato, na mensagem "Enviar" e na tela da própria profissional.
    Teste: work/tools/h17.js (bônus 100, desconto 20: a pagar 40,80 -> 140,80 -> 120,80; Pagar 120,80 -> 0).

14) (29/12) v12 — Bônus e desconto das profissionais entram nos relatórios de lucro: Financeiro (card Comissões e Lucro líquido), Relatórios (margem da casa em tela) e PDF gerencial
    (linha "Bônus pagos"/"Descontos", "Comissões e bônus" e "Lucro estimado"). Conta: comissão + bônus − desconto, pela data do lançamento.
    Teste (bônus 100, desconto 20, comissão 40,80, receita 68): Comissões R$ 120,80 e lucro -R$ 52,80 nas três telas. Testes: work/tools/h19.js, h20.js.
