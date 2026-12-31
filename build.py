# Run: python build.py   (needs assets/hero.svg; writes README.md and the other SVGs)
import json, os, urllib.request
from xml.sax.saxutils import escape as e
os.makedirs('assets', exist_ok=True)
USER = 'siddhartha0812'
G = f'https://github.com/{USER}/'

# name, technologies, description lines, repo, live demo ('' = no button)
PROJECTS = [
 ('GuptChat','React · Node.js · Socket.IO',['A privacy-first real-time chat for temporary conversations.','No accounts and no stored messages.'],'guptchat','https://guptchat.vercel.app'),
 ('VIRASAT','HTML · CSS · JavaScript',['Indian culture stories for physical exhibits,','opened through QR and NFC.'],'VIRASAT-Digital-Guardian',''),
 ('DeadZone-Z','Python · pygame-ce',['A top-down zombie survival shooter','with boss fights and upgrades.'],'DeadZone-Z',''),
 ('Smart Grocery List','HTML · CSS · JavaScript',['A grocery tracker with price totals,','saved in local storage.'],'Smart-Grocery-List',''),
 ('Rock, Paper, Scissors','Python · Speech Recognition',['The classic game, played by voice or keyboard.'],'Rock-Paper-and-Scissor-',''),
]
SKILLS = [('Languages',['C','C++','Java','Python','JavaScript']),
 ('Development',['HTML','CSS','React','Bootstrap','Node.js','Express','Socket.IO']),
 ('Data and tools',['MongoDB','MySQL','Firebase','Git','GitHub','VS Code','Linux','Docker','Vercel'])]

def text(x,y,s,size=15,fill='#d5deea',more=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {more}>{e(s)}</text>'
MID = 'text-anchor="middle"'
def save(name,w,h,body,label):
    with open(f'assets/{name}.svg','w',encoding='utf-8') as f:
        f.write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{e(label)}">
<style>text{{font-family:Georgia,'Times New Roman',serif}}.l{{stroke-dasharray:1;animation:d 2s ease-out backwards}}@keyframes d{{from{{stroke-dashoffset:1}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs><linearGradient id="g"><stop stop-color="#0f1623"/><stop offset=".5" stop-color="#172133"/><stop offset="1" stop-color="#0f1623"/></linearGradient></defs>
<rect width="{w}" height="{h}" rx="12" fill="url(#g)"/>{body}</svg>''')
def line(x1,x2,y): return f'<path class="l" pathLength="1" d="M{x1} {y}H{x2}" stroke="#7aa2d6" fill="none"/>'
def heading(name,title):
    save(name,900,64,text(450,35,title,22,'#f4f6f9',MID+' letter-spacing="4"')+line(410,490,50),title)
    return f'<img src="./assets/{name}.svg" width="100%" alt="{title}">\n\n'
def button(name,label,url):
    save(name,160,42,text(80,27,label,16,'#d5deea',MID)+line(50,110,34),label)
    return f'<a href="{url}"><img src="./assets/{name}.svg" width="18%" alt="{e(label)}"></a>\n'

md = '<div align="center">\n\n<img src="./assets/hero.svg" width="100%" alt="Siddhartha, software developer">\n\n'
md += heading('h-projects','PROJECTS')
for i,(n,tech,desc,repo,live) in enumerate(PROJECTS):
    body = text(450,44,n,26,'#f4f6f9',MID)+line(420,480,60)
    body += ''.join(text(450,88+j*24,s,16,'#d5deea',MID) for j,s in enumerate(desc))
    body += text(450,148,tech,13,'#94a3b8',MID+' font-style="italic"')
    save(f'project-{i}',900,170,body,n)
    md += f'<a href="{G}{repo}"><img src="./assets/project-{i}.svg" width="100%" alt="{e(n)}"></a>\n\n'
    md += button(f'repo-{i}','Repository',G+repo)
    if live: md += button(f'live-{i}','Live demo',live)
    md += '\n<br><br>\n\n'

md += heading('h-tech','TECHNOLOGIES')
body = ''
for r,(cat,items) in enumerate(SKILLS):
    y = 34+r*86
    body += text(450,y,cat,14,'#94a3b8',MID+' font-style="italic"')
    step = 860/len(items); start = 20
    for k,s in enumerate(items):
        x = start+k*step
        body += f'<rect x="{x+4:.0f}" y="{y+14}" width="{step-8:.0f}" height="34" rx="17" fill="none" stroke="#7aa2d6" stroke-opacity=".5"/>'
        body += text(f'{x+step/2:.0f}',y+36,s,14,'#d5deea',MID)
save('tech',900,268,body,'Technologies')
md += '<img src="./assets/tech.svg" width="100%" alt="Technologies">\n\n'

def get(path):
    q = urllib.request.Request('https://api.github.com/'+path, headers={'User-Agent':USER})
    with urllib.request.urlopen(q,timeout=15) as r: return json.load(r)
md += heading('h-activity','ACTIVITY')
try:
    u = get(f'users/{USER}'); repos = get(f'users/{USER}/repos?per_page=100')
    langs = {}
    for r in repos:
        if r['language'] and not r['fork']: langs[r['language']] = langs.get(r['language'],0)+1
    stats = [('Repositories',u['public_repos']),('Stars',sum(r['stargazers_count'] for r in repos)),('Followers',u['followers'])]
    body = ''.join(text(150+k*300,58,str(v),36,'#f4f6f9',MID)+text(150+k*300,84,n,14,'#94a3b8',MID) for k,(n,v) in enumerate(stats))
    body += line(330,570,108)+text(450,140,'   ·   '.join(sorted(langs,key=langs.get,reverse=True)[:4]),16,'#d5deea',MID)
except Exception as err:
    print('GitHub data not loaded:',err)
    body = text(450,88,'See my latest work on GitHub',20,'#d5deea',MID)
save('activity',900,170,body,'GitHub activity')
md += f'<a href="https://github.com/{USER}"><img src="./assets/activity.svg" width="100%" alt="GitHub activity"></a>\n\n'
if os.path.exists('assets/neopat-score.svg'):
    md += '<img src="./assets/neopat-score.svg" width="100%" alt="NeoPAT performance">\n\n'

md += heading('h-connect','CONNECT')
for k,(label,url) in enumerate([('Portfolio','https://siddharthaverma.vercel.app/'),('Resume','https://drive.google.com/file/d/11B4V_Xy7Q4K55eVfDNP9hobPnE13SP0j/view?usp=sharing'),('LinkedIn','https://linkedin.com/in/siddharthav08'),('LeetCode','https://leetcode.com/u/siddharthav08/'),('Email','mailto:siddharthaverma0810@gmail.com'),('HackerRank','https://www.hackerrank.com/parvverma0810'),('GeeksforGeeks','https://www.geeksforgeeks.org/user/siddhartha08/')]):
    md += button(f'link-{k}',label,url)
save('footer',900,90,line(380,520,24)+text(450,60,'तमसो मा ज्योतिर्गमय',20,'#d5deea',MID),'तमसो मा ज्योतिर्गमय')
md += '\n<img src="./assets/footer.svg" width="100%" alt="तमसो मा ज्योतिर्गमय">\n\n</div>\n'
with open('README.md','w',encoding='utf-8') as f: f.write(md)
print('Done')
