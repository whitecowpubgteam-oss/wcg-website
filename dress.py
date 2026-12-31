"""Gives every small page (news, Bangla, privacy, account, 404) the same head and top bar: light/dark look (wt.css, wt.js), club name, share card tags and security tags.
pages.py calls dress() on everything it writes. By hand for the hand-made pages:  python3 tools/dress.py   (safe to run again: it changes nothing twice)"""
import re,sys,html
U='https://wcgefootball.com/'
CSP="default-src 'self'; base-uri 'self'; object-src 'none'; form-action 'self'; script-src 'self' 'unsafe-inline' https://static.cloudflareinsights.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' data: https://fonts.gstatic.com; img-src 'self' data: https:; connect-src 'self' https://cloudflareinsights.com; manifest-src 'self'"
LK='<span class="lk" lang="en"><b>WHITECOW GAMING</b> <small>WCG eFOOTBALL CLUB</small></span>'
def dress(t):
    if '/wt.js' not in t:
        t=re.sub(r'(<meta name="viewport"[^>]*>)',lambda m:m[1]+f'\n<meta name="referrer" content="strict-origin-when-cross-origin"><meta http-equiv="Content-Security-Policy" content="{CSP}">\n<script src="/wt.js?v=1"></script>',t,count=1)
        t=t.replace('</style></head>','</style><link rel="stylesheet" href="/wt.css?v=1"></head>',1)
    g=lambda k:(re.search(r'<meta (?:property|name)="'+k+r'" content="([^"]*)"',t) or [0,''])[1]
    add=''
    if g('og:title'):
        if not g('og:image'):add+=f'<meta property="og:image" content="{U}og.jpg?v=2">'
        for k,o in(('twitter:title','og:title'),('twitter:description','og:description'),('twitter:image','og:image')):
            if not g(k):add+=f'<meta name="{k}" content="{g(o) or U+"og.jpg?v=2"}">'
        if add:t=re.sub(r'(<meta name="twitter:card"[^>]*>)',lambda m:m[1]+add,t,count=1)
    if 'class="lk"' not in t: # club name in the top bar
        t=re.sub(r'(<header>.*?<img [^>]*>)(?:<span>)?WCG (?:<em>)?eFootball Club(?:</em>)?(?:</span>)?(</a>)',lambda m:m[1]+LK+m[2],t,count=1,flags=re.S)
    t=re.sub(r'© (20\d\d) ',r'© <span data-yr>\1</span> ',t)
    a=t.find('<main');z=t.find('</main>') # words must not stick together when the page is read as plain text
    if a>0:t=t[:a]+re.sub(r'</(b|strong|small|span|i|div|time|h1|h2|h3|p|a)>(?=<(?:b|strong|small|span|i|div|time|h1|h2|h3|p|a)\b|[A-Za-z\u0980-\u09ff])',r'</\1> ',re.sub(r'(<(?:script|style).*?</(?:script|style)>)',lambda m:m[0].replace('</','\0'),t[a:z],flags=re.S)).replace('\0','</')+t[z:]
    return re.sub(r'(<footer.*?</footer>)',lambda m:re.sub(r'</a><a',r'</a> <a',m[1]),t,flags=re.S)
if __name__=='__main__':
    for f in sys.argv[1:] or ['404.html','privacy.html','delete-account.html','news/anniversary-2026.html','news/player-milestones-2026.html']:
        a=open(f,encoding='utf-8').read();b=dress(a)
        if a!=b:open(f,'w',encoding='utf-8').write(b);print('  dressed',f)
