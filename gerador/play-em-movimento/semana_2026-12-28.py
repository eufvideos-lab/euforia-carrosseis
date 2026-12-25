#!/usr/bin/env python3
"""Semana 28/12/2026 a 3/1/2027 nos modelos Play em Movimento.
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




# ───────── SEG 28/12 · carrossel · REVISTA · Howard Schultz ─────────
def seg_revista():
    s1 = f"""<div class="slide" style="background:{P};color:{O}">
      <div class="abs" style="left:0;right:0;top:250px;bottom:0">{foto('schultz-retrato.jpg', 'width:100%;height:100%;object-position:50% 18%')}</div>
      <div class="abs c" style="left:0;right:0;top:26px;text-align:center;font-size:330px;color:{L};line-height:.8">Euforia</div>
      <div class="abs" style="left:60px;right:60px;top:292px;display:flex;justify-content:space-between"><div class="lab" style="background:{P};padding:8px 12px 6px">Edição · Grandes nomes</div><div class="lab" style="background:{L};color:{P};padding:8px 12px 6px">Negócios</div></div>
      <div class="abs" style="left:0;right:0;bottom:0;background:{P};padding:44px 60px 56px">
        <div class="x" style="font-size:72px">Ele não vendia café. <span class="lar">Vendia o lugar.</span></div>
        <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:22px"><div style="font-size:30px;color:#cfc8bf;font-weight:600">Howard Schultz e a ideia que fez a Starbucks</div><div style="width:150px;height:54px;background:{O};padding:6px"><div style="height:100%;background:{BARRAS}"></div></div></div>
      </div>
      {credito('wikipedia.org', '#cfc8bf', 'right:20px;top:360px')}</div>"""
    fatos = ["Em 1982, entrou na Starbucks para cuidar das lojas e do marketing", "Em 1983, numa viagem a Milão, viu os cafés como ponto de encontro do bairro", "Em 1987, comprou a empresa e levou a ideia do “terceiro lugar”, entre a casa e o trabalho"]
    s2 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', 'Matéria de capa · 2 / 4')}
      <div class="abs" style="left:80px;right:80px;top:200px"><div class="c" style="font-size:150px">O café era o motivo. <span class="lar">O lugar era a marca.</span></div>
      <div style="margin-top:40px">{lista(fatos, L, O, F, 38, 24)}</div>
      <div style="font-size:24px;color:{C};margin-top:26px">Fontes: linha do tempo oficial da Starbucks e Wikipédia.</div></div></div>"""
    s3 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', 'A lição · 3 / 4')}
      <div class="abs" style="left:80px;right:80px;top:230px"><div class="x" style="font-size:96px">Antes de comprar, o cliente <span class="lar">sente o lugar.</span></div>
      <div class="t" style="margin-top:50px;color:#cfc8bf;font-size:42px">Na internet, o seu conteúdo é esse lugar. É onde o cliente te conhece, entende como você pensa e decide se quer entrar.</div>
      <div class="t" style="margin-top:34px;font-size:42px;font-weight:700">Quem não tem esse lugar vira só mais um nome numa lista.</div></div></div>"""
    s4 = cta("Lugar", "preto", f'<div class="top">{logo("cor-fundo-escuro")}<div class="lab" style="opacity:.6">4 / 4</div></div>')
    salvar("2026-12-28_howard-schultz", [s1, s2, s3, s4])


# ───────── TER 29/12 · post único · EXPECTATIVA × REALIDADE · viralizar ─────────
def ter_expectativa():
    zig = ",".join(f"{x}% {100 if k % 2 else 95}%" for k, x in enumerate([100 - i * 5 for i in range(21)]))
    s1 = f"""<div class="slide" style="background:{O};color:{P}">
      <div class="abs" style="left:0;right:0;top:0;height:640px;background:{P};color:{O};clip-path:polygon(0 0,100% 0,{zig});padding:80px 80px 0">
        <div style="display:flex;justify-content:space-between;align-items:center"><div class="lab" style="background:{O};color:{P};padding:10px 16px 8px;font-size:26px">Expectativa</div>{logo('cor-fundo-escuro', 40)}</div>
        <div class="c" style="font-size:150px;margin-top:50px;line-height:.9">“Esse vídeo vai <span class="lar">viralizar.</span>”</div></div>
      <div class="abs" style="left:80px;right:80px;top:720px">
        <div class="lab" style="background:{L};color:{P};padding:10px 16px 8px;font-size:26px;display:inline-block">Realidade</div>
        <div style="background:{A};border-radius:30px;padding:34px 38px;margin-top:28px;display:flex;align-items:center;gap:30px">
          <div style="width:110px;height:110px;border-radius:50%;background:{P};display:grid;place-items:center;flex:none">{bar(L, 46, 40)}</div>
          <div><div class="x" style="font-size:58px">Poucas visualizações.</div><div style="font-size:42px;font-weight:600;color:#3a3531;margin-top:12px">Uma delas era o cliente que fechou o maior contrato do ano.</div></div></div>
        <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:60px"><div class="x" style="font-size:44px">Não é sobre muita gente.<br><span style="color:{B}">É sobre a pessoa certa.</span></div>{bar(L, 110, 30)}</div></div></div>"""
    salvar("2026-12-29_expectativa-viralizar", [s1])


# ───────── QUA 30/12 · carrossel · DOSSIÊ · Milton Hershey ─────────
def qua_dossie():
    def campo(a, b):
        return f'<div style="display:grid;grid-template-columns:150px 1fr;align-items:baseline;padding:16px 0;border-bottom:3px dotted {P}"><span class="lab" style="font-size:20px">{a}</span><span class="c" style="font-size:44px;white-space:nowrap">{b}</span></div>'
    pasta = f'<div class="abs" style="left:50px;top:120px;width:520px;height:90px;background:{A};border-radius:26px 26px 0 0"></div><div class="abs" style="left:50px;right:50px;top:190px;bottom:60px;background:{A};border-radius:0 30px 30px 30px"></div>'
    s1 = f"""<div class="slide" style="background:{L};color:{P}">{pasta}
      <div class="abs lab" style="left:86px;top:146px;font-size:24px">Arquivo · Grandes nomes</div>
      <div class="abs" style="left:100px;top:250px;width:880px;height:900px;background:{O};transform:rotate(-2deg);padding:50px 50px 0">
        <div class="c" style="font-size:150px">Dossiê</div>
        <div style="width:500px;margin-top:20px">{campo('Nome', 'Milton S. Hershey')}{campo('Cargo', 'Fundador da Hershey')}{campo('Época', '1857 a 1945')}{campo('Arma', 'Uma cidade-vitrine')}</div>
      </div>
      <div class="abs" style="right:80px;top:300px;width:320px;height:420px;background:{O};padding:16px 16px 60px;transform:rotate(5deg);box-shadow:10px 10px 0 {P}">{foto('hershey-retrato.jpg', 'width:100%;height:100%;object-position:50% 20%')}<div style="font-size:16px;margin-top:10px;color:#5c5650">Foto: wikipedia.org</div></div>
      <div class="abs" style="right:210px;top:262px;width:44px;height:120px;border:9px solid {P};border-radius:22px;transform:rotate(12deg)"></div>
      <div class="abs c" style="right:100px;top:790px;font-size:76px;color:{L};border:9px solid {L};border-radius:18px;padding:16px 24px 4px;transform:rotate(-9deg)">3 curiosidades</div>
      <div class="abs x" style="left:130px;right:130px;bottom:150px;font-size:80px;transform:rotate(-2deg)">Quase não <span style="color:{B}">anunciava.</span></div></div>"""
    cur = ["Faliu com doces na Filadélfia e em Nova York antes de acertar com caramelos, em Lancaster.", "Construiu uma cidade inteira em volta da fábrica, com casas, escola e parque.", "A Hershey só passou a anunciar em rede nacional em 1970, 25 anos depois da morte dele."]
    s2 = f"""<div class="slide" style="background:{L};color:{P}">{pasta}
      <div class="abs lab" style="left:86px;top:146px;font-size:24px">Arquivo · 2 / 4</div>
      <div class="abs" style="left:90px;top:240px;width:900px;height:1000px;background:{O};padding:54px 54px 0">
        <div class="c" style="font-size:120px">3 curiosidades</div>
        <div style="margin-top:20px">{lista(cur, B, P, P, 38, 24)}</div>
        <div style="font-size:22px;color:#5c5650;margin-top:24px">Fontes: Hershey Community Archives e The Hershey Company.</div>
      </div></div>"""
    s3 = f"""<div class="slide" style="background:{L};color:{P}">{pasta}
      <div class="abs lab" style="left:86px;top:146px;font-size:24px">Arquivo · 3 / 4</div>
      <div class="abs" style="left:90px;top:240px;width:900px;height:1000px;background:{O};padding:60px 60px 0">
        <div class="lab" style="color:{B}">Conclusão do arquivo</div>
        <div class="x" style="font-size:74px;margin-top:24px">A propaganda era a própria marca.</div>
        <div class="t" style="margin-top:40px;font-size:40px">A cidade, a fábrica e o produto falavam por ele. Quem conhecia, contava para os outros.</div>
        <div class="t" style="margin-top:34px;font-size:40px;font-weight:700">Hoje, a sua cidade-vitrine é o seu conteúdo: o lugar onde o cliente vê o seu trabalho antes de te chamar.</div>
      </div></div>"""
    s4 = cta("Cidade", "laranja", f'<div class="top">{logo("mono-preto")}<div class="lab" style="opacity:.6">4 / 4</div></div>')
    salvar("2026-12-30_milton-hershey", [s1, s2, s3, s4])


# ───────── QUI 31/12 · post único · INGRESSO · Réveillon ─────────
def qui_ingresso():
    furo = f"radial-gradient(circle at 0 50%,transparent 34px,#000 35px) left/51% 100% no-repeat,radial-gradient(circle at 100% 50%,transparent 34px,#000 35px) right/51% 100% no-repeat"
    s1 = f"""<div class="slide" style="background:{O};color:{P}">
      <div class="top">{logo('cor-fundo-claro')}<div class="lab" style="opacity:.6">31 de dezembro</div></div>
      <div class="abs x" style="left:80px;right:80px;top:190px;font-size:112px">Seu ingresso<br>para <span style="color:{B}">2027.</span></div>
      <div class="abs" style="left:-30px;top:540px;width:1140px;height:480px;transform:rotate(-6deg);display:grid;grid-template-columns:1fr 290px;-webkit-mask:{furo};mask:{furo}">
        <div style="background:{P};color:{O};padding:48px 50px 0 90px;border-right:6px dashed {O}">
          <div class="lab" style="font-size:24px;color:{L}">Vale</div>
          <div class="c" style="font-size:136px;margin-top:8px;white-space:nowrap">Um ano no ar</div>
          <div style="display:flex;gap:40px;margin-top:26px"><div><div class="lab" style="font-size:16px;opacity:.6">Embarque</div><div class="c" style="font-size:56px">01/01/2027</div></div><div><div class="lab" style="font-size:16px;opacity:.6">Destino</div><div class="c" style="font-size:56px">Ser encontrado</div></div></div>
        </div>
        <div style="background:{L};color:{P};padding:48px 70px 0 36px"><div class="lab" style="font-size:20px">Admite</div><div class="c" style="font-size:250px;line-height:.8;margin-top:10px">1</div>
          <div style="margin-top:26px;height:96px;background:{BARRAS}"></div></div>
      </div>
      <div class="abs" style="left:80px;right:80px;bottom:80px;display:flex;justify-content:space-between;align-items:center"><div class="x" style="font-size:38px">Feliz Ano Novo.</div><div style="font-size:30px;font-weight:600;color:#3a3531">Equipe Grupo Euforia</div></div></div>"""
    salvar("2026-12-31_ingresso-2027", [s1])


# ───────── SEX 01/01 · carrossel · PLAYER · 52 semanas ─────────
def sex_player():
    bg = f"background:{G};color:{O}"
    chrome = g.player_chrome
    s1 = f"""<div class="slide" style="{bg}">
      <div class="abs" style="right:-150px;top:150px">{sym(L, 520)}</div>
      {chrome(1, 4, 'Abertura', 'A seguir: a conta')}
      <div class="abs" style="left:80px;right:80px;bottom:250px">
        <div class="x" style="font-size:104px">Feliz 2027.<br><span class="lar">Aperte o play.</span></div>
        <div class="t" style="margin-top:28px;max-width:780px;color:#cfc8bf">Um ano tem 52 semanas. Quantas vezes o seu cliente vai te encontrar nelas?</div>
      </div></div>"""
    s2 = f"""<div class="slide" style="{bg}">
      {chrome(2, 4, 'A conta', 'A seguir: o acúmulo')}
      <div class="abs c" style="left:60px;top:200px;font-size:520px;color:transparent;-webkit-text-stroke:5px {L}">52</div>
      <div class="abs" style="left:80px;right:80px;top:690px">
        <div class="x" style="font-size:88px">Um vídeo por semana.<br><span class="lar">52 chances.</span></div>
        <div class="t" style="margin-top:34px;max-width:860px;color:#cfc8bf">De ser achado no Google, de responder a dúvida certa, de ser lembrado quando o cliente decidir.</div>
      </div></div>"""
    meses = [("Janeiro", 4), ("Março", 13), ("Junho", 26), ("Setembro", 39), ("Dezembro", 52)]
    tr = ""
    for k, (nome, n) in enumerate(meses):
        cor = L if k % 2 == 0 else O
        w = 480 + int(420 * n / 52)
        tr += f'<div style="position:relative;height:58px">{bar(cor, w, 58)}<div class="lab abs" style="left:26px;top:15px;color:{P};font-size:23px;white-space:nowrap">{nome} · {n} vídeos no ar</div></div>'
    s3 = f"""<div class="slide" style="{bg}">
      {chrome(3, 4, 'O acúmulo', 'A seguir: o seu play')}
      <div class="abs" style="left:80px;right:80px;top:200px"><div class="x" style="font-size:84px">O vídeo de janeiro <span class="lar">não some.</span></div></div>
      <div class="abs" style="left:80px;top:470px;display:flex;flex-direction:column;gap:22px">{tr}</div>
      <div class="abs t" style="left:80px;right:80px;top:900px;color:#cfc8bf;max-width:860px">Cada vídeo continua sendo encontrado. Em dezembro, os 52 seguem trabalhando por você.</div>
      </div>"""
    s4 = f"""<div class="slide" style="{bg}">
      {chrome(4, 4, 'O seu play', 'Fim')}
      <div class="abs" style="left:80px;right:80px;top:200px">
        <div class="x" style="font-size:76px">Agende um <span class="lar">{RX} gratuito</span> com a nossa equipe.</div>
        <div class="box" style="margin-top:56px;color:{L}"><div class="lab" style="color:{O}">Comente</div><div class="x" style="font-size:120px">Semana</div></div>
        <div class="t" style="margin-top:36px;font-size:32px;color:#cfc8bf">A gente te manda o link no direct. <b style="color:{O}">Exclusivo para profissionais com resultado no offline</b> que precisam escalar no digital.</div>
      </div></div>"""
    salvar("2027-01-01_52-semanas", [s1, s2, s3, s4])


# ───────── SÁB 02/01 · post único · PARE · segunda-feira ─────────
def sab_pare():
    oct_ = "clip-path:polygon(29.3% 0,70.7% 0,100% 29.3%,100% 70.7%,70.7% 100%,29.3% 100%,0 70.7%,0 29.3%)"
    s1 = f"""<div class="slide" style="background:{L};color:{P}">
      <div class="abs" style="left:110px;top:70px;width:860px;height:860px;background:{O};{oct_}"></div>
      <div class="abs" style="left:134px;top:94px;width:812px;height:812px;background:{P};{oct_};display:grid;place-items:center">
        <div class="c" style="font-size:400px;color:{L};margin-top:24px">Pare</div></div>
      <div class="abs" style="left:80px;right:80px;bottom:84px"><div class="x" style="font-size:80px">de esperar a <span style="color:{O}">segunda-feira.</span></div>
        <div style="font-size:36px;font-weight:600;margin-top:22px">O cliente que vai te procurar em 2027 já começou a procurar.</div></div></div>"""
    salvar("2027-01-02_pare-segunda", [s1])


# ───────── DOM 03/01 · carrossel · ESTANTE · A Única Coisa ─────────
def dom_estante():
    def lomb(w, cor, borda="", ml=0, txt=""):
        b = f"border:4px solid {borda};" if borda else ""
        dentro = txt or f'<div style="height:16px;border-radius:8px;width:44%;background:{F if cor != F else "#3a3531"}"></div>'
        return f'<div style="width:{w}px;height:112px;background:{cor};{b}border-radius:10px;margin-left:{ml}px;display:flex;align-items:center;padding:0 34px;gap:20px">{dentro}</div>'
    destaque = f'<div class="c" style="font-size:58px;color:{P};white-space:nowrap">A Única Coisa</div><div style="flex:1"></div><div class="lab" style="color:{P};font-size:18px;white-space:nowrap">Gary Keller e Jay Papasan</div>'
    pilha = lomb(700, F, "", 40) + lomb(780, A, "", 0) + lomb(840, L, "", 100, destaque) + lomb(740, O, "", 30) + lomb(820, G, "#3a3531", 70)
    s1 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', 'Resumo de livro · 1 / 3')}
      <div class="abs" style="left:80px;right:80px;top:190px"><div class="x" style="font-size:112px">O livro em<br><span class="lar">3 ideias</span></div></div>
      <div class="abs" style="left:60px;top:540px;display:flex;flex-direction:column;gap:12px">{pilha}</div>
      <div class="abs" style="left:60px;right:60px;top:1168px;height:10px;background:{F};border-radius:5px"></div>
      <div class="abs t" style="left:80px;right:80px;bottom:70px;font-size:34px;color:#cfc8bf">Para começar o ano fazendo menos coisas, e melhor.</div></div>"""
    ideias = ["Pergunte: qual é a única coisa que, feita, deixa todo o resto mais fácil ou desnecessário?", "Efeito dominó: uma peça derruba outra 50% maior. Pequenas vitórias certas puxam as grandes.", "Bloqueie na agenda um horário fixo para essa única coisa, antes de todo o resto."]
    s2 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', 'Resumo de livro · 2 / 3')}
      <div class="abs" style="left:80px;right:80px;top:200px"><div style="display:inline-block">{lomb(900, L, "", 0, destaque)}</div>
      <div style="margin-top:44px">{lista(ideias, L, O, F, 40, 30)}</div>
      <div class="t" style="margin-top:34px;color:#cfc8bf;font-size:34px">No digital, a peça que derruba as outras costuma ser uma só: ser encontrado por quem já procura o que você faz.</div></div></div>"""
    s3 = cta("Dominó", "preto")
    salvar("2027-01-03_a-unica-coisa", [s1, s2, s3])

for f in (seg_revista, ter_expectativa, qua_dossie, qui_ingresso, sex_player, sab_pare, dom_estante):
    f()
print("ok")
