#!/usr/bin/env python3
"""Semana 14 a 20/12/2026 nos modelos Play em Movimento.
Uso: python3 semana_2026-12-14.py  -> grava carrosseis/<pasta>/slides.html; depois render_post.js."""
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

# ───────── SEG 14/12 · carrossel · DOSSIÊ · Oprah Winfrey ─────────
def seg_dossie():
    def campo(a, b):
        return f'<div style="display:grid;grid-template-columns:150px 1fr;align-items:baseline;padding:16px 0;border-bottom:3px dotted {P}"><span class="lab" style="font-size:20px">{a}</span><span class="c" style="font-size:44px;white-space:nowrap">{b}</span></div>'
    pasta = f'<div class="abs" style="left:50px;top:120px;width:520px;height:90px;background:{P};border-radius:26px 26px 0 0"></div><div class="abs" style="left:50px;right:50px;top:190px;bottom:60px;background:{P};border-radius:0 30px 30px 30px"></div>'
    s1 = f"""<div class="slide" style="background:{L};color:{P}">{pasta}
      <div class="abs lab" style="left:86px;top:146px;font-size:24px;color:{L}">Arquivo · Grandes nomes</div>
      <div class="abs" style="left:100px;top:250px;width:880px;height:760px;background:{O};transform:rotate(-2deg);padding:50px 50px 0">
        <div class="c" style="font-size:150px">Dossiê</div>
        <div style="width:520px;margin-top:20px">{campo('Nome', 'Oprah Winfrey')}{campo('Origem', 'Mississippi')}{campo('Programa', '25 temporadas')}{campo('Arma', 'Ser a dona')}</div>
      </div>
      <div class="abs" style="right:80px;top:300px;width:320px;height:420px;background:{O};padding:16px 16px 60px;transform:rotate(5deg);box-shadow:10px 10px 0 {L}">{foto('oprah-retrato.jpg', 'width:100%;height:100%;object-position:50% 20%')}<div style="font-size:16px;margin-top:10px;color:#5c5650">Foto: artphotolimited.com</div></div>
      <div class="abs" style="right:210px;top:262px;width:44px;height:120px;border:9px solid {L};border-radius:22px;transform:rotate(12deg)"></div>
      <div class="abs c" style="right:100px;top:800px;font-size:76px;color:{L};border:9px solid {L};border-radius:18px;padding:16px 24px 4px;transform:rotate(-9deg);background:{O}">Confidencial</div>
      <div class="abs x" style="left:110px;right:110px;bottom:110px;font-size:64px;color:{O}">Ela não quis só aparecer. <span class="lar">Quis ser a dona.</span></div></div>"""
    cur = ["Em 1986, o programa dela passou a passar no país inteiro. Ficou no ar por 25 temporadas, até 2011.", "Em 1988, a produtora dela, a Harpo, assumiu a propriedade e a produção do programa.", "Foi a primeira mulher a ser dona do próprio talk show.", "Em 2003, entrou na lista de bilionários da Forbes."]
    s2 = f"""<div class="slide" style="background:{L};color:{P}">{pasta}
      <div class="abs lab" style="left:86px;top:146px;font-size:24px;color:{L}">Arquivo · 2 / 4</div>
      <div class="abs" style="left:90px;top:240px;width:900px;height:1000px;background:{O};padding:54px 54px 0">
        <div class="c" style="font-size:120px">4 curiosidades</div>
        <div style="margin-top:20px">{lista(cur, B, P, P, 37, 22)}</div>
        <div style="font-size:22px;color:#5c5650;margin-top:22px">Fontes: Britannica, Black Enterprise e CNN.</div>
      </div></div>"""
    s3 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', 'Arquivo · 3 / 4 · A lição')}
      <div class="abs" style="left:80px;right:80px;top:220px"><div class="c" style="font-size:150px">Quem aparece cresce. <span class="lar">Quem é dono fica.</span></div>
      <div class="t" style="margin-top:40px;color:#cfc8bf;font-size:40px">Rede social muda de regra toda semana. O seu conteúdo, a sua base e o seu público continuam sendo seus.</div>
      <div class="t" style="margin-top:26px;font-size:40px;font-weight:800">Não construa a sua presença só em terreno alugado.</div></div></div>"""
    s4 = cta("Dona", "off", f'<div class="top">{logo("cor-fundo-claro")}<div class="lab" style="opacity:.6">Arquivo · 4 / 4</div></div>', 210, "Salve e mande pra quem depende de uma rede só")
    salvar("2026-12-14_oprah-winfrey", [s1, s2, s3, s4])

# ───────── TER 15/12 · post único · NOTIFICAÇÃO ─────────
def ter_notificacao():
    def notif(titulo, txt, quando, op=1, esc=1):
        return f"""<div style="background:{F};border-radius:34px;padding:30px 34px;display:grid;grid-template-columns:84px 1fr;gap:24px;align-items:center;opacity:{op};transform:scale({esc});transform-origin:top center">
          <div style="width:84px;height:84px;border-radius:22px;background:{L};display:grid;place-items:center">{bar(P, 50, 20)}</div>
          <div><div style="display:flex;justify-content:space-between;font-size:26px;color:{C};font-weight:600"><span>{titulo}</span><span>{quando}</span></div>
          <div style="font-size:35px;font-weight:600;line-height:1.25;margin-top:6px;color:{O}">{txt}</div></div></div>"""
    s1 = f"""<div class="slide" style="background:{G};color:{O}">
      <div class="abs lab" style="left:0;right:0;top:84px;text-align:center;color:{C}">Tela ilustrativa</div>
      <div class="abs c" style="left:0;right:0;top:120px;text-align:center;font-size:330px">22:14</div>
      <div class="abs" style="left:70px;right:70px;top:450px;display:flex;flex-direction:column;gap:18px">
        {notif('Busca', 'Alguém pesquisou o seu nome', 'agora')}
        {notif('Busca', 'Não encontrou nenhum vídeo seu', 'agora', .75, .95)}
        {notif('Mensagem', 'Pediu orçamento para o concorrente', '3 min', .45, .9)}
      </div>
      <div class="abs" style="left:80px;right:80px;bottom:84px"><div class="x" style="font-size:84px">Essa notificação <span class="lar">nunca chega.</span></div></div></div>"""
    salvar("2026-12-15_notificacao-busca", [s1])

# ───────── QUA 16/12 · carrossel · ESTANTE · As Armas da Persuasão ─────────
def qua_estante():
    def lomb(w, cor, borda="", ml=0, txt=""):
        b = f"border:4px solid {borda};" if borda else ""
        dentro = txt or f'<div style="height:16px;border-radius:8px;width:44%;background:{F if cor != F else "#3a3531"}"></div>'
        return f'<div style="width:{w}px;height:112px;background:{cor};{b}border-radius:10px;margin-left:{ml}px;display:flex;align-items:center;padding:0 34px;gap:20px">{dentro}</div>'
    destaque = f'<div class="c" style="font-size:54px;color:{P};white-space:nowrap">As Armas da Persuasão</div><div style="flex:1"></div><div class="lab" style="color:{P};font-size:19px;white-space:nowrap">Robert Cialdini</div>'
    pilha = lomb(700, F, "", 40) + lomb(780, A, "", 0) + lomb(840, L, "", 100, destaque) + lomb(740, O, "", 30) + lomb(820, G, "#3a3531", 70)
    s1 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', 'Resumo de livro · 1 / 4')}
      <div class="abs" style="left:80px;right:80px;top:190px"><div class="x" style="font-size:104px">Por que o cliente <span class="lar">diz sim?</span></div></div>
      <div class="abs" style="left:60px;top:540px;display:flex;flex-direction:column;gap:12px">{pilha}</div>
      <div class="abs" style="left:60px;right:60px;top:1168px;height:10px;background:{F};border-radius:5px"></div>
      <div class="abs t" style="left:80px;right:80px;bottom:70px;font-size:34px;color:#cfc8bf">Um livro de 1984 que explica a internet de hoje.</div></div>"""
    ideias = ["Prova social: a gente confia no que outras pessoas já aprovaram", "Autoridade: a gente segue quem mostra que entende do assunto", "Afinidade: a gente compra de quem conhece e gosta"]
    s2 = f"""<div class="slide" style="background:{P};color:{O}">{topo('cor-fundo-escuro', 'Resumo de livro · 2 / 4')}
      <div class="abs" style="left:80px;right:80px;top:200px"><div style="display:inline-block">{lomb(900, L, "", 0, destaque)}</div>
      <div class="x" style="font-size:52px;margin-top:40px">3 dos princípios do livro</div>
      <div style="margin-top:26px">{lista(ideias, L, O, F, 40, 30)}</div>
      <div style="font-size:24px;color:{C};margin-top:26px">Fontes: Freakonomics Radio e Wikipédia.</div></div></div>"""
    s3 = f"""<div class="slide" style="background:{L};color:{P}">{topo('mono-preto', 'Resumo de livro · 3 / 4 · Na prática', P)}
      <div class="abs" style="left:80px;right:80px;top:220px"><div class="c" style="font-size:156px">Vídeo junta os três <span style="color:{O}">numa coisa só.</span></div>
      <div class="t" style="margin-top:44px;font-size:42px;font-weight:600;max-width:900px">Mostra cliente satisfeito, mostra que você entende do assunto e deixa o público te conhecer antes da primeira conversa.</div></div></div>"""
    s4 = cta("Influência", "preto", f'<div class="top">{logo("cor-fundo-escuro")}<div class="lab" style="color:{C}">Resumo de livro · 4 / 4</div></div>', 210, "Salve e mande pra quem vende sem mostrar")
    salvar("2026-12-16_armas-persuasao", [s1, s2, s3, s4])

# ───────── QUI 17/12 · post único · CHECKLIST · antes de 2027 ─────────
def qui_checklist():
    itens = ["Pesquisei o meu nome no Google", "Tenho vídeo mostrando o meu trabalho", "O cliente sabe o próximo passo", "Atualizei o meu perfil este ano", "Sei de onde vem cada cliente"]
    def caixa(on=False, t=62):
        dentro = f'<div class="abs" style="left:8px;top:{t*0.28}px;transform:rotate(-38deg)">{bar(L, t*1.25, t*0.4)}</div>' if on else ""
        return f'<div style="width:{t}px;height:{t}px;border:6px solid {P};border-radius:12px;position:relative;flex:none">{dentro}</div>'
    clip = f'<div class="abs" style="left:50%;top:-46px;margin-left:-150px;width:300px;height:110px;background:{P};border-radius:22px"></div><div class="abs" style="left:50%;top:-70px;margin-left:-50px;width:100px;height:70px;border:16px solid {P};border-bottom:0;border-radius:40px 40px 0 0"></div>'
    linhas = "".join(f'<div style="display:flex;gap:26px;align-items:center;padding:26px 0;border-top:3px solid {A}">{caixa(False, 62)}<div style="font-size:42px;font-weight:700;line-height:1.2">{s}</div></div>' for s in itens)
    s1 = f"""<div class="slide" style="background:{L};color:{P}">
      <div class="abs" style="left:90px;top:120px;width:900px;height:1060px;background:{O};border-radius:26px;transform:rotate(-2deg);padding:96px 60px 0">{clip}
        <div class="c" style="font-size:150px">Antes de 2027</div>
        <div class="lab" style="color:{B};margin-top:8px;font-size:26px">Marque o que você já fez</div>
        <div style="margin-top:20px;border-bottom:3px solid {A}">{linhas}</div></div>
      <div class="abs" style="left:80px;right:80px;bottom:60px;display:flex;justify-content:space-between;align-items:center">{logo('mono-preto')}<div style="display:flex;align-items:center;gap:18px"><div class="lab">Quantos você marcou?</div>{bar(P, 110, 30)}</div></div></div>"""
    salvar("2026-12-17_checklist-2027", [s1])

# ───────── SEX 18/12 · carrossel · REVISTA · Geraldo Rufino ─────────
def sex_revista():
    def topo3(i, lg="cor-fundo-claro", cor=P): return f'<div class="top">{logo(lg)}<div class="lab" style="color:{cor};opacity:.7">Matéria de capa · {i} / 4</div></div>'
    s1 = f"""<div class="slide" style="background:{O};color:{P}">
      <div class="abs" style="left:0;right:0;top:250px;bottom:0">{foto('rufino-retrato.jpg', 'width:100%;height:100%;object-position:62% 15%')}</div>
      <div class="abs c" style="left:0;right:0;top:26px;text-align:center;font-size:330px;color:{P};line-height:.8">Euforia</div>
      <div class="abs" style="left:60px;right:60px;top:292px;display:flex;justify-content:space-between"><div class="lab" style="background:{O};padding:8px 12px 6px">Edição · Grandes nomes</div><div class="lab" style="background:{L};color:{P};padding:8px 12px 6px">Brasil</div></div>
      <div class="abs" style="left:0;right:0;bottom:0;background:{O};padding:44px 60px 56px">
        <div class="x" style="font-size:66px">Faliu seis vezes. <span style="color:{B}">Contou todas.</span></div>
        <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:22px"><div style="font-size:30px;color:#3a3531;font-weight:600">Geraldo Rufino, fundador da JR Diesel</div><div style="width:150px;height:54px;background:{P};padding:6px;flex:none"><div style="height:100%;background:repeating-linear-gradient(90deg,{O} 0 6px,transparent 6px 10px,{O} 10px 20px,transparent 20px 26px,{O} 26px 30px,transparent 30px 40px)"></div></div></div>
      </div>
      {credito('investidorsardinha.r7.com', P, 'right:20px;top:360px')}</div>"""
    fatos = ["Começou a trabalhar aos 8 anos, ensacando carvão", "Depois, catou latinhas num lixão", "Fundou a JR Diesel, uma das maiores empresas de reciclagem de caminhões da América Latina", "Diz ter quebrado seis vezes antes de dar certo"]
    s2 = f"""<div class="slide" style="background:{O};color:{P}">{topo3(2)}
      <div class="abs" style="left:80px;right:80px;top:200px"><div class="c" style="font-size:140px">Do lixão <span style="color:{B}">à empresa.</span></div>
      <div style="margin-top:36px">{lista(fatos, B, P, A, 39, 24)}</div>
      <div style="font-size:24px;color:#5c5650;margin-top:24px">Fontes: InfoMoney, Correio Braziliense e Forbes Brasil.</div></div></div>"""
    s3 = f"""<div class="slide" style="background:{P};color:{O}">{topo3(3, 'cor-fundo-escuro', O)}
      <div class="abs" style="left:80px;right:80px;top:220px"><div class="lab" style="color:{L}">A lição para o seu negócio</div>
      <div class="c" style="font-size:150px;margin-top:30px">A história dele <span class="lar">virou palco.</span></div>
      <div class="t" style="margin-top:40px;font-size:40px;font-weight:600;max-width:900px;color:#cfc8bf">Escreveu o livro O Catador de Sonhos, subiu no palco do TEDx e, só em 2019, fez 300 palestras. O caminho, contado com verdade, abriu mais portas que qualquer anúncio.</div>
      <div style="font-size:22px;color:{C};margin-top:20px">Fontes: Editora Gente, TED e Forbes Brasil.</div></div></div>"""
    s4 = cta("Sonho", "laranja", topo3(4, 'mono-preto'), 210, "Salve e mande pra quem tem vergonha da própria história")
    salvar("2026-12-18_geraldo-rufino", [s1, s2, s3, s4])

# ───────── SÁB 19/12 · post único · REC (meme) ─────────
def sab_rec():
    grade = f'<div class="abs" style="left:33.33%;top:60px;bottom:60px;width:2px;background:{F}"></div><div class="abs" style="left:66.66%;top:60px;bottom:60px;width:2px;background:{F}"></div><div class="abs" style="top:33.33%;left:60px;right:60px;height:2px;background:{F}"></div><div class="abs" style="top:66.66%;left:60px;right:60px;height:2px;background:{F}"></div>'
    s1 = f"""<div class="slide" style="background:{P};color:{O}">{grade}{cantos(O)}
      <div class="abs" style="left:110px;top:100px;display:flex;align-items:center;gap:16px"><div style="width:30px;height:30px;border-radius:50%;background:{L}"></div><div class="c" style="font-size:56px;color:{L}">Rec</div><div class="c" style="font-size:56px;margin-left:14px">03:12:47</div></div>
      <div class="abs lab" style="right:110px;top:116px;color:{C}">Tomada 47</div>
      <div class="abs" style="left:110px;right:110px;top:260px"><div class="x" style="font-size:80px">Gravando há<br><span class="lar">3 horas.</span></div>
        <div class="x" style="font-size:80px;margin-top:40px">Vídeo final:<br><span class="lar">40 segundos.</span></div></div>
      <div class="abs" style="left:110px;right:110px;bottom:230px;font-size:42px;font-weight:700;line-height:1.25">Sem roteiro, sem equipe,<br>e ainda falta editar.</div>
      <div class="abs" style="left:110px;right:110px;bottom:104px;display:flex;justify-content:space-between;align-items:center"><div class="lab" style="background:{O};color:{P};padding:10px 14px 8px">Quem nunca?</div>{logo('cor-fundo-escuro', 36)}</div></div>"""
    salvar("2026-12-19_gravando-3-horas", [s1])

# ───────── DOM 20/12 · carrossel · ENSAIO · sobre contar a própria história ─────────
def dom_ensaio():
    tit = "font-family:Archivo;font-weight:700;font-stretch:100%;letter-spacing:-.025em;line-height:.98"
    def cab(n):
        return f'<div class="abs" style="left:110px;right:110px;top:90px;display:flex;justify-content:space-between;align-items:center"><div style="display:flex;align-items:center;gap:16px">{bar(L, 60, 18)}<div class="lab">Ensaio</div></div><div class="lab" style="opacity:.6">{n}</div></div><div class="abs" style="left:110px;right:110px;bottom:84px;display:flex;justify-content:space-between;align-items:center">{logo("cor-fundo-claro", 36)}<div style="font-size:24px;font-style:italic;color:#5c5650">leitura de um minuto</div></div>'
    s1 = f"""<div class="slide" style="background:{O};color:{P}">{cab('I')}
      <div class="abs" style="left:110px;right:110px;top:250px"><div style="{tit};font-size:140px">Sobre contar<br>a sua história</div>
        <div style="width:120px;height:6px;background:{P};margin:54px 0 44px"></div>
        <div style="font-size:46px;line-height:1.42;font-weight:500"><span class="x" style="float:left;font-size:176px;line-height:.78;color:{L};padding:10px 18px 0 0">T</span>odo empresário tem uma história que o cliente nunca ouviu. O primeiro cliente, o ano difícil, a decisão que mudou tudo.</div></div></div>"""
    s2 = f"""<div class="slide" style="background:{O};color:{P}">{cab('II')}
      <div class="abs" style="left:110px;right:110px;top:230px">
        <div style="font-size:46px;line-height:1.42;font-weight:500">A gente guarda essas histórias porque acha que não interessam a ninguém. Mas são elas que fazem um desconhecido virar alguém de confiança.</div>
        <div style="border-left:10px solid {L};padding-left:36px;margin-top:64px"><div style="{tit};font-size:88px">Preço se compara. História, não.</div></div>
        <div style="font-size:40px;line-height:1.42;font-weight:500;margin-top:60px;color:#3a3531">Quem conhece o seu caminho entende o seu valor antes de perguntar quanto custa.</div></div></div>"""
    s3 = cta("História", "off", cab('III'), 230)
    salvar("2026-12-20_ensaio-historia", [s1, s2, s3])

for f in (seg_dossie, ter_notificacao, qua_estante, qui_checklist, sex_revista, sab_rec, dom_ensaio):
    f()
print("ok")
