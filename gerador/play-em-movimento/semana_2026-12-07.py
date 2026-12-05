#!/usr/bin/env python3
"""Semana 7 a 13/12/2026 nos modelos Play em Movimento.
Uso: python3 semana_2026-12-07.py  -> grava carrosseis/<pasta>/slides.html; depois render_post.js."""
import os, sys, glob
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, AQUI)
antes = set(glob.glob(os.path.join(AQUI, "modelo-*.html")))
import gerar as g   # os imports rodam os exemplos; os HTML gerados são apagados abaixo
import gerar2 as g2
from gerar import sym, bar, logo, manchete_chrome, claquete
from gerar2 import P, G, F, O, A, L, B, C, RX, lista, cantos
for f in set(glob.glob(os.path.join(AQUI, "modelo-*.html"))) - antes:
    os.remove(f)

def cta(palavra, tema="preto", topo="", top=210, rodape=""):
    h = g2.cta(palavra, tema, topo, top)
    if rodape:
        sub = "#3a3531" if tema in ("off",) else ("#050505" if tema == "laranja" else "#cfc8bf")
        h = h[:h.rfind("</div></div>")] + f'<div class="lab" style="margin-top:40px;color:{sub}">{rodape}</div></div></div>'
    return h

def salvar(pasta, slides):
    d = os.path.join(REPO, "carrosseis", pasta)
    os.makedirs(d, exist_ok=True)
    html = f'<!doctype html><meta charset="utf-8"><style>{g.CSS}</style>' + "".join(slides)
    open(os.path.join(d, "slides.html"), "w").write(html)

import gerar3 as g3
for f_ in set(glob.glob(os.path.join(AQUI, "modelo-*.html"))) - antes:
    os.remove(f_)
from gerar3 import foto, credito, BARRAS, topo

# ───────── TER 1/12 · carrossel · DOSSIÊ · Richard Branson ─────────

# ───────── SEG 7/12 · carrossel · REVISTA · Walt Disney ─────────
def seg_revista():
    def topo4(i, lg="cor-fundo-escuro", cor=C): return topo(lg, f"Matéria de capa · {i} / 4", cor)
    s1 = f"""<div class="slide" style="background:{P};color:{O}">
      <div class="abs" style="left:0;right:0;top:250px;bottom:0">{foto('disney-retrato.jpg', 'width:100%;height:100%;object-position:50% 18%')}</div>
      <div class="abs c" style="left:0;right:0;top:26px;text-align:center;font-size:330px;color:{L};line-height:.8">Euforia</div>
      <div class="abs" style="left:60px;right:60px;top:292px;display:flex;justify-content:space-between"><div class="lab" style="background:{P};padding:8px 12px 6px">Edição · Grandes nomes</div><div class="lab" style="background:{L};color:{P};padding:8px 12px 6px">Entretenimento</div></div>
      <div class="abs" style="left:0;right:0;bottom:0;background:{P};padding:44px 60px 56px">
        <div class="x" style="font-size:68px">Para vender o parque, <span class="lar">ele foi para a TV.</span></div>
        <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:22px"><div style="font-size:30px;color:#cfc8bf;font-weight:600">Walt Disney, antes da Disneyland existir</div><div style="width:150px;height:54px;background:{O};padding:6px;flex:none"><div style="height:100%;background:{BARRAS}"></div></div></div>
      </div>
      {credito('californiamuseum.org', '#cfc8bf', 'right:20px;top:360px')}</div>"""
    fatos = ["Precisava de dinheiro para construir a Disneyland", "Ofereceu um programa de TV para CBS, NBC e ABC. Só a ABC topou", "A ABC investiu US$ 500 mil e garantiu um empréstimo de US$ 4,5 milhões", "Em outubro de 1954, estreou o programa Disneyland, apresentado pelo próprio Walt"]
    s2 = f"""<div class="slide" style="background:{P};color:{O}">{topo4(2)}
      <div class="abs" style="left:80px;right:80px;top:200px"><div class="c" style="font-size:150px">O parque não existia. <span class="lar">O programa, sim.</span></div>
      <div style="margin-top:36px">{lista(fatos, L, O, F, 39, 24)}</div>
      <div style="font-size:24px;color:{C};margin-top:24px">Fontes: D23, The Walt Disney Company e PBS American Experience.</div></div></div>"""
    s3 = f"""<div class="slide" style="background:{L};color:{P}">
      <div class="abs" style="left:0;top:0;width:1080px;height:600px">{foto('disney-tv.jpg', 'width:100%;height:100%;object-position:50% 30%')}</div>
      <div class="abs" style="left:0;right:0;top:520px;height:80px;background:linear-gradient(180deg,transparent,{L})"></div>
      {credito('factsandfigment.com', '#cfc8bf', 'right:20px;top:120px')}
      <div class="abs lab" style="left:80px;top:72px;background:{P};color:{L};padding:8px 12px 6px">Matéria de capa · 3 / 4 · A lição</div>
      <div class="abs" style="left:80px;right:80px;top:640px"><div class="c" style="font-size:132px">Mostrou o sonho <span style="color:{O}">antes de ficar pronto.</span></div>
      <div class="t" style="margin-top:30px;max-width:900px;font-weight:600">O programa virou a primeira série da ABC no top 10. Quando a Disneyland abriu, em julho de 1955, o público já conhecia o dono.</div>
      <div style="font-size:22px;margin-top:18px;color:#3a3531">Fontes: Television Academy e D23.</div></div></div>"""
    s4 = cta("Castelo", "laranja", f'<div class="top">{logo("mono-preto")}<div class="lab" style="opacity:.7">Matéria de capa · 4 / 4</div></div>', 210, "Salve e mande pra quem está esperando ficar pronto")
    salvar("2026-12-07_walt-disney", [s1, s2, s3, s4])

# ───────── TER 8/12 · post único · RECIBO · o custo de não aparecer ─────────
def ter_recibo():
    zig = ",".join(f"{x}% {100 if k % 2 else 97.6}%" for k, x in enumerate([100 - i * 4 for i in range(26)]))
    papel = f"background:{O};color:{P};clip-path:polygon(0 0,100% 0,{zig})"
    def lin(a, b, forte=False):
        fs = 60 if forte else 42
        return f'<div class="c" style="display:flex;align-items:baseline;gap:12px;font-size:{fs}px;line-height:1.1;margin-top:{26 if forte else 16}px"><span>{a}</span><span style="flex:1;border-bottom:4px dotted {P};transform:translateY(-8px)"></span><span>{b}</span></div>'
    s1 = f"""<div class="slide" style="background:{L};color:{P}">
      <div class="abs" style="left:130px;right:130px;top:60px;height:930px;padding:50px 56px 0;{papel};transform:rotate(2deg)">
        <div class="c" style="font-size:80px;text-align:center">Nota de quem some</div>
        <div class="lab" style="text-align:center;margin-top:10px;font-size:20px">Empresa boa · perfil parado</div>
        <div style="border-top:4px dashed {P};margin:30px 0 14px"></div>
        {lin('Cliente que buscou seu nome', 'não achou')}{lin('Orçamento pedido', 'foi pro outro')}{lin('Indicação que te pesquisou', 'desistiu')}{lin('Último post', 'de 2022')}{lin('Site', 'fora do ar')}
        <div style="border-top:4px dashed {P};margin:34px 0 0"></div>
        {lin('Clientes perdidos', '?', True)}
        <div style="margin-top:36px;height:70px;background:{BARRAS}"></div>
        <div class="lab" style="text-align:center;margin-top:14px;font-size:18px">Pago todo mês, sem perceber</div>
      </div>
      <div class="abs x" style="left:80px;right:80px;bottom:70px;font-size:66px">O custo de não aparecer <span style="color:{O}">não vem na fatura.</span></div></div>"""
    salvar("2026-12-08_custo-nao-aparecer", [s1])

# ───────── QUA 9/12 · carrossel · FIGURINHA · Sara Blakely ─────────
def qua_figurinha():
    def stat(a, b):
        return f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:13px 0;border-top:3px solid {P}"><span class="lab" style="font-size:19px">{a}</span><span class="c" style="font-size:50px;text-align:right">{b}</span></div>'
    s1 = f"""<div class="slide" style="background:{O};color:{P}">
      <div class="abs" style="left:120px;top:70px;width:840px;height:1130px;background:{L};border:10px solid {P};border-radius:44px;transform:rotate(-3deg);padding:34px 40px 0;box-shadow:22px 22px 0 {P}">
        <div style="display:flex;justify-content:space-between;align-items:center"><div class="lab">Coleção · Grandes nomes</div><div class="c" style="font-size:64px;background:{P};color:{O};padding:10px 18px 2px;border-radius:14px">Lendária</div></div>
        <div style="margin-top:22px;height:520px;border-radius:24px;overflow:hidden;border:6px solid {P};position:relative">{foto('sara-retrato.jpg', 'width:100%;height:100%;object-position:50% 20%')}
          <div class="abs" style="left:0;bottom:0;background:{O};padding:12px 22px 4px;border-radius:0 20px 0 0;border-top:6px solid {P};border-right:6px solid {P}"><div class="c" style="font-size:96px">Sara Blakely</div></div></div>
        <div style="margin-top:20px;border-bottom:3px solid {P}">{stat('Vendia', 'Fax, de porta em porta')}{stat('Começou com', 'US$ 5 mil')}{stat('Investidores', 'Nenhum')}{stat('Fundou', 'Spanx')}</div>
        <div style="font-size:17px;margin-top:10px;color:{P}">Foto: en.wikipedia.org</div>
      </div>
      <div class="abs" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:center">{logo('cor-fundo-claro')}<div style="display:flex;align-items:center;gap:18px"><div class="lab">Vire a figurinha</div>{bar(L, 110, 30)}</div></div></div>"""
    fatos = ["Vendia aparelhos de fax de porta em porta", "Abriu a Spanx com US$ 5 mil das próprias economias, sem investidor", "Em 2000, a Oprah colocou a Spanx na lista das coisas favoritas dela", "Em 2012, a Forbes a apontou como a bilionária mais jovem a fazer a própria fortuna"]
    s2 = f"""<div class="slide" style="background:{O};color:{P}">
      <div class="abs" style="left:70px;top:80px;width:940px;height:1190px;background:{L};border:10px solid {P};border-radius:44px;padding:54px 54px 0;box-shadow:18px 18px 0 {P}">
        <div class="lab">Verso · 2 / 4 · A trajetória</div>
        <div class="x" style="font-size:66px;margin-top:22px">Do fax ao <span style="color:{O}">primeiro bilhão.</span></div>
        <div style="margin-top:30px">{lista(fatos, O, P, P, 38, 24)}</div>
        <div style="font-size:22px;color:{P};margin-top:22px">Fontes: Fortune, Stanford GSB e Entrepreneur.</div>
      </div></div>"""
    s3 = f"""<div class="slide" style="background:{P};color:{O}">
      <div class="abs" style="right:0;top:0;width:470px;height:1350px">{foto('sara-2.jpg', 'width:100%;height:100%;object-position:50% 25%')}</div>
      {credito('nytimes.com', '#cfc8bf', 'right:20px;top:120px')}
      <div class="abs lab" style="left:80px;top:80px;color:{C}">3 / 4 · A jogada dela</div>
      <div class="abs" style="left:80px;width:540px;top:200px"><div class="c" style="font-size:130px">Não mandou catálogo. <span class="lar">Mostrou.</span></div>
      <div class="t" style="margin-top:34px;color:#cfc8bf;font-size:36px">Conseguiu 10 minutos com a compradora da Neiman Marcus. Levou a compradora ao banheiro e mostrou o produto no próprio corpo.</div>
      <div class="t" style="margin-top:24px;font-size:36px;font-weight:800">Saiu com pedido para 7 lojas.</div>
      <div style="font-size:22px;margin-top:18px;color:{C}">Fontes: Fortune e Stanford GSB.</div></div></div>"""
    s4 = cta("Venda", "laranja", f'<div class="top">{logo("mono-preto")}<div class="lab" style="opacity:.7">4 / 4</div></div>', 210, "Salve e mande pra quem ainda só explica com palavras")
    salvar("2026-12-09_sara-blakely", [s1, s2, s3, s4])

# ───────── QUI 10/12 · post único · CALENDÁRIO · deixa pra janeiro ─────────
def qui_calendario():
    rot = ["depois", "amanhã", "segunda", "depois", "janeiro"]
    cel = ""
    for d in range(1, 32):
        cel += f'<div style="border:2px solid {F};border-radius:12px;height:112px;padding:8px 12px;position:relative"><div class="c" style="font-size:38px;color:{C}">{d:02d}</div><div class="lab" style="position:absolute;left:12px;bottom:10px;font-size:15px;color:#5c5650">{rot[d % 5]}</div></div>'
    s1 = f"""<div class="slide" style="background:{P};color:{O}">
      <div class="top">{logo('cor-fundo-escuro')}<div class="lab" style="color:{C}">Dezembro</div></div>
      <div class="abs x" style="left:80px;top:200px;font-size:47px;white-space:nowrap">“Começo a gravar depois.”</div>
      <div class="abs" style="left:80px;right:80px;top:300px;display:grid;grid-template-columns:repeat(6,1fr);gap:10px">{cel}</div>
      <div class="abs" style="left:-60px;right:-60px;top:600px;background:{L};color:{P};transform:rotate(-7deg);padding:26px 0 18px;text-align:center"><div class="c" style="font-size:200px">Fica pra janeiro?</div></div>
      <div class="abs t" style="left:80px;right:80px;bottom:60px;color:#cfc8bf;font-size:40px">Janeiro começa com quem <b style="color:{O}">gravou em dezembro.</b></div></div>"""
    salvar("2026-12-10_fica-pra-janeiro", [s1])

# ───────── SEX 11/12 · carrossel · ASPAS · Abilio Diniz ─────────
def sex_aspas():
    s1 = f"""<div class="slide" style="background:{O};color:{P}">
      <div class="abs" style="left:40px;top:-150px;font-family:Archivo;font-weight:800;font-stretch:125%;font-size:900px;line-height:1;color:{L}">“</div>
      <div class="abs lab" style="right:80px;top:84px;opacity:.6">1 / 4</div>
      <div class="abs" style="left:80px;right:80px;top:360px"><div class="c" style="font-size:118px;line-height:1">Todo mundo vê as glórias que eu conquisto, mas não vê os <span style="background:{P};color:{L};padding:10px 16px 0">tombos</span> que eu levo.</div></div>
      <div class="abs" style="left:80px;right:80px;bottom:76px;display:flex;align-items:center;gap:26px">
        <div style="width:150px;height:150px;border-radius:50%;overflow:hidden;border:6px solid {P};flex:none">{foto('abilio-rosto.jpg', 'width:100%;height:100%;object-position:45% 30%')}</div>
        <div style="flex:1"><div class="x" style="font-size:44px">Abilio Diniz</div><div style="font-size:28px;font-weight:600;color:#3a3531;margin-top:6px">em vídeo gravado no aniversário de 87 anos</div><div style="font-size:17px;color:#5c5650;margin-top:6px">Foto: oglobo.globo.com</div></div>
        {bar(L, 110, 30)}</div></div>"""
    fatos = ["Comandou o Grupo Pão de Açúcar, fundado pelo pai, e o levou a ser uma das maiores redes de varejo do país", "Em 2004, contou a própria trajetória no livro Caminhos e Escolhas", "Nos últimos anos, usava as redes para contar a própria história, em trechos de entrevistas e vídeos que ele mesmo gravava", "Morreu em fevereiro de 2024, aos 87 anos"]
    s2 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', '2 / 4')}
      <div class="abs" style="left:80px;right:80px;top:200px"><div class="x" style="font-size:80px">Quem foi <span class="lar">Abilio Diniz</span></div>
      <div style="margin-top:36px">{lista(fatos, L, O, F, 38, 24)}</div>
      <div style="font-size:24px;color:{C};margin-top:24px">Fontes: Mercado & Consumo, InfoMoney e Fortune.</div></div></div>"""
    s3 = f"""<div class="slide" style="background:{L};color:{P}">{topo('mono-preto', '3 / 4 · A lição', P)}
      <div class="abs" style="left:80px;right:80px;top:220px"><div class="c" style="font-size:170px">Só a glória afasta. <span style="color:{O}">O caminho aproxima.</span></div>
      <div class="t" style="margin-top:44px;font-size:42px;font-weight:600;max-width:880px">Cliente confia em quem conta como chegou lá, com os tombos no meio. É isso que transforma um nome em referência.</div></div></div>"""
    s4 = cta("Tombo", "preto", f'<div class="top">{logo("cor-fundo-escuro")}<div class="lab" style="color:{C}">4 / 4</div></div>', 210, "Salve e mande pra quem só mostra o lado bonito")
    salvar("2026-12-11_abilio-diniz", [s1, s2, s3, s4])

# ───────── SÁB 12/12 · post único · EXPECTATIVA × REALIDADE ─────────
def sab_expectativa():
    zig = ",".join(f"{x}% {100 if k % 2 else 95}%" for k, x in enumerate([100 - i * 5 for i in range(21)]))
    s1 = f"""<div class="slide" style="background:{L};color:{P}">
      <div class="abs" style="left:0;right:0;top:0;height:700px;background:{O};color:{P};clip-path:polygon(0 0,100% 0,{zig});padding:80px 80px 0">
        <div style="display:flex;justify-content:space-between;align-items:center"><div class="lab" style="background:{P};color:{O};padding:10px 16px 8px;font-size:26px">Expectativa</div>{logo('cor-fundo-claro', 40)}</div>
        <div class="c" style="font-size:138px;margin-top:40px;line-height:.9">“Quem precisar vai me achar no Google.”</div></div>
      <div class="abs" style="left:80px;right:80px;top:740px">
        <div class="lab" style="background:{P};color:{L};padding:10px 16px 8px;font-size:26px;display:inline-block">Realidade</div>
        <div style="background:{P};color:{O};border-radius:30px;padding:34px 38px;margin-top:30px;display:flex;align-items:center;gap:30px">
          <div style="width:110px;height:110px;border-radius:50%;background:{L};display:grid;place-items:center;flex:none"><div class="c" style="font-size:86px;color:{P};margin-top:10px">?</div></div>
          <div><div class="x" style="font-size:52px">Aparece o seu concorrente</div><div style="font-size:38px;font-weight:600;color:#cfc8bf;margin-top:10px">com vídeo, avaliações e site no ar.</div></div></div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:44px"><div style="font-size:34px;font-weight:700">Já pesquisou o seu próprio nome?</div>{bar(P, 110, 30)}</div></div></div>"""
    salvar("2026-12-12_achar-no-google", [s1])

# ───────── DOM 13/12 · carrossel · PARE · esperar estar pronto ─────────
def dom_pare():
    oct_ = "clip-path:polygon(29.3% 0,70.7% 0,100% 29.3%,100% 70.7%,70.7% 100%,29.3% 100%,0 70.7%,0 29.3%)"
    s1 = f"""<div class="slide" style="background:{P};color:{O}">
      <div class="abs" style="left:110px;top:70px;width:860px;height:860px;background:{O};{oct_}"></div>
      <div class="abs" style="left:134px;top:94px;width:812px;height:812px;background:{L};{oct_};display:grid;place-items:center">
        <div class="c" style="font-size:400px;color:{P};margin-top:24px">Pare</div></div>
      <div class="abs" style="left:80px;right:80px;bottom:84px"><div class="x" style="font-size:78px">de esperar estar <span class="lar">pronto.</span></div></div></div>"""
    def placa(t):
        return f'<div style="background:{O};color:{P};border-radius:22px;padding:8px"><div style="border:5px solid {P};border-radius:16px;padding:26px 30px;display:flex;justify-content:space-between;align-items:center"><div class="c" style="font-size:76px;white-space:nowrap">{t}</div>{bar(L, 130, 50)}</div></div>'
    s2 = f"""<div class="slide" style="background:{P};color:{O}"><div class="top">{logo('cor-fundo-escuro')}<div class="lab" style="color:{C}">2 / 3</div></div>
      <div class="abs" style="left:80px;right:80px;top:200px"><div class="x" style="font-size:74px">Ninguém começa pronto. <span class="lar">Fica pronto fazendo.</span></div>
      <div style="display:flex;flex-direction:column;gap:22px;margin-top:50px">{placa('Grave com o que tem')}{placa('Ajuste no caminho')}{placa('Repita toda semana')}</div></div></div>"""
    s3 = cta("Pronto", "laranja", f'<div class="top">{logo("mono-preto")}<div class="lab" style="opacity:.7">3 / 3</div></div>', 210, "Salve e mande pra quem vive dizendo que ainda não está pronto")
    salvar("2026-12-13_pare-esperar-pronto", [s1, s2, s3])

for f in (seg_revista, ter_recibo, qua_figurinha, qui_calendario, sex_aspas, sab_expectativa, dom_pare):
    f()
print("ok")
