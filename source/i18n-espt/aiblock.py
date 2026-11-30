# --- Tool: AI listing builder v2 (#ai-listing): click-only options, builds a browser prompt for Claude ---
import aitool as _ai; importlib.reload(_ai)
A=dict(_ai.T)
A['3907']=tuple('<b>%s/</b><span>%s/</span><span>%s/</span><span>%s/</span><span>%s/</span><span>%s/</span><span>%s/</span>'%t for t in [
 ('Property','Bedroom 1','Bedroom 2','Bathroom','Kitchen','Living room','Outside and pool'),
 ('Woning','Slaapkamer 1','Slaapkamer 2','Badkamer','Keuken','Woonkamer','Buiten en zwembad'),
 ('Alojamiento','Dormitorio 1','Dormitorio 2','Baño','Cocina','Salón','Exterior y piscina'),
 ('Imóvel','Quarto 1','Quarto 2','Banheiro','Cozinha','Sala','Área externa e piscina')])
nid=5000; OPT={}
def reg(prefix,grp):
    global nid
    for o in grp:
        A[str(nid)]=o[1:]; OPT[prefix+':'+o[0]]=str(nid); nid+=1
for p,g in [('type',_ai.TYPES),('sub',_ai.SUB),('feat',_ai.FEAT),('ideal',_ai.IDEAL),('vibe',_ai.VIBE),('has',_ai.SAFE_HAS),('cons',_ai.SAFE_CONS),('dev',_ai.SAFE_DEV),('rule',_ai.RULES),('lang',_ai.LANGS)]: reg(p,g)
for gid,g in _ai.AMEN.items(): reg('amen',g)
at=lambda i,tag='span',cls='':'<%s%s data-t="%s">%s</%s>'%(tag,(' class="%s"'%cls) if cls else '',i,A[i][0],tag)
def fld(lbl,inner): return '<div class="field">'+at(lbl,'label')+inner+'</div>'
def chips(p,grp,single=False):
    return '<div class="ai-chips"%s>'%(' data-single="1"' if single else '')+''.join('<label class="ai-chip"><input type="checkbox" data-ai="%s:%s" data-en="%s"/>%s</label>'%(p,o[0],o[1],at(OPT[p+':'+o[0]])) for o in grp)+'</div>'
def oradios(p,grp,default):
    return '<div class="ai-chips">'+''.join('<label class="ai-chip"><input type="radio" name="ai-%s" data-ai="%s" value="%s" data-en="%s"%s/>%s</label>'%(p,p,o[0],o[1],' checked' if o[0]==default else '',at(OPT[p+':'+o[0]])) for o in grp)+'</div>'
def radios(name,items,default=0):
    return '<div class="ai-chips">'+''.join('<label class="ai-chip"><input type="radio" name="ai-%s" data-ai="%s" value="%s" data-en="%s"%s/>%s</label>'%(name,name,v,en,' checked' if j==default else '',at(i)) for j,(i,v,en) in enumerate(items))+'</div>'
def tradios(name,times,default):
    return '<div class="ai-chips ai-times">'+''.join('<label class="ai-chip"><input type="radio" name="ai-%s" data-ai="%s" value="%s" data-en="%s"%s/><span>%s</span></label>'%(name,name,t,t,' checked' if t==default else '',t) for t in times)+'</div>'
def stp(key,lbl,mn,mx,df,hr=False): return ('<div class="ai-stp%s">'%(' ai-hr' if hr else '')+at(lbl)+'<div class="ai-stp-c"><button type="button" class="ai-m" aria-label="−">−</button><output>%s</output><button type="button" class="ai-p" aria-label="+">+</button>'
    '<input type="hidden" data-ai="%s" value="%d" data-min="%d" data-max="%d" data-def="%d"/></div></div>')%(('%02d:00'%df if hr else str(df)),key,df,mn,mx,df)
def solo(key,lbl,checked=False): return '<label class="ai-chip ai-solo"><input type="checkbox" data-ai="%s" data-en="yes"%s/>%s</label>'%(key,' checked' if checked else '',at(lbl))
q=lambda i:at(i,'p','ai-q')
sec=lambda h,inner,cls='':'<div class="card ai-sec%s">'%(' '+cls if cls else '')+at(h,'h4')+inner+'</div>'
amen=''.join(q(g)+chips('amen',lst) for g,lst in _ai.AMEN.items())
ai=('<article class="lesson" id="ai-listing">\n'
 '<header class="lhead"><div class="lh-main">'+at('3601','span','eyebrow')+'<h1 data-t="3602">'+A['3602'][0]+'</h1>'+at('3603','p','sub')+'</div>'
 '<div class="lh-side"><span aria-hidden="true" class="mbadge sym"><small data-t="157">Tool</small><b>AI</b></span><button class="backlink" hidden="" type="button"><span aria-hidden="true">←</span> <span class="bl-t" data-t="119">Back</span></button></div>\n</header>\n'
 +'<details class="card ai-how"><summary>'+at('3604')+'</summary><ol>'+''.join(at(i,'li') for i in ['3605','3606','3607','3608'])+'</ol></details>\n'
 +sec('3674',radios('count',[('3675','entire','entire'),('3676','rooms','rooms'),('3677','both','both')])+at('3678','small','ai-help'))
 +sec('3609',q('3610')+oradios('type',_ai.TYPES,'house')+q('3615')+chips('sub',_ai.SUB,True)
      +'<div class="ai-spaceq">'+q('3619')+radios('space',[('3620','entire','An entire place'),('3621','room','A room'),('3622','shared','A shared room in a hostel')])+'</div>'
      +fld('3611','<input type="text" autocomplete="off" data-ai="addr" placeholder="Street and number, area, city, country"/><small data-t="3616">%s</small>'%A['3616'][0])
      +q('3612')+chips('feat',_ai.FEAT)+q('3613')+chips('ideal',_ai.IDEAL)+q('3614')+chips('vibe',_ai.VIBE)+at('3617','small','ai-help'))
 +sec('3618','<div class="ai-stps">'+stp('guests','3623',1,10,4)+stp('bedrooms','3624',0,10,1)+stp('beds','3625',1,5,1)+stp('baths','3626',1,5,1)+'</div>'+solo('privbath','3627'))
 +sec('3628',amen)
 +sec('3629',q('3681')+chips('dev',_ai.SAFE_DEV)+q('3680')+chips('cons',_ai.SAFE_CONS)+q('3679')+chips('has',_ai.SAFE_HAS))
 +sec('3630',radios('book',[('3631','instant','Instant Book (all bookings are automatically approved)'),('3634','track','Instant Book only for guests with a good track record'),('3632','request','Review all booking requests')])
      +'<div class="vk-tip ai-price">'+at('3633')+'</div>'+q('3687')+'<div class="ai-chips">'
      +''.join('<label class="ai-chip"><input type="checkbox" data-ai="%s" data-en="yes"%s/>%s</label>'%(k,' checked' if c else '',at(i)) for k,i,c in [('clean','3635',True),('weekly','3636',True),('monthly','3637',True),('promo','3638',True)])
      +'</div>'+at('3688','small','ai-help'))
 +sec('3639','<div class="ai-stps ai-stps-t">'+stp('cin','3640',11,18,15,True)+stp('cout','3641',9,13,11,True)+'</div>'+q('3642')
      +radios('self',[('3643','smart','Smart lock'),('3644','lockbox','Lockbox'),('3645','keypad','Keypad'),('3646','host','We meet the guests in person')]))
 +sec('3647','<div class="ai-chips">'+''.join('<label class="ai-chip"><input type="checkbox" data-ai="%s" data-en="yes"%s/>%s</label>'%(k,' checked' if c else '',at(i)) for k,i,c in [('pets','3648',False),('events','3649',False),('smoke','3650',False),('photo','3904',False),('quiet','3651',True)])+'</div>'
      +'<div class="ai-quiet"><div class="ai-stps ai-stps-t">'+stp('qfrom','3902',19,23,22,True)+stp('qto','3903',5,10,8,True)+'</div></div>'
      +q('3689')+chips('rule',_ai.RULES)
      +fld('3690','<div class="ai-own">'+''.join('<input type="text" autocomplete="off" data-ai="own%d" placeholder="%s"/>'%(n,A[i][0]) for n,i in [(1,'3912'),(2,'3913'),(3,'3914')])+'</div>')
      +solo('rules8','3652',True))
 +sec('3653',radios('cancel',[('3654','flexible','Flexible'),('3655','moderate','Moderate'),('3656','firm','Firm'),('3657','strict','Strict')],1))
 +sec('3658',oradios('lang',_ai.LANGS,'English'))
 +sec('3691',at('3692','p')+'<div class="ai-tree" data-t="3907">'+A['3907'][0]+'</div>'+at('3693','p')
      +at('3910','span','ai-l-ph')+at('3911','span','ai-l-sub')+'<div class="ai-path"><div class="ai-pick"><label class="btn ai-pickb"><input type="file" id="ai-dir" webkitdirectory directory multiple hidden/>'+at('3908')+'</label><span class="ai-picked"></span></div>'+at('3909','small','ai-help')+fld('3694','<input type="text" autocomplete="off" spellcheck="false" data-ai="path" placeholder="e.g. /Users/you/Pictures/Property"/><small data-t="3695">%s</small>'%A['3695'][0])+'</div>'
      +solo('selfph','3696'))
 +sec('3697',at('3698','p')+'<div class="ai-ex">'
      +'<figure><img alt="Airbnb listing description of our villa in Seseh, Bali" decoding="async" loading="lazy" src="img/ai-ex-desc.webp" width="1188" height="824"/>'+at('3699','figcaption')+'</figure>'
      +'<figure><img alt="The Your property section of our villa in Seseh, Bali" decoding="async" loading="lazy" src="img/ai-ex-property.webp" width="1132" height="760"/>'+at('3900','figcaption')+'</figure></div>'
      +'<div class="vk-tip">'+at('3901')+'</div>')
 +'<div class="ai-out"><header>'+at('3659','span')+'<span class="ai-count"></span></header>'+at('3660','p','ai-note')
 +'<details class="ai-pv"><summary>'+at('3915','span','ai-sh')+at('3916','span','ai-hd')+'</summary><textarea id="ai-prompt" readonly rows="18"></textarea></details>'
 +'<div class="ai-btns"><button class="btn" id="ai-copy" type="button" data-t="3661">'+A['3661'][0]+'</button><button class="btn ghost" id="ai-clear" type="button" data-t="3662">'+A['3662'][0]+'</button><span class="ai-ok" data-t="3664" hidden>'+A['3664'][0]+'</span></div>'
 +'<div class="vk-tip">'+at('3663')+'</div></div>\n'
 +'<div class="pn"><a data-t="3666" href="#manual">'+A['3666'][0]+'</a><a class="next" data-t="3667" href="#calculator">'+A['3667'][0]+'</a></div>\n')
s=open(P).read()
FOOT3=s[s.find('<div class="foot">',s.find('<article class="lesson" id="manual"')):]
FOOT3=FOOT3[:FOOT3.find('</div>\n</article>')+6] if '</div>\n</article>' in FOOT3[:6000] else ''
ai+=FOOT3+'\n</article>\n'
a=s.find('<article class="lesson" id="calculator"'); s=s[:a]+ai+s[a:]
s=re.sub(r'<a class="next" data-t="2217" href="#calculator">.*?</a>','<a class="next" data-t="3668" href="#ai-listing">'+A['3668'][0]+'</a>',s,count=1,flags=re.S)
s=re.sub(r'<a data-t="2335" href="#manual">.*?</a>','<a data-t="3669" href="#ai-listing">'+A['3669'][0]+'</a>',s,count=1,flags=re.S)
o='<a href="#manual"><span class="n">✓</span><span class="t" data-t="28">Property manual</span></a>'; assert o in s
s=s.replace(o,o+'<a href="#ai-listing"><span class="n">AI</span><span class="t" data-t="3600">'+A['3600'][0]+'</span></a>',1)
i=s.find('<p class="affnote" data-t="1066">'); j=s.find('</p>',i)+4
s=s[:j]+'<p class="xref" data-t="3665">'+A['3665'][0]+'</p>'+s[j:]
a0=s.find('<article class="lesson" id="ch8"'); a1=s.find('<article class="lesson"',a0+10)
dbx=s.rfind('<div class="donebox',a0,a1); ins=dbx if dbx>0 else s.rfind('<div class="pn">',a0,a1)
cta='<div class="ai-cta"><div>'+at('3671','h3')+at('3672','p')+'</div><a class="btn" data-t="3673" href="#ai-listing">'+A['3673'][0]+'</a></div>\n'
s=s[:ins]+cta+s[ins:]
k0=s.find('var I18N=')+len('var I18N='); d,end=json.JSONDecoder().raw_decode(s[k0:])
for i,v in A.items():
    for L,x in zip(('nl','es','pt'),v[1:]): d[L]['u'][i]=x
PH=dict(_ai.PH)
for i in ('3912','3913','3914'): PH[A[i][0]]=A[i][1:]
for en,tr in PH.items():
    for L,x in zip(('nl','es','pt'),tr): d[L]['a'][en]=x
s=s[:k0]+json.dumps(d,ensure_ascii=False).replace('</','<\\/')+s[k0+end:]
js=r"""<script>
(function(){var root=document.getElementById('ai-listing');if(!root)return;var AK='sixfig-ai-listing-v2',st={};
try{st=JSON.parse(localStorage.getItem(AK)||'{}')||{}}catch(e){}
var els=[].slice.call(root.querySelectorAll('[data-ai]')),out=document.getElementById('ai-prompt');
function hh(x){x=String(x);return (x.length<2?'0':'')+x+':00'}
function syncStp(e){var o=e.parentNode.querySelector('output');if(o)o.textContent=e.closest('.ai-hr')?hh(e.value):e.value}
function load(){els.forEach(function(e){var k=e.getAttribute('data-ai');if(st[k]===undefined)return;if(e.type==='radio')e.checked=(st[k]===e.value);else if(e.type==='checkbox')e.checked=!!st[k];else{e.value=st[k];if(e.type==='hidden')syncStp(e)}})}
function saveSt(){try{localStorage.setItem(AK,JSON.stringify(st))}catch(e){}}
function v(k){var e=root.querySelector('[data-ai="'+k+'"]');return e?String(e.value||'').trim():''}
function on(k){var e=root.querySelector('[data-ai="'+k+'"]');return !!(e&&e.checked)}
function rv(n){var e=root.querySelector('input[name="ai-'+n+'"]:checked');return e?e.value:''}
function rl(n){var e=root.querySelector('input[name="ai-'+n+'"]:checked');return e?e.getAttribute('data-en'):''}
function list(p){return [].slice.call(root.querySelectorAll('input[data-ai^="'+p+':"]:checked')).map(function(e){return e.getAttribute('data-en')})}
function rules8(shared){var ta=document.querySelector('textarea[data-edit="'+(shared?'house-rules-shared':'house-rules')+'"]');return ta?ta.value.trim():''}
function build(){var L=[],add=function(l,x){if(x)L.push('- '+l+': '+x)},cnt=rv('count')||'entire',many=cnt!=='entire',lang=rl('lang')||'English',sp=rv('space')||'entire';
 L.push('Please use my browser to create my Airbnb listing'+(many?'s':'')+'. I am already logged in to Airbnb.','',
 'HOW TO WORK',
 '- Go to https://www.airbnb.com/become-a-host and start a new listing (or continue my unfinished draft).',
 '- Fill in every step with the details below. If something is missing or unclear, ask me before you guess.',
 '- Never enter payment or ID details and never accept terms for me. When Airbnb asks for them, stop and tell me, so I can do it myself.',
 '- Ask me before you click Publish. Right after publishing, open the listing and set its status to Unlisted, so nobody can book it until I have checked everything.',
 '- Then fill in the parts Airbnb only opens after publishing: the description sections, house rules, guest safety, check-in details, the rest of the amenities and the pricing.',
 '- Write the title and all texts in '+lang+'.','','LISTINGS TO CREATE');
 var roomL=['- Every bedroom subfolder in my photos folder (for example "Bedroom 1", "Bedroom 2") is one room listing. Ask me if it is not clear which folders are rooms.','- For each room listing choose "A room", describe the shared spaces guests can use, and adapt the basics to that room (ask me how many guests and beds if the photos don\'t make it clear).'];
 if(cnt==='entire')L.push('- One listing for the entire property.');
 else if(cnt==='rooms')L.push.apply(L,['- One listing per room.'].concat(roomL));
 else L.push.apply(L,['- One listing for the entire property, plus one listing per room.'].concat(roomL,['- At the end, remind me to connect the calendars (or use a channel manager), so a booking on one listing blocks the others.']));
 L.push('','THE PROPERTY');var sub=list('sub')[0];
 add('Which best describes the place',(rl('type')||'ask me')+(sub?' (more specific: '+sub+')':''));
 if(!many)add('Type of place guests will have',rl('space'));
 add('Address',v('addr')?v('addr')+' (use it in the location step and check the map pin with me)':'ask me for the exact address');
 add('Basics'+(many?' of the entire property':''),v('guests')+' guests, '+v('bedrooms')+' bedroom'+(v('bedrooms')==='1'?'':'s')+', '+v('beds')+' bed'+(v('beds')==='1'?'':'s')+', '+v('baths')+' bathroom'+(v('baths')==='1'?'':'s')+(on('privbath')?' (private)':''));
 add('Standout features',list('feat').join(', '));add('Ideal for',list('ideal').join(', '));add('Vibe and style',list('vibe').join(', '));
 add('Amenities',list('amen').join(', '));
 L.push('','GUEST SAFETY');add('Safety devices',list('dev').join(', ')||'none');add('Safety considerations',list('cons').join(', ')||'none');
 add('Does the place have any of these',list('has').join(', ')||'no exterior security camera, no noise monitor, no weapons');
 L.push('','PHOTOS');
 if(on('selfph'))L.push('- I will upload the photos myself. When Airbnb asks for photos, stop and tell me it is my turn, and continue when I say so.');
 else{var pk=st.pick;L.push('- My photos are in '+(v('path')?'this folder on my computer: '+v('path'):(pk?'a folder called "'+pk.name+'" on my computer (if you can\'t find it, ask me where it is)':'a folder on my computer: [ask me for the folder]')));
  if(pk&&pk.subs.length)L.push('- Its subfolders: '+pk.subs.map(function(x){return x[0]+' ('+x[1]+' photo'+(x[1]===1?'':'s')+')'}).join(', ')+'.');
  L.push(
  '- Each subfolder is one space (bedroom, bathroom, kitchen, living room, outside). Inside each folder the best photo comes first.',
  '- Upload the photos from there. Start with the strongest photo as the cover (usually the view, the pool or the living area), then follow a natural walk through the place, and use the folder names to put each photo in the right room of Airbnb\'s photo tour.');
  if(many)L.push('- For each room listing, use that room\'s folder first, then the shared spaces.');
  L.push('- If you cannot open the folder, tell me how to give you access instead of skipping the photos.')}
 L.push('','WHAT YOU WRITE FOR ME',
 '- First research the location: look up the address on a map and find what is nearby and worth mentioning (beach, city centre, restaurants, cafés, supermarket, coworking spaces, transport, landmarks), with walking or driving times. Only use places you actually found.',
 '- Title: write 10 options that use the strongest features, pick the best one within Airbnb\'s character limit, and show me the other 9 in your summary.',
 '- Highlights: choose the 2 that fit best.',
 '- Listing description (max. 500 characters): what makes the place special, the space, the location and the essentials, in short paragraphs.',
 '- After publishing, fill in the Description sections:',
 '  Your property: the location with the nearby places you found, the standout features and what it feels like to stay there.',
 '  Guest access: which parts of the property guests can use.',
 '  Interaction with guests: '+(rv('self')==='host'?'we welcome guests in person, and they can reach us anytime through Airbnb messages.':'check-in is self check-in, and guests can reach us anytime through Airbnb messages.'),
 '  Other details to note: anything guests should know before booking (stairs, noise, insects, works nearby), only if it applies.',
 '- Keep it honest: only describe what is in my details or what you can see in the photos.',
 '','PRICE',
 '- Don\'t ask me for a price. Research it: search Airbnb for similar listings near the address (same type of place, number of guests and bedrooms) for a few dates in the coming weeks, and note their nightly prices.',
 '- Set the base nightly price slightly below the average of the well-reviewed ones, to win the first bookings. Use the currency of my Airbnb account.',
 on('clean')?'- Add a cleaning fee that is normal for listings like this in the area.':'- No cleaning fee.');
 var dc=[];if(on('weekly'))dc.push('weekly');if(on('monthly'))dc.push('monthly');if(dc.length)L.push('- Turn on a '+dc.join(' and a ')+' discount with a percentage that is normal for the area.');
 if(on('promo'))L.push('- Turn on the new listing promotion if Airbnb offers it.');
 L.push('- In your summary, show me the listings you compared and why you chose this price.','','BOOKING AND CHECK-IN');
 add('Booking',rl('book')||'ask me');add('Check-in from',hh(v('cin')));add('Checkout before',hh(v('cout')));add('Check-in method',rl('self')||'ask me');
 L.push('','HOUSE RULES');
 add('Pets',on('pets')?'allowed':'not allowed');add('Events',on('events')?'allowed':'not allowed');add('Smoking, vaping and e-cigarettes',on('smoke')?'allowed':'not allowed');
 add('Quiet hours',on('quiet')?hh(v('qfrom'))+' to '+hh(v('qto')):'none');add('Commercial photography and filming',on('photo')?'allowed':'not allowed');
 var ex=list('rule');['own1','own2','own3'].forEach(function(k){var x=v(k);if(x)ex.push(x)});
 if(on('rules8')){var hr=rules8(cnt==='rooms');if(hr)ex.push(hr)}
 var exl=[];ex.forEach(function(x){x.split('\n').forEach(function(y){y=y.replace(/^\s*[-•*]\s*/,'').trim();if(y)exl.push('  '+y)})});
 if(exl.length)L.push('- Additional rules (write them in the house rules, short and friendly; fill in anything in [brackets] from the details above, or ask me; leave out anything that repeats or contradicts the rules above, the choices above win):\n'+exl.join('\n'));
 if(rl('cancel'))L.push('','CANCELLATION POLICY','- '+rl('cancel'));L.push('','WHEN YOU ARE DONE',
 '- Give me a short summary: the listing'+(many?'s':'')+' you created with links, the 10 title options, the price and the listings you compared, and a checklist of what I still need to check or do myself (photos, map pin, verification, payout).',
 '- Remind me to check every detail, especially the price, before I switch the listing'+(many?'s':'')+' from Unlisted to Listed.');
 out.value=L.join('\n');
 var n=[v('addr'),list('feat').length,list('ideal').length,list('vibe').length,list('amen').length,on('selfph')||v('path')||st.pick].filter(function(x){return !!x}).length;
 var ce=root.querySelector('.ai-count');if(ce)ce.textContent=n+' / 6 '+((root.querySelector('[data-t="3670"]')||{}).textContent||'');}
function store(e){var k=e.getAttribute('data-ai');st[k]=e.type==='checkbox'?e.checked:e.value;saveSt()}
els.forEach(function(e){if(e.type==='hidden')return;e.addEventListener(e.type==='checkbox'||e.type==='radio'?'change':'input',function(){
 var g=e.closest('[data-single]');if(g&&e.checked)[].slice.call(g.querySelectorAll('input')).forEach(function(x){if(x!==e&&x.checked){x.checked=false;store(x)}});
 store(e);build()})});
[].slice.call(root.querySelectorAll('.ai-stp')).forEach(function(w){var h=w.querySelector('input[type=hidden]');function set(n){var mn=+h.getAttribute('data-min'),mx=+h.getAttribute('data-max');n=Math.max(mn,Math.min(mx,n));h.value=n;syncStp(h);
 w.querySelector('.ai-m').disabled=n<=mn;w.querySelector('.ai-p').disabled=n>=mx;store(h);build()}
 w.querySelector('.ai-m').addEventListener('click',function(){set(+h.value-1)});w.querySelector('.ai-p').addEventListener('click',function(){set(+h.value+1)});w._set=set});
document.getElementById('ai-copy').addEventListener('click',function(){build();var t=out.value,ok=root.querySelector('.ai-ok');function done(){if(ok){ok.hidden=false;setTimeout(function(){ok.hidden=true},1800)}}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,fb);else fb();function fb(){var dv=out.closest('details');if(dv)dv.open=true;out.select();document.execCommand('copy');done()}});
document.getElementById('ai-clear').addEventListener('click',function(){st={};els.forEach(function(e){if(e.type==='checkbox'||e.type==='radio')e.checked=false;else if(e.type==='hidden'){e.value=e.getAttribute('data-def');syncStp(e)}else e.value=''});els.forEach(function(e){var k=e.getAttribute('data-ai');st[k]=e.type==='checkbox'?false:e.type==='radio'?'':e.value});saveSt();
 [].slice.call(root.querySelectorAll('.ai-stp')).forEach(function(w){var h=w.querySelector('input[type=hidden]');w.querySelector('.ai-m').disabled=+h.value<=+h.getAttribute('data-min');w.querySelector('.ai-p').disabled=+h.value>=+h.getAttribute('data-max')});showPick();build()});
var cs=document.createElement('span');cs.hidden=true;cs.setAttribute('data-t','3670');cs.textContent='filled in';root.appendChild(cs);
var dir=document.getElementById('ai-dir'),pkd=root.querySelector('.ai-picked');
function showPick(){var pk=st.pick;if(!pkd)return;if(!pk){pkd.textContent='';return}var t=function(i,d){var e=document.querySelector('[data-t="'+i+'"]');return e?e.textContent:d};
 pkd.textContent=pk.name+' · '+pk.n+' '+(root.querySelector('.ai-l-ph')||{}).textContent+(pk.subs.length?' · '+pk.subs.length+' '+(root.querySelector('.ai-l-sub')||{}).textContent:'')}
if(dir)dir.addEventListener('change',function(){var fs=[].slice.call(dir.files||[]).filter(function(f){return /^image\//.test(f.type)||/\.(jpe?g|png|webp|heic|heif|tiff?)$/i.test(f.name)});if(!fs.length&&dir.files&&dir.files.length)fs=[].slice.call(dir.files);
 if(!fs.length)return;var name=(fs[0].webkitRelativePath||'').split('/')[0]||'photos',m={},order=[];
 fs.forEach(function(f){var parts=(f.webkitRelativePath||f.name).split('/'),sub=parts.length>2?parts[1]:'(main folder)';if(!(sub in m)){m[sub]=0;order.push(sub)}m[sub]++});
 order.sort(function(a,b){return a.localeCompare(b,undefined,{numeric:true})});
 st.pick={name:name,n:fs.length,subs:order.filter(function(x){return x!=='(main folder)'}).map(function(x){return [x,m[x]]})};saveSt();showPick();build();dir.value=''});
load();[].slice.call(root.querySelectorAll('.ai-stp')).forEach(function(w){var h=w.querySelector('input[type=hidden]');w.querySelector('.ai-m').disabled=+h.value<=+h.getAttribute('data-min');w.querySelector('.ai-p').disabled=+h.value>=+h.getAttribute('data-max')});
document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('.lang button'))setTimeout(showPick,80)});showPick();build();window.addEventListener('hashchange',function(){if(location.hash==='#ai-listing')setTimeout(build,50)});
})();
</script>
"""
i=s.rfind('</body>'); s=s[:i]+js+s[i:]
css="""
/* AI listing builder v2 */
.ai-how ol{margin:14px 0 0}
.ai-how summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:10px;font-weight:700;font-size:16px}
.ai-how summary::-webkit-details-marker{display:none}
.ai-how summary::after{content:"+";width:26px;height:26px;border-radius:50%;background:#A05F50;color:#fff;display:grid;place-items:center;flex:none;font-weight:700}
.ai-how[open] summary::after{content:"–"}
.ai-sec{margin:16px 0}.ai-sec h4{margin:0 0 14px}
.ai-sec textarea,.ai-sec input[type=text]{width:100%;border:1.5px solid var(--ink);border-radius:8px;padding:9px 11px;background:#fff;font:inherit;font-size:15px}
.ai-own{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.ai-l-ph,.ai-l-sub{display:none}
.ai-pick{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:14px}.ai-pickb{cursor:pointer;margin:0}.ai-picked{font-weight:700;color:#A05F50;font-size:14px}
.ai-stps.ai-stps-t{display:flex;flex-wrap:wrap;gap:10px 44px;margin:4px 0 6px}
.ai-stps-t .ai-stp,.ai-stps-t .ai-stp:nth-child(-n+2){border:0!important;padding:4px 0;justify-content:flex-start;gap:16px}
.ai-quiet .ai-stps-t{margin-top:12px}
@media (max-width:760px){.ai-own{grid-template-columns:1fr}}
.ai-sec small,.ai-help{display:block;color:var(--ink-soft,#4A4541);font-size:13px;margin-top:8px;line-height:1.5}
.ai-q{margin:18px 0 8px;font-weight:700;font-size:14px}.ai-sec h4+.ai-q{margin-top:0}
.ai-chips{display:flex;flex-wrap:wrap;gap:8px}
.ai-chip{display:inline-flex;align-items:center;gap:8px;border:1.5px solid #CFCAC2;border-radius:99px;padding:7px 14px;font-size:14px;cursor:pointer;background:#fff;user-select:none;line-height:1.3}
.ai-chip input{accent-color:#A05F50;margin:0}
.ai-chip:has(input:checked){border-color:#A05F50;background:rgba(160,95,80,.1);color:#834B3F}
.ai-chip,.ai-chip *{font-weight:500!important}
.ai-chip:has(input:focus-visible){outline:2px solid #A05F50;outline-offset:2px}
.ai-times .ai-chip{min-width:74px;justify-content:center}
.ai-solo{margin-top:14px;display:flex;width:fit-content;max-width:100%}
.ai-sec .field{margin-top:18px}
.ai-stps{display:grid;grid-template-columns:repeat(2,minmax(0,300px));column-gap:48px}
.ai-stps .ai-stp:nth-child(-n+2){border-top:1px solid #E2DDD8}
@media (max-width:640px){.ai-stps{grid-template-columns:1fr}.ai-stps .ai-stp:nth-child(2){border-top:0}}
.ai-stp{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 2px;border-bottom:1px solid #E2DDD8;font-size:16px}
.ai-stp-c{display:flex;align-items:center;gap:14px}
.ai-stp-c output{min-width:22px;text-align:center;font-weight:700;font-size:16px}
.ai-stp-c button{width:38px;height:38px;border-radius:50%;border:1.5px solid #CFCAC2;background:#fff;color:#383330;font-size:20px;line-height:1;cursor:pointer;display:grid;place-items:center;padding:0}
.ai-stp-c button:hover:not(:disabled){border-color:#383330}
.ai-stp-c button:disabled{opacity:.35;cursor:not-allowed}
#ai-listing:has(input[name=ai-count]:not([value=entire]):checked) .ai-spaceq{display:none}
#ai-listing:has(input[data-ai=quiet]:not(:checked)) .ai-quiet{display:none}
#ai-listing:has(input[data-ai=selfph]:checked) .ai-path{opacity:.4;pointer-events:none}
.ai-price{margin:16px 0 0}
.ai-tree{display:flex;flex-direction:column;gap:3px;background:#F4F2EF;border:1px solid #E2DDD8;border-radius:12px;padding:14px 18px;margin:12px 0;font-size:14px}
.ai-tree span{padding-left:22px;position:relative}.ai-tree span::before{content:"";position:absolute;left:6px;top:0;bottom:50%;width:10px;border-left:1.5px solid #CFCAC2;border-bottom:1.5px solid #CFCAC2}
.ai-tree b{color:#A05F50}
.ai-ex{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:14px 0}
.ai-ex figure{margin:0}.ai-ex img{width:100%;height:auto;border:1px solid #E2DDD8;border-radius:12px;display:block;background:#fff}
.ai-ex figcaption{font-size:13px;color:var(--ink-soft,#4A4541);margin-top:6px}
.ai-out{background:#313A33;background-image:var(--grad-g);color:#F4F2EF;border-radius:18px;padding:22px 24px;margin:22px 0}
.ai-out header{display:flex;justify-content:space-between;align-items:center;gap:10px;font:400 20px var(--disp,Anton);text-transform:uppercase;letter-spacing:.02em}
.ai-out .ai-count{font:700 12px var(--body,Arial);letter-spacing:.08em;text-transform:uppercase;color:#E6C9C1}
.ai-out .ai-note{font-size:14px;opacity:.85;margin:6px 0 12px}
.ai-out textarea{width:100%;border:0;border-radius:12px;padding:14px;font:13.5px/1.55 ui-monospace,Menlo,Consolas,monospace;background:#F4F2EF;color:#383330;resize:vertical}
.ai-pv summary{cursor:pointer;list-style:none;display:inline-flex;align-items:center;gap:10px;font-weight:700;font-size:14px;color:#F4F2EF;padding:4px 0}
.ai-pv summary::-webkit-details-marker{display:none}
.ai-pv summary::after{content:"+";width:24px;height:24px;border-radius:50%;background:#A05F50;color:#fff;display:grid;place-items:center}
.ai-pv[open] summary::after{content:"–"}
.ai-pv .ai-hd,.ai-pv[open] .ai-sh{display:none}.ai-pv[open] .ai-hd{display:inline}
.ai-pv textarea{margin-top:10px}
.ai-btns{display:flex;gap:10px;align-items:center;margin:14px 0 4px;flex-wrap:wrap}
.ai-btns .btn.ghost{background:transparent!important;background-image:none!important;border:1.5px solid #E2DDD8;color:#F4F2EF}
.ai-ok{color:#cfe0c9;font-weight:700;font-size:14px}
.ai-out .vk-tip{background:rgba(244,242,239,.1);color:#F4F2EF;margin-bottom:0}
.ai-cta{display:flex;gap:20px;align-items:center;justify-content:space-between;background:#313A33;background-image:var(--grad-g);color:#F4F2EF;border-radius:18px;padding:22px 26px;margin:28px 0}
.ai-cta h3{margin:0 0 6px;color:#F4F2EF}.ai-cta p{margin:0;opacity:.9;max-width:52ch}.ai-cta .btn{flex:none}
@media (max-width:760px){.ai-ex{grid-template-columns:1fr}.ai-cta{flex-direction:column;align-items:flex-start}}
"""
s=s[:s.rfind('</style>')]+css+s[s.rfind('</style>'):]
open(P,'w').write(s); print('ai listing tool v2 ok')
