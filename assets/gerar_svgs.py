"""Gera os SVGs animados (chuva estilo Matrix e janela de terminal) do perfil."""
import random
import sys
from html import escape

saida = sys.argv[1]
random.seed(42)

VERDE = "#00FF41"
# Como no filme: katakana de meia largura espelhado, com números e alguns
# símbolos (estes sem espelhar).
KATAKANA = "ｦｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ"
OUTROS = "012345789Z:.\"=*+-<>¦|"


def sorteia():
    if random.random() < 0.82:
        return random.choice(KATAKANA), True
    return random.choice(OUTROS), False


def glifo(cx, y, attrs):
    c, espelhar = sorteia()
    t = f' transform="matrix(-1 0 0 1 {2 * cx} 0)"' if espelhar else ""
    return f'<text x="{cx}" y="{y}" text-anchor="middle"{t} {attrs}>{escape(c)}</text>'


# ---------------------------------------------------------------- chuva
W, H = 900, 240
PASSO = 16
TAM = 16
colunas = []
for i, x in enumerate(range(8, W, PASSO)):
    n = random.randint(8, 16)
    dur = round(random.uniform(4.5, 10.0), 2)
    atraso = round(-random.uniform(0, dur), 2)
    chars = []
    for j in range(n):
        y = j * (TAM + 2)
        if j == n - 1:
            chars.append(glifo(x, y, 'fill="#D7FFD9" class="g"'))
            continue
        op = round(0.12 + 0.75 * (j / (n - 1)), 2)
        base = f'fill="{VERDE}" fill-opacity="{op}"'
        if random.random() < 0.3:
            # caractere que troca de símbolo enquanto cai
            d = round(random.uniform(0.4, 1.6), 2)
            chars.append(glifo(x, y, f'{base} class="f" style="animation-duration:{d}s"'))
            chars.append(glifo(x, y, f'{base} class="f" style="animation-duration:{d}s;animation-delay:-{d / 2}s"'))
        else:
            chars.append(glifo(x, y, base))
    colunas.append(
        f'<g class="c" style="animation-duration:{dur}s;animation-delay:{atraso}s">'
        + "".join(chars) + "</g>"
    )

chuva = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
  text {{ font-family: "MS Gothic","Noto Sans Mono CJK JP","Courier New",monospace; font-size: {TAM}px; }}
  .c {{ animation-name: cair; animation-timing-function: linear; animation-iteration-count: infinite; }}
  @keyframes cair {{ from {{ transform: translateY(-300px); }} to {{ transform: translateY({H + 40}px); }} }}
  .g {{ filter: drop-shadow(0 0 4px {VERDE}); }}
  .t {{ font-family: "Courier New",monospace; fill: {VERDE}; filter: drop-shadow(0 0 6px {VERDE}); }}
  .cur {{ animation: piscar 1s steps(1) infinite; }}
  .f {{ animation: piscar 1s steps(1) infinite; }}
  @keyframes piscar {{ 50% {{ opacity: 0; }} }}
</style>
<rect width="100%" height="100%" fill="#000"/>
{"".join(colunas)}
<rect x="190" y="70" width="520" height="100" fill="#000" opacity="0.85" stroke="{VERDE}" stroke-opacity="0.6"/>
<text class="t" x="450" y="118" text-anchor="middle" font-size="40" font-weight="bold" letter-spacing="6">NADINE BRITO</text>
<text class="t" x="450" y="150" text-anchor="middle" font-size="17">&gt; wake up, nadine...<tspan class="cur">█</tspan></text>
</svg>
'''

# ---------------------------------------------------------------- terminal
linhas = [
    ("p", "whoami"),
    ("o", "Desenvolvedora Full Stack, sistemas internos na indústria"),
    ("o", "(produção, qualidade, logística, engenharia e RH)"),
    ("", ""),
    ("p", "cat certificacoes.txt"),
    ("o", "[✔] CompTIA Security+"),
    ("", ""),
    ("p", "cat foco_atual.txt"),
    ("o", "> IAM: SSO com Keycloak, login Google/Microsoft, controle de acesso"),
    ("o", "> autenticação, autorização, tokens e sessões entre sistemas"),
    ("", ""),
    ("p", "./proxima_missao.sh"),
    ("o", "[*] migrando para Segurança da Informação ... ██████████░░ 83%"),
]
TW = 900
LH = 22
TOPO = 58
TH = TOPO + LH * len(linhas) + 46
els = []
t = 0.3
for i, (tipo, txt) in enumerate(linhas):
    y = TOPO + i * LH
    if tipo == "p":
        conteudo = (f'<tspan fill="#00B32D">nadine@matrix</tspan><tspan fill="#5F7F5F">:</tspan>'
                    f'<tspan fill="#00B32D">~</tspan><tspan fill="#5F7F5F">$ </tspan>'
                    f'<tspan fill="{VERDE}">{escape(txt)}</tspan>')
        t += 0.5
    elif tipo == "o":
        conteudo = f'<tspan fill="#9CFFB0">  {escape(txt)}</tspan>'
        t += 0.25
    else:
        continue
    els.append(f'<text x="24" y="{y}" class="l" style="animation-delay:{t:.2f}s">{conteudo}</text>')
cur_y = TOPO + len(linhas) * LH
t += 0.4
els.append(
    f'<text x="24" y="{cur_y}" class="l" style="animation-delay:{t:.2f}s">'
    f'<tspan fill="#00B32D">nadine@matrix</tspan><tspan fill="#5F7F5F">:</tspan>'
    f'<tspan fill="#00B32D">~</tspan><tspan fill="#5F7F5F">$ </tspan>'
    f'<tspan fill="{VERDE}" class="cur">█</tspan></text>'
)

terminal = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}" viewBox="0 0 {TW} {TH}">
<style>
  text {{ font-family: "Courier New","Consolas",monospace; font-size: 15px; }}
  .l {{ opacity: 0; animation: surgir 0.01s forwards; filter: drop-shadow(0 0 2px #00FF4166); }}
  @keyframes surgir {{ to {{ opacity: 1; }} }}
  .cur {{ animation: piscar 1s steps(1) infinite; }}
  .f {{ animation: piscar 1s steps(1) infinite; }}
  @keyframes piscar {{ 50% {{ opacity: 0; }} }}
</style>
<rect x="1" y="1" width="{TW - 2}" height="{TH - 2}" rx="8" fill="#000" stroke="{VERDE}" stroke-opacity="0.5"/>
<rect x="1" y="1" width="{TW - 2}" height="28" rx="8" fill="#031A08"/>
<rect x="1" y="20" width="{TW - 2}" height="9" fill="#031A08"/>
<circle cx="20" cy="15" r="5" fill="#00FF41" opacity="0.9"/>
<circle cx="38" cy="15" r="5" fill="#00B32D" opacity="0.9"/>
<circle cx="56" cy="15" r="5" fill="#006B1B" opacity="0.9"/>
<text x="{TW // 2}" y="19" text-anchor="middle" fill="#00B32D" font-size="13">nadine@matrix: ~</text>
{"".join(els)}
</svg>
'''

with open(f"{saida}/matrix.svg", "w", encoding="utf-8") as f:
    f.write(chuva)
with open(f"{saida}/terminal.svg", "w", encoding="utf-8") as f:
    f.write(terminal)
print("ok", len(chuva), len(terminal))
