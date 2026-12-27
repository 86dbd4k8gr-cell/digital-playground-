import re,json,pathlib,html,shutil
# Коды подтверждения: вставьте только значение из content="..." между кавычками
GOOGLE='tmOKFpLOpzXXHxD0Sl1IlCuN53bvE8dNRN8Ksw3qVzg'
YANDEX='654d17747346a7c3'
BING=''
U='https://digital-playground.gwzk4vwfyh-d4e.workers.dev'
app=open('app.html',encoding='utf-8').read(); out=pathlib.Path('dist'); out.mkdir(exist_ok=True)
def sub(s,a,b):
    assert s.count(a)==1,a; return s.replace(a,b)
app=re.sub(r'<meta (?:name="description"|property="og:)[^>]*>|<title>[^<]*</title>','',app)
app=sub(app,"l=l||(/^(ru|uk|be|kk)/i.test(navigator.language)?'ru':'en');","l=window.DPUrlLang||l||'ru';")
app=sub(app,"label();node(document.body)};","label();node(document.body);window.DPSwap?.(l)};")
# key: (H1, {lang:(title, description, h2, text)})
P={'':('Digital Playground',{
'ru':('Digital Playground — интерактивный сайт с играми и 3D','Digital Playground: бесплатные браузерные мини-игры, 3D-эксперименты и визуальные сцены. Играйте одни, с ботом или с друзьями.','Интерактивная площадка в браузере','Digital Playground — место, где интересно пробовать: игры на реакцию, трёхмерные миры, эксперименты со светом и звуком. Всё открывается в браузере, на телефоне и компьютере.'),
'en':('Digital Playground — interactive website with games and 3D','Digital Playground: free browser mini games, interactive 3D experiments and creative visuals. Play solo, against a bot or with friends.','A playground that runs in your browser','Digital Playground is a fun website to explore: reaction games, small 3D worlds and experiments with light and sound, on phone or desktop.')}),
'arcade':('Arcade',{
'ru':('Мини-игры в браузере бесплатно — Digital Playground','Reflex, Impossible Maze, Balance и Color Theory: бесплатные мини-игры на реакцию, равновесие и смекалку без установки.','Бесплатные браузерные мини-игры','Reflex проверяет реакцию, Impossible Maze — лабиринт, Balance — игра на равновесие, Color Theory — игра с цветом.'),
'en':('Free browser mini games — Digital Playground','Reflex, Impossible Maze, Balance and Color Theory: free mini games of reaction, balance and wit, no install needed.','Free browser mini games','Test your reaction in Reflex, find a way through Impossible Maze, keep steady in Balance and play with color in Color Theory.')}),
'worlds':('Worlds',{
'ru':('Интерактивные 3D-эксперименты — Digital Playground','Mini Universe, Liquid Playground, Particle World и Impossible Room: маленькие трёхмерные миры прямо в браузере.','Интерактивные 3D-миры','Здесь собраны маленькие вселенные, жидкость, частицы и невозможная комната. Их можно трогать и исследовать.'),
'en':('Interactive 3D experiments — Digital Playground','Mini Universe, Liquid Playground, Particle World and Impossible Room: small interactive 3D worlds in your browser.','Interactive 3D worlds','Explore a tiny universe, play with liquid and particles, and step into an impossible room.')}),
'experiments':('Experiments',{
'ru':('Визуальные веб-эксперименты — Digital Playground','Light Trails, Gravity, Material Lab и Sound Visualizer: эксперименты со светом, материей и звуком.','Креативные веб-эксперименты','Рисуйте светом в Light Trails, играйте с гравитацией и материалами, превращайте звук в изображение.'),
'en':('Creative visual web experiments — Digital Playground','Light Trails, Gravity, Material Lab and Sound Visualizer: experimental toys made of light, matter and sound.','Creative web experiments','Paint with light in Light Trails, play with gravity and materials, and turn sound into pictures.')}),
'together':('Together',{
'ru':('Игры с друзьями по коду комнаты — Digital Playground','Who Knows Who, Mini Battle, Draw & Guess, Mystery Box и Shared World: играйте с друзьями по коду комнаты.','Играйте вместе онлайн','Создайте комнату, отправьте код друзьям и выбирайте: вопросы друг о друге, дуэли, рисование с угадыванием или общий мир.'),
'en':('Play with friends by room code — Digital Playground','Who Knows Who, Mini Battle, Draw & Guess, Mystery Box and Shared World: play together with a room code.','Play together online','Create a room, share the code and pick a game: questions about each other, battles, drawing and guessing or a shared world.')})}
path=lambda l,k:('/en/' if l=='en' else '/')+(k+'/' if k else '')
names={'ru':['Главная','Мини-игры','3D-миры','Эксперименты','Вместе','English'],'en':['Home','Mini games','3D worlds','Experiments','Together','Русский']}
def footer(l,k):
    t=P[k][1][l]; o='en' if l=='ru' else 'ru'
    a=''.join(f'<a href="{path(l,x)}">{n}</a>' for x,n in zip(P,names[l]))
    return f'<h2>{t[2]}</h2><p>{html.escape(t[3])}</p><nav>{a}<a href="{path(o,k)}" hreflang="{o}">{names[l][5]}</a></nav>'
css='<style>#dp-seo{max-width:720px;margin:0 auto;padding:32px 20px 140px;color:var(--dim);font:15px/1.5 var(--font)}#dp-seo h2{font-size:18px;color:var(--ink)}#dp-seo p{margin:8px 0}#dp-seo nav{all:unset;display:flex;flex-wrap:wrap;gap:4px 16px}#dp-seo a{color:var(--ice);padding:10px 0}#dp-seo[hidden]{display:none}</style>'
urls=[]
for k,(h1,tr) in P.items():
  for l,(title,desc,h2,text) in tr.items():
    url=U+path(l,k); urls.append((url,k))
    alt=''.join(f'<link rel="alternate" hreflang="{h}" href="{U+path(x,k)}">' for h,x in (('ru','ru'),('en','en'),('x-default','en')))
    og=''.join(f'<meta property="og:{a}" content="{html.escape(b)}">' for a,b in dict(type='website',site_name='Digital Playground',title=title,description=desc,url=url,image=U+'/og.png',locale={'ru':'ru_RU','en':'en_US'}[l]).items())
    ld={'@context':'https://schema.org','@graph':[{'@type':'WebSite','@id':U+'/#website','url':U+'/','name':'Digital Playground','inLanguage':['ru','en']},{'@type':'CollectionPage' if k else 'WebPage','url':url,'name':title,'description':desc,'inLanguage':l,'isPartOf':{'@id':U+'/#website'}}]}
    boot="window.DPUrlLang=%r;"%l
    if l=='ru': boot+="try{if(localStorage.getItem('dp-lang')==='en')location.replace('/en'+location.pathname+location.search+location.hash)}catch(e){}"
    if k: boot+="if(!location.hash)history.replaceState(null,'',location.pathname+location.search+'#%s');"%k
    head=(f'<title>{title}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">{alt}{og}'
      f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="{U}/og.png">'
      f'<link rel="icon" href="/favicon.png" sizes="192x192"><link rel="apple-touch-icon" href="/favicon.png"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><script>{boot}</script>{css}')
    head+=''.join(f'<meta name="{n}" content="{v}">' for n,v in (('google-site-verification',GOOGLE),('yandex-verification',YANDEX),('msvalidate.01',BING)) if v)
    s=sub(app,'<html lang="ru">',f'<html lang="{l}">')
    s=sub(s,'<meta charset="utf-8">','<meta charset="utf-8">'+head)
    S={x:{'t':P[k][1][x][0],'f':footer(x,k),'p':path(x,k)} for x in ('ru','en')}
    js="(()=>{const S=%s,K=%r,f=document.getElementById('dp-seo'),v=()=>f.hidden=!['','#'+K].includes(location.hash);addEventListener('hashchange',v);v();window.DPSwap=l=>{history.replaceState(history.state,'',S[l].p+location.search+location.hash);document.title=S[l].t;f.innerHTML=S[l].f}})()"%(json.dumps(S,ensure_ascii=False).replace('</','<\\/'),k)
    s=sub(s,'<div id="root"></div>',f'<div id="root"><h1>{h1}</h1></div><footer id="dp-seo" class="lang">{footer(l,k)}</footer><script>{js}</script>')
    d=out/path(l,k).strip('/'); d.mkdir(parents=True,exist_ok=True); (d/'index.html').write_text(s,encoding='utf-8')
(out/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {U}/sitemap.xml\n')
x=''.join(f'<url><loc>{u}</loc>'+''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{U+path(l,k)}"/>' for h,l in (('ru','ru'),('en','en'),('x-default','en')))+'</url>' for u,k in urls)
(out/'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{x}</urlset>')
(out/'404.html').write_text('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width"><title>404 — Digital Playground</title><body style="background:#07080d;color:#eef0fa;font-family:system-ui;text-align:center;padding:20vh 20px"><h1>404</h1><p><a style="color:#8fd3ff" href="/">Digital Playground</a></p>',encoding='utf-8')
for n in ('og.png','favicon.png'): shutil.copy(n,out/n)
