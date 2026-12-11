var ano = document.getElementById('ano');
if (ano) ano.textContent = new Date().getFullYear();

var share = document.getElementById('share');
if (share) share.addEventListener('click', function () {
  var data = { title: 'Desafio ForLife', text: 'Desafio ForLife, 7ª edição. 30 dias para mudar de vida.', url: location.href };
  if (navigator.share) { navigator.share(data).catch(function () {}); }
  else if (navigator.clipboard) { navigator.clipboard.writeText(location.href); share.setAttribute('aria-label', 'Link copiado'); }
});

document.querySelectorAll('.carrossel').forEach(function (c) {
  var tr = c.querySelector('.trilho'), fotos = tr.querySelectorAll('img');
  c.querySelector('.ant').addEventListener('click', function () { tr.scrollBy({ left: -tr.clientWidth * 0.8, behavior: 'smooth' }); });
  c.querySelector('.prox').addEventListener('click', function () { tr.scrollBy({ left: tr.clientWidth * 0.8, behavior: 'smooth' }); });
  var pontos = document.createElement('div'); pontos.className = 'pontos'; pontos.setAttribute('aria-hidden', 'true');
  for (var i = 0; i < fotos.length; i++) pontos.appendChild(document.createElement('span'));
  c.parentNode.insertBefore(pontos, c.nextSibling);
  function atualiza() {
    var max = tr.scrollWidth - tr.clientWidth, n = 0, melhor = 1e9;
    for (var k = 0; k < fotos.length; k++) { var d = Math.abs(fotos[k].offsetLeft - tr.offsetLeft - tr.scrollLeft); if (d < melhor) { melhor = d; n = k; } }
    if (max > 0 && tr.scrollLeft >= max - 4) n = fotos.length - 1;
    for (var j = 0; j < pontos.children.length; j++) pontos.children[j].className = j === n ? 'on' : '';
  }
  tr.addEventListener('scroll', atualiza, { passive: true }); window.addEventListener('resize', atualiza); window.addEventListener('load', atualiza); atualiza();
});
