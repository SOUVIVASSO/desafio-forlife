"""Preenche as faixas de marcas (que correm) das duas páginas a partir de assets/marcas/cor.
Rode de novo sempre que trocar ou incluir logos:  python tools/atualizar_marcas.py
Marcas em EXCLUIR ficam de fora (baixa qualidade ou não devem aparecer)."""
import os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA = os.path.join(RAIZ, 'assets', 'marcas', 'verde')

# aguardando logo melhor, ou local/organizador que não é patrocinador
EXCLUIR = {
    'leaf-salads', 'emape', 'iguatemi-bosque', 'ts-health-center', 'francis', 'papel-center', 'reebok',
    'harrisia', 'tfa-assessoria', 'jungle', 'emporio-do-boi', 'campo-ouro-verde', 'lote-vendas', 'dabelle',
    'cactus-sports-park', 'ceara-vaa',
}

def nome_legivel(slug):
    return slug.replace('-', ' ').title()

def lista():
    return [f for f in sorted(os.listdir(PASTA)) if f.endswith('.png') and os.path.splitext(f)[0] not in EXCLUIR]

def faixa(arquivos, prefixo, sentido):
    def itens(oculto):
        out = []
        for f in arquivos:
            slug = os.path.splitext(f)[0]
            if oculto:
                out.append(f'<span aria-hidden="true"><img src="{prefixo}assets/marcas/verde/{f}" alt="" loading="lazy"></span>')
            else:
                out.append(f'<span title="{nome_legivel(slug)}"><img src="{prefixo}assets/marcas/verde/{f}" alt="{nome_legivel(slug)}" loading="lazy"></span>')
        return ''.join(out)
    return f'  <div class="marquee-row {sentido}"><div class="marquee-track">{itens(False)}{itens(True)}</div></div>'

def bloco(prefixo):
    a = lista()
    m = (len(a) + 1) // 2
    return faixa(a[:m], prefixo, 'left') + '\n' + faixa(a[m:], prefixo, 'right')

for caminho, prefixo in (('index.html', ''), (os.path.join('patrocinio', 'index.html'), '../')):
    p = os.path.join(RAIZ, caminho)
    s = open(p, encoding='utf-8').read()
    novo = re.sub(r'<!--MARCAS-->.*?<!--/MARCAS-->', lambda _: '<!--MARCAS-->\n' + bloco(prefixo) + '\n<!--/MARCAS-->', s, flags=re.S)
    open(p, 'w', encoding='utf-8').write(novo)
    print(caminho, len(lista()), 'marcas')
