var ano = document.getElementById('ano');
if (ano) ano.textContent = new Date().getFullYear();

var share = document.getElementById('share');
if (share) share.addEventListener('click', function () {
  var data = { title: 'Desafio ForLife', text: 'Desafio ForLife, 7ª edição. 30 dias para mudar de vida.', url: location.href };
  if (navigator.share) { navigator.share(data).catch(function () {}); }
  else if (navigator.clipboard) { navigator.clipboard.writeText(location.href); share.setAttribute('aria-label', 'Link copiado'); }
});

document.querySelectorAll('.carrossel').forEach(function (c) {
  var tr = c.querySelector('.trilho');
  c.querySelector('.ant').addEventListener('click', function () { tr.scrollBy({ left: -tr.clientWidth * 0.8, behavior: 'smooth' }); });
  c.querySelector('.prox').addEventListener('click', function () { tr.scrollBy({ left: tr.clientWidth * 0.8, behavior: 'smooth' }); });
});
