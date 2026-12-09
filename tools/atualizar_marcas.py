"""Preenche a grade de marcas das duas páginas a partir de assets/marcas/cor.
Rode de novo sempre que trocar ou incluir logos:  python tools/atualizar_marcas.py
Marcas em EXCLUIR ficam de fora (baixa qualidade ou não devem aparecer)."""
import os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA = os.path.join(RAIZ, 'assets', 'marcas', 'cor')

# aguardando logo melhor, ou local/organizador que não é patrocinador
EXCLUIR = {
    'leaf-salads', 'emape', 'iguatemi-bosque', 'ts-health-center', 'francis', 'papel-center', 'reebok',
    'harrisia', 'tfa-assessoria', 'jungle', 'emporio-do-boi', 'campo-ouro-verde', 'lote-vendas', 'dabelle',
    'cactus-sports-park', 'ceara-vaa',
}

def nome_legivel(slug):
    return slug.replace('-', ' ').title()

def bloco(prefixo):
    itens = []
    for f in sorted(os.listdir(PASTA)):
        slug, ext = os.path.splitext(f)
        if ext != '.png' or slug in EXCLUIR:
            continue
        itens.append(f'      <div><img src="{prefixo}assets/marcas/cor/{f}" alt="{nome_legivel(slug)}" loading="lazy"></div>')
    return '\n'.join(itens)

for caminho, prefixo in (('index.html', ''), (os.path.join('patrocinio', 'index.html'), '../')):
    p = os.path.join(RAIZ, caminho)
    s = open(p, encoding='utf-8').read()
    novo = re.sub(r'<!--MARCAS-->.*?<!--/MARCAS-->', '<!--MARCAS-->\n' + bloco(prefixo) + '\n<!--/MARCAS-->', s, flags=re.S)
    open(p, 'w', encoding='utf-8').write(novo)
    print(caminho, novo.count('assets/marcas/cor/'), 'marcas')
