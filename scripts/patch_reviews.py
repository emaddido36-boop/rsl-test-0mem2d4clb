import pathlib
import sys

p = pathlib.Path('index.html')
if not p.exists():
    print('index.html missing')
    sys.exit(1)
src = p.read_text(encoding='utf-8')
if 'rev-shots' in src:
    print('already patched')
    sys.exit(0)

css_anchor = ".rev-item .rev-tr b{display:block;font:500 8.5px/1.4 var(--caps);letter-spacing:.2em;text-transform:uppercase;color:#B08C9C;margin-bottom:5px}"
css_add = (css_anchor
           + "\n.rev-shots{display:grid;gap:12px}"
           + "\n.rev-shot{margin:0;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:#0b141a;box-shadow:0 10px 28px rgba(0,0,0,.05)}"
           + "\n.rev-shot img{display:block;width:100%;height:auto}")
if src.count(css_anchor) != 1:
    print('css anchor count', src.count(css_anchor))
    sys.exit(1)
src = src.replace(css_anchor, css_add)

start = src.find('/* ====== \u0622\u0631\u0627\u0621 \u0627\u0644\u0639\u0645\u0644\u0627\u0621 ====== */')
end = src.find('\n</script>', start)
if start < 0 or end < 0:
    print('js block not found', start, end)
    sys.exit(1)

new_js = """/* ====== \u0622\u0631\u0627\u0621 \u0627\u0644\u0639\u0645\u0644\u0627\u0621 ====== */
const REVIEW_SHOTS=['reviews/rev-1.jpg','reviews/rev-2.jpg','reviews/rev-3.jpg','reviews/rev-4.jpg','reviews/rev-5.jpg'];
function renderReviews(){
  const el=$('rev-body'); if(!el) return;
  const ti=$('rev-title'); if(ti) ti.textContent=t('rev_title');
  el.innerHTML='<div class="rev-shots">'+REVIEW_SHOTS.map((s,i)=>'<figure class="rev-shot"><img src="'+s+'" alt="review '+(i+1)+'" loading="lazy" decoding="async"></figure>').join('')+'</div>';
}
"""
src = src[:start] + new_js + src[end:]
p.write_text(src, encoding='utf-8')
print('patched chars', len(src))
