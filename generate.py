# Generate static legal pages. Edit en.json, cs.json and de.json, then rerun this script.
from pathlib import Path
import json, html
r=Path(__file__).resolve().parent
esc=html.escape
for lang in ['en','cs','de']:
 t=json.loads((r/f'{lang}.json').read_text(encoding='utf-8'))
 for page in ['privacy','delete-account']:
  for parts in [(lang,page)]+([(page,)] if lang=='en' else []):
   prefix='../'*len(parts)
   nav=''.join(f'<a href="{prefix}{lang}/{p}/"'+(' aria-current="page"' if p==page else '')+f'>{esc(t[k])}</a>' for p,k in [('privacy','privacy'),('delete-account','delete')])
   languages=''.join(f'<a href="{prefix}{l}/{page}/" lang="{l}" hreflang="{l}"'+(' aria-current="true"' if l==lang else '')+f'>{name}</a>' for l,name in [('cs','CZ'),('en','EN'),('de','DE')])
   title=t['privacy'] if page=='privacy' else t['title']
   if page=='privacy':
    links=''.join(f'<a href="#section-{i}">{esc(h)}</a>' for i,(h,p) in enumerate(t['sections']))
    sections=''.join(f'<section id="section-{i}"><h2>{esc(h)}</h2><p>{esc(p)}</p></section>' for i,(h,p) in enumerate(t['sections']))
    body=f'<div class="policy"><nav class="contents" aria-label="{esc(t["privacy"])}">{links}</nav><article>{sections}<a class="cta" href="{prefix}{lang}/delete-account/">{esc(t["delete"])}</a></article></div>'
    script=''
   else:
    items=''.join(f'<li>{esc(v)}</li>' for v in t['items'])
    body=f'''<div class="columns"><div class="details"><h2>{esc(t['removed'])}</h2><ul>{items}</ul><div class="warning"><p>{esc(t['notice'])}</p></div><p>{esc(t['timing'])}</p><p class="small">{esc(t['exceptions'])}</p><a class="small" href="{prefix}{lang}/privacy/">{esc(t['back'])}</a></div>
<div class="card"><form id="delete-form"><label class="form-label" for="email">{esc(t['email'])}</label><input id="email" name="email" type="email" autocomplete="username" maxlength="254" required><label class="form-label" for="password">{esc(t['password'])}</label><input id="password" name="password" type="password" autocomplete="current-password" required><button type="button" class="text-button" id="reset">{esc(t['reset'])}</button><label class="checkbox"><input id="confirm" type="checkbox" required><span>{esc(t['confirm'])}</span></label><button class="primary" id="submit" type="submit" disabled>{esc(t['submit'])}</button><p class="safe">{esc(t['safe'])}</p></form><div id="progress" hidden><div class="progress-mark"></div><h2 id="progress-title"></h2><p id="progress-description"></p><button class="primary" id="check" type="button">{esc(t['check'])}</button></div><p id="message" class="message" role="status" aria-live="polite"></p><noscript><p>{esc(t['noscript'])}</p></noscript></div></div>'''
    keys=['pending','pendingText','complete','completeText','working','submit','error','credentials','throttle','resetSent','emailRequired','statusUnavailable','receiptExpired']
    script=f'<script id="copy" type="application/json">{json.dumps({k:t[k] for k in keys},ensure_ascii=False)}</script><script src="{prefix}assets/account.js" defer></script>'
   intro=t['lead'] if page=='privacy' else t['blurb']
   doc=f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="referrer" content="no-referrer"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; connect-src https://identitytoolkit.googleapis.com https://europe-west1-kruzik-d6b51.cloudfunctions.net; img-src 'self' data:; base-uri 'none'; form-action 'none'; object-src 'none'"><title>{esc(title)} · Kruzik</title><meta name="description" content="{esc(intro,quote=True)}"><link rel="stylesheet" href="{prefix}assets/site.css"></head><body><div class="shell"><header><a class="brand" href="{prefix}{lang}/privacy/">KRUŽÍK<span>by iShowroom</span></a><nav class="languages" aria-label="Language">{languages}</nav></header><nav class="topnav">{nav}</nav><main><div class="hero"><div class="eyebrow">{esc(t['updated'] if page=='privacy' else 'Kruzik · iShowroom')}</div><h1>{esc(title)}</h1><p class="lead">{esc(intro)}</p></div>{body}</main><footer><span>iShowroom s.r.o. · Kruzik</span><span>{esc(t['contact'])} <a href="mailto:info@ishowroom.cz">info@ishowroom.cz</a></span></footer></div>{script}</body></html>'''
   dest=r.joinpath(*parts)/'index.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(doc,encoding='utf-8',newline='\n')
(r/'index.html').write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kruzik · Privacy &amp; account</title><link rel="stylesheet" href="assets/site.css"></head><body><main class="shell"><div class="hero"><div class="eyebrow">iShowroom</div><h1>Kruzik<br>Privacy &amp; account</h1><p class="lead">Choose your language.</p></div><div class="card"><p><a href="cs/privacy/">Čeština</a> · <a href="en/privacy/">English</a> · <a href="de/privacy/">Deutsch</a></p><p><a href="en/delete-account/">Delete account</a></p></div></main></body></html>''',encoding='utf-8')
(r/'.nojekyll').write_text('',encoding='utf-8')
print('Generated 9 static pages.')