#!/usr/bin/env python3
"""Semana 1 a 6/12/2026 nos modelos Play em Movimento.
Uso: python3 semana_2026-12-01.py  -> grava carrosseis/<pasta>/slides.html; depois render_post.js."""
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
def ter_dossie():
    def campo(a, b):
        return f'<div style="display:grid;grid-template-columns:150px 1fr;align-items:baseline;padding:16px 0;border-bottom:3px dotted {P}"><span class="lab" style="font-size:20px">{a}</span><span class="c" style="font-size:44px;white-space:nowrap">{b}</span></div>'
    pasta = f'<div class="abs" style="left:50px;top:120px;width:520px;height:90px;background:{P};border-radius:26px 26px 0 0"></div><div class="abs" style="left:50px;right:50px;top:190px;bottom:60px;background:{P};border-radius:0 30px 30px 30px"></div>'
    s1 = f"""<div class="slide" style="background:{L};color:{P}">{pasta}
      <div class="abs lab" style="left:86px;top:146px;font-size:24px;color:{L}">Arquivo · Grandes nomes</div>
      <div class="abs" style="left:100px;top:250px;width:880px;height:760px;background:{O};transform:rotate(2deg);padding:50px 50px 0">
        <div class="c" style="font-size:150px">Dossiê</div>
        <div style="width:520px;margin-top:20px">{campo('Nome', 'Richard Branson')}{campo('Origem', 'Londres')}{campo('Empresa', 'Grupo Virgin')}{campo('Arma', 'Ele mesmo')}</div>
      </div>
      <div class="abs" style="right:80px;top:300px;width:320px;height:420px;background:{O};padding:16px 16px 60px;transform:rotate(-5deg);box-shadow:10px 10px 0 {P}">{foto('branson-retrato.jpg', 'width:100%;height:100%;object-position:50% 20%')}<div style="font-size:16px;margin-top:10px;color:#5c5650">Foto: en.wikipedia.org</div></div>
      <div class="abs" style="right:360px;top:262px;width:44px;height:120px;border:9px solid {P};border-radius:22px;transform:rotate(-10deg)"></div>
      <div class="abs c" style="right:100px;top:800px;font-size:76px;color:{L};border:9px solid {L};border-radius:18px;padding:16px 24px 4px;transform:rotate(-9deg);background:{O}">Confidencial</div>
      <div class="abs x" style="left:110px;right:110px;bottom:110px;font-size:64px;color:{O}">O empresário que virou a <span class="lar">própria propaganda</span></div></div>"""
    cur = ["Aos 16 anos, largou a escola para lançar uma revista, a Student.", "Em 1996, apresentou a Virgin Brides vestido de noiva.", "Em 1998, entrou de tanque na Times Square para lançar a Virgin Cola nos Estados Unidos.", "A Virgin Cola saiu do mercado anos depois. O nome Virgin, não."]
    s2 = f"""<div class="slide" style="background:{L};color:{P}">{pasta}
      <div class="abs lab" style="left:86px;top:146px;font-size:24px;color:{L}">Arquivo · 2 / 4</div>
      <div class="abs" style="left:90px;top:240px;width:900px;height:1000px;background:{O};padding:54px 54px 0">
        <div class="c" style="font-size:120px">4 curiosidades</div>
        <div style="margin-top:20px">{lista(cur, B, P, P, 38, 24)}</div>
        <div style="font-size:22px;color:#5c5650;margin-top:22px">Fontes: The Irish Times, CNN Money, Adweek e Wikipédia.</div>
      </div></div>"""
    s3 = f"""<div class="slide" style="background:{P};color:{O}">
      <div class="abs" style="right:0;top:0;width:470px;height:1350px">{foto('branson-tanque.jpg', 'width:100%;height:100%;object-position:50% 30%')}</div>
      <div class="abs" style="right:470px;top:0;width:120px;height:1350px;background:linear-gradient(90deg,{P},transparent);transform:translateX(120px)"></div>
      {credito('virgin.com', '#cfc8bf', 'right:20px;top:120px')}
      <div class="abs lab" style="left:80px;top:80px;color:{C}">Arquivo · 3 / 4 · A lição</div>
      <div class="abs" style="left:80px;width:560px;top:220px"><div class="c" style="font-size:140px">Não pagou para aparecer. <span class="lar">Virou notícia.</span></div>
      <div class="t" style="margin-top:36px;color:#cfc8bf;font-size:38px">A marca Virgin ficou conhecida porque o dono estava na frente dela.</div>
      <div class="t" style="margin-top:26px;font-size:38px;font-weight:800">Você não precisa de um tanque. Precisa ter coragem de aparecer.</div></div></div>"""
    s4 = cta("Tanque", "laranja", f'<div class="top">{logo("mono-preto")}<div class="lab" style="opacity:.7">Arquivo · 4 / 4</div></div>', 210, "Salve e mande pra quem tem medo de aparecer")
    salvar("2026-12-01_richard-branson", [s1, s2, s3, s4])

# ───────── QUA 2/12 · post único · KIT ─────────
def qua_kit():
    def caixa(icone, leg):
        return f'<div style="border:6px solid {P};border-radius:26px;background:{O};color:{P};padding:26px;display:flex;flex-direction:column;justify-content:space-between;height:400px"><div style="flex:1;display:grid;place-items:center">{icone}</div><div class="c" style="font-size:58px;line-height:.9;text-align:center">{leg}</div></div>'
    folder = f'<div style="width:210px;height:270px;border:6px solid {P};border-radius:10px;padding:20px;transform:rotate(-5deg);background:{O}"><div style="height:60px;background:{L};border-radius:6px"></div>{"".join(f"<div style=height:12px;width:{w}%;background:{A};border-radius:6px;margin-top:16px></div>" for w in (90, 70, 85, 60))}</div>'
    zap = f'<div style="display:flex;flex-direction:column;gap:12px;align-items:flex-start"><div style="background:{A};border-radius:22px 22px 22px 4px;padding:16px 24px;font-size:30px;font-weight:700">Quanto custa?</div><div style="background:{L};border-radius:22px 22px 4px 22px;padding:16px 24px;font-size:30px;font-weight:700;align-self:flex-end">Me chama no privado</div></div>'
    story = f'<div style="display:flex;gap:16px">{"".join(f'<div style="width:84px;height:84px;border-radius:50%;border:6px solid '+c+'"></div>' for c in (A, A, A))}</div>'
    placa = f'<div style="width:300px;height:130px;border:6px solid {P};border-radius:12px;display:grid;place-items:center"><div class="c" style="font-size:44px;margin-top:8px">Desde 1998</div></div>'
    s1 = f"""<div class="slide" style="background:{O};color:{P}">
      <div class="abs" style="left:70px;right:70px;top:66px;display:flex;justify-content:space-between;align-items:center">{logo('cor-fundo-claro', 40)}<div class="lab" style="opacity:.6">Meme</div></div>
      <div class="abs" style="left:70px;right:70px;top:150px"><div class="c" style="font-size:112px;line-height:.88;white-space:nowrap">Kit do empresário<br><span style="color:{B}">que ninguém acha</span></div></div>
      <div class="abs" style="left:70px;right:70px;top:440px;display:grid;grid-template-columns:1fr 1fr;gap:20px">
        {caixa(folder, 'Folder de 2019')}{caixa(zap, 'Preço no privado')}{caixa(story, 'Story de bom dia')}{caixa(placa, 'Fachada antiga')}</div>
      <div class="abs" style="left:70px;right:70px;bottom:50px;font-size:34px;font-weight:700;color:#3a3531">Bom no que faz. Difícil de encontrar.</div></div>"""
    salvar("2026-12-02_kit-empresario", [s1])

# ───────── QUI 3/12 · carrossel · FIGURINHA · Flávio Augusto ─────────
def qui_figurinha():
    def stat(a, b):
        return f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:13px 0;border-top:3px solid {P}"><span class="lab" style="font-size:19px">{a}</span><span class="c" style="font-size:50px;text-align:right">{b}</span></div>'
    s1 = f"""<div class="slide" style="background:{P};color:{O}">
      <div class="abs" style="left:120px;top:70px;width:840px;height:1130px;background:{O};color:{P};border:10px solid {L};border-radius:44px;transform:rotate(3deg);padding:34px 40px 0;box-shadow:-22px 22px 0 {L}">
        <div style="display:flex;justify-content:space-between;align-items:center"><div class="lab">Coleção · Grandes nomes</div><div class="c" style="font-size:64px;background:{L};color:{P};padding:10px 18px 2px;border-radius:14px">Brilhante</div></div>
        <div style="margin-top:22px;height:520px;border-radius:24px;overflow:hidden;border:6px solid {P};position:relative">{foto('flavio-retrato.jpg', 'width:100%;height:100%;object-position:50% 20%')}
          <div class="abs" style="left:0;bottom:0;background:{L};padding:12px 22px 4px;border-radius:0 20px 0 0;border-top:6px solid {P};border-right:6px solid {P}"><div class="c" style="font-size:96px">Flávio Augusto</div></div></div>
        <div style="margin-top:20px;border-bottom:3px solid {P}">{stat('Fundou', 'Wise Up, em 1995')}{stat('Vendeu por', 'R$ 877 milhões')}{stat('Recomprou', 'Em 2015')}{stat('Comprou', 'Orlando City')}</div>
        <div style="font-size:17px;margin-top:10px;color:#5c5650">Foto: forbes.com.br</div>
      </div>
      <div class="abs" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:center">{logo('cor-fundo-escuro')}<div style="display:flex;align-items:center;gap:18px"><div class="lab" style="color:{C}">Vire a figurinha</div>{bar(L, 110, 30)}</div></div></div>"""
    fatos = ["Abriu a primeira escola da Wise Up em 1995, com dinheiro do cheque especial", "Vendeu a empresa para a Abril Educação em 2013, por R$ 877 milhões", "No mesmo ano, comprou o Orlando City, clube de futebol dos Estados Unidos", "Em 2015, recomprou a Wise Up por menos da metade do valor da venda"]
    s2 = f"""<div class="slide" style="background:{P};color:{O}">
      <div class="abs" style="left:70px;top:80px;width:940px;height:1190px;background:{O};color:{P};border:10px solid {L};border-radius:44px;padding:54px 54px 0;box-shadow:-18px 18px 0 {L}">
        <div class="lab" style="color:{B}">Verso · 2 / 4 · A trajetória</div>
        <div class="x" style="font-size:66px;margin-top:22px">Do cheque especial a <span style="color:{B}">dono de clube.</span></div>
        <div style="margin-top:30px">{lista(fatos, B, P, A, 38, 24)}</div>
        <div style="font-size:22px;color:#5c5650;margin-top:22px">Fontes: Gazeta do Povo, InfoMoney e Brazil Journal.</div>
      </div></div>"""
    s3 = f"""<div class="slide" style="background:{L};color:{P}">
      <div class="abs" style="left:0;top:0;width:1080px;height:640px">{foto('flavio-2.jpg', 'width:100%;height:100%;object-position:50% 25%')}</div>
      <div class="abs" style="left:0;right:0;top:560px;height:80px;background:linear-gradient(180deg,transparent,{L})"></div>
      {credito('flj.com.br', '#cfc8bf', 'right:20px;top:120px')}
      <div class="abs lab" style="left:80px;top:72px;background:{P};color:{L};padding:8px 12px 6px">3 / 4 · A jogada dele</div>
      <div class="abs" style="left:80px;right:80px;top:680px"><div class="c" style="font-size:136px">Podia sumir. <span style="color:{O}">Escolheu postar.</span></div>
      <div class="t" style="margin-top:30px;max-width:900px;font-weight:600">Em 2011, criou a página Geração de Valor. Sete anos depois, passava de 3 milhões de seguidores. O livro de 2014 vendeu mais de 100 mil exemplares no primeiro ano.</div>
      <div style="font-size:22px;margin-top:18px;color:#3a3531">Fontes: Investidor10 e HeroSpark.</div></div></div>"""
    s4 = cta("Valor", "preto", f'<div class="top">{logo("cor-fundo-escuro")}<div class="lab" style="color:{C}">4 / 4</div></div>', 210, "Salve e mande pra quem acha que já é tarde para começar")
    salvar("2026-12-03_flavio-augusto", [s1, s2, s3, s4])

# ───────── SEX 4/12 · post único · HOLOFOTE ─────────
def sex_holofote():
    s1 = f"""<div class="slide" style="background:{G};color:{O}">{topo('cor-fundo-escuro', 'Insight')}
      <div class="abs" style="left:-60px;top:170px;width:1200px;height:1200px;border-radius:50%;background:{O}"></div>
      <div class="abs" style="left:120px;right:120px;top:420px;color:{P};text-align:center"><div class="lab" style="font-size:26px;color:{B}">Anota essa</div>
        <div class="x" style="font-size:96px;margin-top:30px">Quem te vê toda semana já confia antes de te conhecer.</div>
        <div style="font-size:38px;font-weight:600;margin-top:34px;color:#3a3531">A primeira reunião fica mais curta.</div></div>
      <div class="abs" style="left:0;right:0;bottom:90px;display:flex;justify-content:center">{bar(L, 130, 36)}</div></div>"""
    salvar("2026-12-04_confia-antes", [s1])

# ───────── SÁB 5/12 · carrossel · REVISTA · Luiza Trajano ─────────
def sab_revista():
    def topo3(i, lg="cor-fundo-claro", cor=P): return f'<div class="top">{logo(lg)}<div class="lab" style="color:{cor};opacity:.7">Matéria de capa · {i} / 4</div></div>'
    s1 = f"""<div class="slide" style="background:{O};color:{P}">
      <div class="abs" style="left:0;right:0;top:250px;bottom:0">{foto('luiza-retrato.jpg', 'width:100%;height:100%;object-position:50% 18%')}</div>
      <div class="abs c" style="left:0;right:0;top:26px;text-align:center;font-size:330px;color:{P};line-height:.8">Euforia</div>
      <div class="abs" style="left:60px;right:60px;top:292px;display:flex;justify-content:space-between"><div class="lab" style="background:{O};padding:8px 12px 6px">Edição · Grandes nomes</div><div class="lab" style="background:{L};color:{P};padding:8px 12px 6px">Varejo</div></div>
      <div class="abs" style="left:0;right:0;bottom:0;background:{O};padding:44px 60px 56px">
        <div class="x" style="font-size:70px">Ela deu um rosto <span style="color:{B}">para a loja.</span></div>
        <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:22px"><div style="font-size:30px;color:#3a3531;font-weight:600">Luiza Helena Trajano, do Magazine Luiza</div><div style="width:150px;height:54px;background:{P};padding:6px;flex:none"><div style="height:100%;background:repeating-linear-gradient(90deg,{O} 0 6px,transparent 6px 10px,{O} 10px 20px,transparent 20px 26px,{O} 26px 30px,transparent 30px 40px)"></div></div></div>
      </div>
      {credito('tratabrasil.org.br', P, 'right:20px;top:360px')}</div>"""
    fatos = ["Começou a trabalhar na loja da família ainda adolescente", "Assumiu o comando do Magazine Luiza em 1991", "Em 2003, a loja online ganhou uma voz: a Lu", "Em 2022, a Lu foi apontada como a influenciadora virtual mais seguida do mundo"]
    s2 = f"""<div class="slide" style="background:{O};color:{P}">{topo3(2)}
      <div class="abs" style="left:80px;right:80px;top:200px"><div class="c" style="font-size:140px">Loja grande. <span style="color:{B}">Conversa de perto.</span></div>
      <div style="margin-top:36px">{lista(fatos, B, P, A, 40, 24)}</div>
      <div style="font-size:24px;color:#5c5650;margin-top:24px">Fontes: InfoMoney, Diario de Pernambuco, Forbes Brasil e Mercado & Consumo.</div></div></div>"""
    s3 = f"""<div class="slide" style="background:{P};color:{O}">{topo3(3, 'cor-fundo-escuro', O)}
      <div class="abs" style="left:80px;right:80px;top:220px"><div class="lab" style="color:{L}">A lição para o seu negócio</div>
      <div class="c" style="font-size:166px;margin-top:30px">Até a loja online <span class="lar">precisou de um rosto.</span></div>
      <div class="t" style="margin-top:44px;font-size:42px;font-weight:600;max-width:880px;color:#cfc8bf">Cliente confia em gente. Se uma das maiores varejistas do país entendeu isso, o seu negócio também pode aparecer.</div></div></div>"""
    s4 = cta("Gente", "off", topo3(4), 210, "Salve e mande pra quem ainda se esconde atrás da marca")
    salvar("2026-12-05_luiza-trajano", [s1, s2, s3, s4])

# ───────── DOM 6/12 · post único · DICIONÁRIO ─────────
def dom_dicionario():
    aba = f'<div class="abs c" style="right:0;top:250px;width:92px;height:150px;background:{L};color:{P};border-radius:18px 0 0 18px;font-size:110px;display:grid;place-items:center;padding-top:14px">R</div>'
    verb = "font-family:Archivo;font-weight:800;font-stretch:100%;letter-spacing:-.02em;line-height:.92"
    s1 = f"""<div class="slide" style="background:{O};color:{P}">{aba}
      <div class="top">{logo('cor-fundo-claro')}<div class="lab" style="opacity:.6;margin-right:60px">Dicionário</div></div>
      <div class="abs" style="left:80px;right:110px;top:230px">
        <div style="{verb};font-size:176px">re·fe·rên·<br>cia</div>
        <div style="font-size:34px;font-style:italic;color:{B};margin-top:26px;font-weight:600">substantivo feminino</div>
        <div style="border-top:4px solid {P};margin-top:30px;padding-top:30px;display:grid;grid-template-columns:60px 1fr;gap:14px 8px;font-size:48px;line-height:1.25;font-weight:500">
          <b>1.</b><div>Quem o cliente lembra primeiro quando precisa do assunto.</div>
          <b>2.</b><div>Não nasce de um post viral. <b>Nasce de aparecer toda semana.</b></div></div>
        <div style="margin-top:44px;font-size:42px;font-weight:600;display:flex;align-items:center;gap:14px;flex-wrap:wrap"><span style="font-style:italic;color:{B}">Não confundir com</span>
          <span style="position:relative;font-weight:800">famoso<span class="abs" style="left:-10px;right:-10px;top:50%;margin-top:-2px">{bar(L, '100%', 9, 'width:100%')}</span></span></div>
      </div></div>"""
    salvar("2026-12-06_referencia-dicionario", [s1])

for f in (ter_dossie, qua_kit, qui_figurinha, sex_holofote, sab_revista, dom_dicionario):
    f()
print("ok")
