import re,os,html
# The page sources live in each app's own repository (docs/). This copies them
# here and rebuilds the front page. Run it with the app repositories checked out
# beside this one: python3 tools/sync.py
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R=os.path.dirname(S)+'/'
apps=[('sd','SkyquantSD'),('water','SkyQuant-Water'),('los','Skyquant-LOS'),('rf','Skyquant-RF'),('audio','Skyquant-Audio'),('ar','skyquantAR'),('inflight','skyquant-inflight'),('inorbit','SkyQuant-InOrbit'),('vision','skyquant-vision')]
ISS='https://github.com/KyleSchaller/skyquant-support/issues'; cards=[]; style=None
for slug,repo in apps:
    d=f'{R}{repo}/docs/'
    if not os.path.exists(d+'index.html'): raise SystemExit(f'{repo} is not checked out beside this repository')
    os.makedirs(f'{S}/{slug}',exist_ok=True)
    for f in ('index.html','privacy.html'):
        t=open(d+f).read(); n=len(re.findall(r'github\.com/KyleSchaller/[\w.-]+/issues',t))
        t=re.sub(r'https://github\.com/KyleSchaller/[\w.-]+/issues',ISS,t)
        t=re.sub(r'(?<!//)github\.com/KyleSchaller/(?!skyquant-support)[\w.-]+/issues','github.com/KyleSchaller/skyquant-support/issues',t)
        if f=='index.html': t=t.replace('</footer>','  <br><a href="../">All SkyQuant apps</a>\n</footer>',1)
        left=[m for m in re.findall(r'(?:https?://)?[\w.]*github\.(?:com|io)/[^\s"<]*',t) if 'skyquant-support' not in m]
        print(slug,f,'issue links',n,'other github links',left,'scripts',t.count('<script'),'ext',sorted(set(re.findall(r'(?:src|href)="(https?://[^"]+)"',t))-{ISS}))
        open(f'{S}/{slug}/{f}','w').write(t)
    i=open(d+'index.html').read(); style=re.search(r'<style>.*?</style>',i,re.S)[0]
    name=re.search(r'<h1>(.*?) — Support',i,re.S); tag=re.search(r'class="tagline">(.*?)</p>',i,re.S)
    if not name or not tag: print('  !! heading',slug,re.search(r'<h1>.*?</h1>',i,re.S)[0])
    cards.append((slug,name[1] if name else repo,' '.join(tag[1].split()) if tag else ''))
li='\n'.join(f'  <li>\n    <strong>{n}</strong> — {t}<br>\n    <a href="{s}/">Support</a> &middot; <a href="{s}/privacy.html">Privacy policy</a>\n  </li>' for s,n,t in cards)
open(S+'/index.html','w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SkyQuant apps — Support</title>
{style}
</head>
<body>

<h1>SkyQuant apps — Support</h1>
<p class="tagline">Help and privacy policies for the SkyQuant family of apps.</p>

<ul>
{li}
</ul>

<h2>Contact</h2>
<p>
  Questions, bug reports and feature requests go to the
  <a href="{ISS}">issue tracker on GitHub</a>. Reports there are public: please
  leave out your address, exact location, and any server address you entered in
  an app.
</p>

<footer>
  SkyQuant apps are for interest and planning. They are not for navigation or
  flight safety.
</footer>

</body>
</html>
''')
open(S+'/.nojekyll','w').write('')
open(S+'/README.md','w').write('# SkyQuant support\n\nSupport pages, privacy policies and the issue tracker for the SkyQuant apps.\n\n- **Help and privacy policies:** https://kyleschaller.github.io/skyquant-support/\n- **Report a problem or ask a question:** open an issue in the [issue tracker]('+ISS+').\n\nIssues are public. Please leave out your address, exact location, and any server address you entered in an app.\n\nThe pages are copied from each app by `tools/sync.py`; edits made here are overwritten.\n')
names=''.join(f'        - {n}\n' for _,n,_ in cards)
open(S+'/.github/ISSUE_TEMPLATE/problem.yml','w').write(f'''name: Problem or question
description: Something is wrong, or you need help with a SkyQuant app.
body:
  - type: markdown
    attributes:
      value: This page is public. Please leave out your address, exact location, and any server address you entered in an app.
  - type: dropdown
    id: app
    attributes:
      label: Which app?
      options:
{names}    validations:
      required: true
  - type: textarea
    id: what
    attributes:
      label: What happened, and what did you expect?
    validations:
      required: true
  - type: input
    id: device
    attributes:
      label: iPhone or iPad model, iOS version, app version
      description: The app version is in the app's Settings, under About.
''')
open(S+'/.github/ISSUE_TEMPLATE/config.yml','w').write('blank_issues_enabled: false\n')
