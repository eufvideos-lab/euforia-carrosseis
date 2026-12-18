#!/usr/bin/env python3
"""Semana 21 a 27/12/2026 nos modelos Play em Movimento.
Uso: python3 semana_2026-12-21.py  -> grava carrosseis/<pasta>/slides.html; depois render_post.js."""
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


# ───────── SEG 21/12 · carrossel · FIGURINHA · Phil Knight ─────────
def seg_figurinha():
    def stat(a, b):
        return f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:13px 0;border-top:3px solid {P}"><span class="lab" style="font-size:19px">{a}</span><span class="c" style="font-size:50px;text-align:right">{b}</span></div>'
    s1 = f"""<div class="slide" style="background:{L};color:{P}">
      <div class="abs" style="left:120px;top:70px;width:840px;height:1130px;background:{O};border:10px solid {P};border-radius:44px;transform:rotate(-3deg);padding:34px 40px 0;box-shadow:22px 22px 0 {P}">
        <div style="display:flex;justify-content:space-between;align-items:center"><div class="lab">Coleção · Grandes nomes</div><div class="c" style="font-size:64px;background:{P};color:{L};padding:10px 18px 2px;border-radius:14px">Rara</div></div>
        <div style="margin-top:22px;height:520px;border-radius:24px;overflow:hidden;border:6px solid {P};position:relative">{foto('knight-pista.jpg', 'width:100%;height:100%;object-position:78% 30%')}<div class="abs lab" style="right:14px;top:14px;background:{P};color:{O};padding:8px 12px 6px;font-size:18px">Phil Knight, 2º da direita, em 1958</div>
          <div class="abs" style="left:0;bottom:0;background:{L};padding:12px 22px 4px;border-radius:0 20px 0 0;border-top:6px solid {P};border-right:6px solid {P}"><div class="c" style="font-size:96px">Phil Knight</div></div></div>
        <div style="margin-top:20px;border-bottom:3px solid {P}">{stat('Fundou', 'Blue Ribbon, 1964')}{stat('Vendia', 'No porta-malas')}{stat('Onde', 'Provas de atletismo')}{stat('Virou', 'Nike, em 1971')}</div>
        <div style="font-size:17px;margin-top:10px;color:#5c5650">Foto: commons.wikimedia.org</div>
      </div>
      <div class="abs" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:center">{logo('mono-preto')}<div style="display:flex;align-items:center;gap:18px"><div class="lab">Vire a figurinha</div>{bar(P, 110, 30)}</div></div></div>"""
    s2 = f"""<div class="slide" style="background:{L};color:{P}">
      <div class="abs" style="left:70px;top:80px;width:940px;height:1190px;background:{O};border:10px solid {P};border-radius:44px;padding:54px 54px 0;box-shadow:18px 18px 0 {P}">
        <div class="lab" style="color:{B}">Verso · 2 / 4 · A jogada dele</div>
        <div class="x" style="font-size:70px;margin-top:26px">Ele não esperou o corredor entrar numa loja. <span style="color:{B}">Foi até a pista.</span></div>
        <div style="border-top:4px solid {P};margin-top:40px;padding-top:30px;font-size:38px;line-height:1.3;font-weight:600">Em 1964, Phil Knight e o treinador Bill Bowerman fundaram a Blue Ribbon Sports. Os primeiros tênis eram vendidos do porta-malas do carro dele, nas provas de atletismo. Em 1971, a empresa virou Nike.</div>
        <div style="font-size:22px;color:#5c5650;margin-top:30px">Fontes: Nike, Stanford GSB e MIT (Lemelson).</div>
      </div></div>"""
    s3 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', 'Verso · 3 / 4 · A lição')}
      <div class="abs" style="left:80px;right:80px;top:220px"><div class="c" style="font-size:150px">Vá até onde <span class="lar">o cliente está.</span></div>
      <div class="t" style="margin-top:40px;color:#cfc8bf;font-size:40px">Em 1964, o cliente dele estava na pista. O seu, hoje, está pesquisando no Google, no YouTube e no celular.</div>
      <div class="t" style="margin-top:26px;font-size:40px;font-weight:800">Se você não aparece lá, ele compra de quem aparece.</div></div></div>"""
    s4 = cta("Pista", "laranja", f'<div class="top">{logo("mono-preto")}<div class="lab" style="opacity:.6">4 / 4</div></div>', 210, "Salve e mande pra quem ainda espera o cliente chegar")
    salvar("2026-12-21_phil-knight", [s1, s2, s3, s4])

# ───────── TER 22/12 · post único · HOLOFOTE ─────────
def ter_holofote():
    s1 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', 'Insight')}
      <div class="abs" style="left:-60px;top:170px;width:1200px;height:1200px;border-radius:50%;background:{L}"></div>
      <div class="abs" style="left:110px;right:110px;top:400px;color:{P};text-align:center"><div class="lab" style="font-size:26px">Anota essa</div>
        <div class="x" style="font-size:92px;margin-top:30px">O cliente que vai te contratar em março está pesquisando agora.</div>
        <div style="font-size:36px;font-weight:600;margin-top:40px">E o que ele encontra sobre você?</div></div>
      <div class="abs" style="left:0;right:0;bottom:90px;display:flex;justify-content:center">{bar(P, 130, 36)}</div></div>"""
    salvar("2026-12-22_cliente-marco", [s1])

# ───────── QUA 23/12 · carrossel · ASPAS · Jeff Bezos ─────────
def qua_aspas():
    s1 = f"""<div class="slide" style="background:{O};color:{P}">
      <div class="abs" style="left:40px;top:-150px;font-family:Archivo;font-weight:800;font-stretch:125%;font-size:900px;line-height:1;color:{L}">“</div>
      <div class="abs lab" style="right:80px;top:84px;opacity:.6">1 / 4</div>
      <div class="abs" style="left:80px;right:80px;top:420px"><div class="c" style="font-size:170px;line-height:1">Tudo gira em torno do <span style="background:{P};color:{L};padding:10px 16px 0;margin-left:-16px">longo prazo.</span></div></div>
      <div class="abs" style="left:80px;right:80px;bottom:76px;display:flex;align-items:center;gap:26px">
        <div style="width:150px;height:150px;border-radius:50%;overflow:hidden;border:6px solid {P};flex:none">{foto('bezos-retrato.jpg', 'width:100%;height:100%;object-position:50% 12%;transform:scale(1.7);transform-origin:52% 22%')}</div>
        <div style="flex:1"><div class="x" style="font-size:44px">Jeff Bezos</div><div style="font-size:28px;font-weight:600;color:#3a3531;margin-top:6px">fundador da Amazon, na carta aos acionistas de 1997</div><div style="font-size:17px;color:#5c5650;margin-top:6px">Foto: wikipedia.org</div></div>
        {bar(L, 110, 30)}</div></div>"""
    s2 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', '2 / 4 · O contexto')}
      <div class="abs" style="left:80px;right:80px;top:210px"><div class="x" style="font-size:84px">Uma carta de 1997 que a Amazon <span class="lar">anexa até hoje.</span></div>
      <div class="t" style="margin-top:44px;color:#cfc8bf;font-size:40px">Na primeira carta aos acionistas, Bezos avisou: a empresa ia tomar decisões pensando no longo prazo, e não no resultado do trimestre.</div>
      <div class="t" style="margin-top:30px;color:#cfc8bf;font-size:40px">Desde então, essa carta vai anexada às cartas dos anos seguintes.</div>
      <div style="font-size:24px;color:{C};margin-top:34px">Fonte: carta aos acionistas de 1997 (aboutamazon.com) e Quartr.</div></div></div>"""
    s3 = f"""<div class="slide" style="background:{L};color:{P}">{topo('mono-preto', '3 / 4 · Na prática', P)}
      <div class="abs" style="left:80px;right:80px;top:220px"><div class="c" style="font-size:128px">Quem pensa no trimestre posta. <span style="color:{O}">Quem pensa no longo prazo constrói.</span></div>
      <div class="t" style="margin-top:44px;font-size:42px;font-weight:600;max-width:900px">Um vídeo bem feito continua sendo encontrado meses depois. É conteúdo trabalhando por você enquanto você atende.</div></div></div>"""
    s4 = cta("Prazo", "off", f'<div class="top">{logo("cor-fundo-claro")}<div class="lab" style="opacity:.6">4 / 4</div></div>', 210, "Salve e mande pra quem só pensa no próximo post")
    salvar("2026-12-23_jeff-bezos", [s1, s2, s3, s4])

# ───────── QUI 24/12 · post único · ECO · presente / presença ─────────
def qui_eco():
    linhas = ""
    for cor in [P, "#7a3410"]:
        linhas += f'<div class="c" style="font-size:236px;color:transparent;-webkit-text-stroke:3px {cor};line-height:.88;opacity:.55">Presente</div>'
    s1 = f"""<div class="slide" style="background:{L};color:{P}">
      <div class="top">{logo('mono-preto')}<div class="lab" style="opacity:.6">Véspera de Natal</div></div>
      <div class="abs" style="left:76px;top:190px">{linhas}
        <div style="position:relative;display:inline-block"><div class="c" style="font-size:236px;line-height:.88;color:{O}">Presença</div>
        <div class="abs" style="left:0;right:0;bottom:-30px">{bar(P, '100%', 24, 'width:100%')}</div></div>
      </div>
      <div class="abs" style="left:80px;right:80px;bottom:90px"><div class="x" style="font-size:60px">O melhor presente para o seu negócio em 2027.</div>
      <div style="font-size:34px;font-weight:700;margin-top:24px">Feliz Natal, da equipe Grupo Euforia.</div></div></div>"""
    salvar("2026-12-24_presente-presenca", [s1])

# ───────── SEX 25/12 · carrossel · PLACAR · Natal ─────────
def sex_placar():
    dados = [("+380", "ecossistemas digitais"), ("+R$ 18,2 mi", "faturados pelos clientes"), ("+2,1 bi", "de visualizações")]
    def chrome(ativo, i):
        cels = ""
        for k, (v, l) in enumerate(dados):
            on = k == ativo
            st = f"background:{L};color:{P};border-color:{L}" if on else f"color:{C};border-color:#3a3531"
            cels += f'<div style="flex:1;border:3px solid;border-radius:14px;padding:18px 20px 16px;{st}"><div class="c" style="font-size:58px">{v}</div><div style="font-size:19px;font-weight:600;margin-top:8px;line-height:1.2">{l}</div></div>'
        return f'<div class="top">{logo("cor-fundo-escuro")}<div class="lab" style="color:{C}">Feliz Natal · {i} / 5</div></div><div class="abs" style="left:80px;right:80px;bottom:72px;display:flex;gap:14px">{cels}</div>'
    def num(ativo, i, pre, grande, pos, linha, apoio):
        pre_h = f'<div class="c" style="font-size:150px;color:{O};margin-bottom:-6px">{pre}</div>' if pre else ""
        tam = 455 if pos else 520
        pos_h = f'<span style="font-size:.42em;color:{O};margin-left:14px">{pos}</span>' if pos else ""
        return f"""<div class="slide" style="background:{P};color:{O}">{chrome(ativo, i)}
          <div class="abs" style="left:76px;right:60px;top:190px">{pre_h}
            <div class="c" style="font-size:{tam}px;color:{L};white-space:nowrap">{grande}{pos_h}</div>
            <div class="x" style="font-size:56px;margin-top:34px;max-width:900px">{linha}</div>
            <div class="t" style="margin-top:22px;font-size:34px;color:#cfc8bf;max-width:860px">{apoio}</div></div></div>"""
    s1 = f"""<div class="slide" style="background:{P};color:{O}">{chrome(-1, 1)}
      <div class="abs" style="left:80px;right:80px;top:220px"><div class="c" style="font-size:250px;color:{L};line-height:.86">Feliz Natal.</div>
      <div class="x" style="font-size:66px;margin-top:50px">Antes do ano acabar, um obrigado em três números.</div>
      <div class="t" style="margin-top:30px;color:#cfc8bf;font-size:38px">Cada um deles tem o nome de um cliente que confiou na gente.</div></div></div>"""
    s2 = num(0, 2, "", "+380", "", "Ecossistemas digitais criados", "Cada um, um negócio que passou a ser encontrado.")
    s3 = num(1, 3, "+R$", "18,2", "mi", "Que ajudamos nossos clientes a faturar", "O resultado é deles. A gente constrói o caminho.")
    s4 = num(2, 4, "", "+2,1", "bi", "De visualizações geradas", "Gente assistindo quem ensina o que sabe.")
    s5 = f"""<div class="slide" style="background:{P};color:{O}">{chrome(-1, 5)}
      <div class="abs" style="left:80px;right:80px;top:200px">
        <div class="x" style="font-size:76px">Agende um <span class="lar">{RX} gratuito</span> com a nossa equipe.</div>
        <div class="box" style="margin-top:50px;color:{L}"><div class="lab" style="color:{O}">Comente</div><div class="x" style="font-size:130px">Natal</div></div>
        <div class="t" style="margin-top:32px;font-size:31px;color:#cfc8bf">A gente te manda o link no direct. <b style="color:{O}">Exclusivo para profissionais com resultado no offline</b> que precisam escalar no digital.</div></div></div>"""
    salvar("2026-12-25_feliz-natal-placar", [s1, s2, s3, s4, s5])

# ───────── SÁB 26/12 · post único · KIT · fim de ano ─────────
def sab_kit():
    def caixa(icone, leg):
        return f'<div style="border:6px solid {P};border-radius:26px;background:{O};color:{P};padding:26px;display:flex;flex-direction:column;justify-content:space-between;height:390px"><div style="flex:1;display:grid;place-items:center">{icone}</div><div class="c" style="font-size:58px;line-height:.9;text-align:center">{leg}</div></div>'
    panetone = f'<div style="position:relative;width:230px;height:200px"><div class="abs" style="left:0;right:0;top:0;height:120px;background:{B};border-radius:115px 115px 20px 20px"></div><div class="abs" style="left:10px;right:10px;bottom:0;height:100px;border:6px solid {P};border-radius:0 0 20px 20px;background:repeating-linear-gradient(90deg,{L} 0 18px,{O} 18px 30px)"></div></div>'
    presente = f'<div style="position:relative;width:200px;height:190px"><div class="abs" style="left:0;right:0;bottom:0;height:140px;background:{L};border:6px solid {P};border-radius:12px"></div><div class="abs" style="left:-10px;right:-10px;top:30px;height:44px;background:{L};border:6px solid {P};border-radius:10px"></div><div class="abs" style="left:85px;top:30px;width:30px;bottom:0;background:{P}"></div><div class="abs" style="left:55px;top:-4px;width:40px;height:40px;border:8px solid {P};border-radius:50% 50% 0 50%;transform:rotate(45deg)"></div><div class="abs" style="left:105px;top:-4px;width:40px;height:40px;border:8px solid {P};border-radius:50% 50% 50% 0;transform:rotate(-45deg)"></div></div>'
    planilha = f'<div style="width:240px;height:170px;border:6px solid {P};border-radius:12px;background:linear-gradient({A},{A}) 0 0/100% 36px no-repeat,repeating-linear-gradient(0deg,transparent 0 32px,{P} 32px 35px),repeating-linear-gradient(90deg,transparent 0 76px,{P} 76px 79px)"></div>'
    cal = f'<div style="width:200px;height:200px;border:6px solid {P};border-radius:18px;overflow:hidden;background:{O}"><div class="lab" style="background:{L};color:{P};text-align:center;padding:12px 0 8px;font-size:22px">Janeiro</div><div class="c" style="font-size:110px;text-align:center;margin-top:8px">1</div></div>'
    s1 = f"""<div class="slide" style="background:{O};color:{P}">
      <div class="abs" style="left:70px;right:70px;top:66px;display:flex;justify-content:space-between;align-items:center">{logo('cor-fundo-claro', 40)}<div class="lab" style="opacity:.6">Meme de fim de ano</div></div>
      <div class="abs" style="left:70px;right:70px;top:150px"><div class="c" style="font-size:118px;line-height:.88;white-space:nowrap">Kit de fim de ano<br><span style="color:{B}">do empresário</span></div></div>
      <div class="abs" style="left:70px;right:70px;top:440px;display:grid;grid-template-columns:1fr 1fr;gap:20px">
        {caixa(panetone, 'Panetone')}{caixa(presente, 'Amigo secreto')}{caixa(planilha, 'Planilha de metas')}{caixa(cal, '“Em janeiro eu começo”')}</div></div>"""
    salvar("2026-12-26_kit-fim-de-ano", [s1])

# ───────── DOM 27/12 · carrossel · MARCA-TEXTO · Essencialismo ─────────
def dom_marcatexto():
    def linhas(n, ws):
        return "".join(f'<div style="height:18px;border-radius:9px;background:#ff9a63;width:{ws[k % len(ws)]}%;margin-top:26px"></div>' for k in range(n))
    cab = lambda i: f'<div class="abs" style="left:90px;right:90px;top:80px;display:flex;justify-content:space-between;border-bottom:3px solid {P};padding-bottom:16px"><div class="lab" style="font-size:19px">Essencialismo · Greg McKeown</div><div class="lab" style="font-size:19px">{i} / 3</div></div>'
    fita = f'<div class="abs" style="right:250px;top:0;width:76px;height:210px;background:{P};clip-path:polygon(0 0,100% 0,100% 100%,50% 82%,0 100%)"></div>'
    hl = "box-decoration-break:clone;-webkit-box-decoration-break:clone"
    s1 = f"""<div class="slide" style="background:{L};color:{P}">{cab(1)}{fita}
      <div class="abs" style="left:90px;right:90px;top:170px">{linhas(4, [100, 96, 100, 58])}
        <div style="margin:54px 0 28px;font-size:96px;font-weight:800;line-height:1.18;letter-spacing:-.02em"><span style="background:{O};{hl};padding:2px 14px;margin-left:-14px">Se você não prioriza a sua vida, alguém vai priorizar por você.</span></div>
        {linhas(5, [100, 94, 100, 97, 40])}</div>
      <div class="abs" style="left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center"><div class="x" style="font-size:38px">A frase que vale o livro</div>{bar(P, 110, 30)}</div></div>"""
    s2 = f"""<div class="slide" style="background:{L};color:{P}">{cab(2)}{fita}
      <div class="abs" style="left:90px;right:90px;top:220px"><div class="x" style="font-size:66px">Agora troque “vida” por “marca”</div>
        <div style="margin-top:50px"><div class="lab">Em vez de</div>
          <div style="position:relative;display:inline-block;margin-top:14px"><div style="font-size:54px;font-weight:700;line-height:1.2;color:#7a3410">“Em 2027 eu faço de tudo.”</div><div class="abs" style="left:-10px;right:-10px;top:50%;margin-top:-10px;transform:rotate(-2deg)">{bar(P, '100%', 18, 'width:100%')}</div></div></div>
        <div style="margin-top:60px"><div class="lab">Experimente</div>
          <div style="font-size:62px;font-weight:800;line-height:1.2;margin-top:14px"><span style="background:{O};{hl};padding:2px 12px;margin-left:-12px">“Em 2027, quem pesquisar o meu nome vai me encontrar.”</span></div></div>
        <div style="font-size:36px;font-weight:600;margin-top:50px">Se você não escolhe como o cliente te encontra, o concorrente escolhe por você.</div></div></div>"""
    s3 = cta("Escolha", "off", f'<div class="top">{logo("cor-fundo-claro")}<div class="lab" style="opacity:.6">3 / 3</div></div>', 210, "Salve para reler no primeiro dia útil de 2027")
    salvar("2026-12-27_essencialismo", [s1, s2, s3])

for f in (seg_figurinha, ter_holofote, qua_aspas, qui_eco, sex_placar, sab_kit, dom_marcatexto):
    f()
print("ok")
