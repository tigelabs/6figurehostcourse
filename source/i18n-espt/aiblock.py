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
reg('bed',_ai.BEDS); reg('info',_ai.INFO)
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
def stp(key,lbl,mn,mx,df,hr=False,step=1,pc=False): return ('<div class="ai-stp%s">'%(' ai-hr' if hr else ' ai-pc' if pc else '')+at(lbl)+'<div class="ai-stp-c"><button type="button" class="ai-m" aria-label="−">−</button><output>%s</output><button type="button" class="ai-p" aria-label="+">+</button>'
    '<input type="hidden" data-ai="%s" value="%d" data-min="%d" data-max="%d" data-def="%d" data-step="%d"/></div></div>')%(('%02d:00'%df if hr else '%d%%'%df if pc else str(df)),key,df,mn,mx,df,step)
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
      +fld('3611','<input type="text" autocomplete="off" data-ai="addr" placeholder="Street and number, area, city, country"/><small data-t="3616">%s</small>'%A['3616'][0])+fld('3940','<input type="text" autocomplete="off" spellcheck="false" data-ai="handle" placeholder="@yourvilla"/>')+solo('precise','3924')
      +q('3612')+chips('feat',_ai.FEAT)+q('3613')+chips('ideal',_ai.IDEAL)+q('3614')+chips('vibe',_ai.VIBE)+at('3617','small','ai-help'))
 +sec('3618','<div class="ai-stps">'+stp('guests','3623',1,10,4)+stp('bedrooms','3624',0,10,1)+stp('beds','3625',1,5,1)+stp('baths','3626',1,5,1)+'</div>'+q('3917')+oradios('bed',_ai.BEDS,'queen')+solo('privbath','3627'))
 +sec('3918','<div class="ai-stps">'+stp('rguests','3919',1,4,2)+'</div>'+'<div class="ai-chips ai-solo">'+''.join('<label class="ai-chip"><input type="checkbox" data-ai="%s" data-en="yes" checked/>%s</label>'%(k,at(i)) for k,i in [('rbath','3920'),('rlock','3921')])+'</div>'+at('3922','small','ai-help'),'ai-roomsec')
 +sec('3628',amen)
 +sec('3629',q('3681')+chips('dev',_ai.SAFE_DEV)+q('3680')+chips('cons',_ai.SAFE_CONS)+q('3679')+chips('has',_ai.SAFE_HAS)+q('3923')+chips('info',_ai.INFO))
 +sec('3630',radios('book',[('3631','instant','Instant Book (all bookings are automatically approved)'),('3634','track','Instant Book only for guests with a good track record'),('3632','request','Review all booking requests')])
      +'<div class="vk-tip ai-price">'+at('3633')+'</div>'+q('3687')
      +'<div class="ai-g2">'+fld('3934','<input type="text" autocomplete="off" data-ai="clean1" placeholder="Rp 300,000"/>')+'<div class="ai-roomf">'+fld('3935','<input type="text" autocomplete="off" data-ai="clean2" placeholder="Rp 100,000"/>')+'</div></div>'+at('3939','small','ai-help')
      +'<div class="ai-stps ai-stps-t ai-disc">'+stp('weekly','3636',0,40,15,step=5,pc=True)+stp('monthly','3637',0,60,30,step=5,pc=True)+stp('weekend','3936',0,40,0,step=5,pc=True)+'</div>'
      +'<div class="ai-chips">'+''.join('<label class="ai-chip"><input type="checkbox" data-ai="%s" data-en="yes" checked/>%s</label>'%(k,at(i)) for k,i in [('promo','3638'),('notop','3937'),('nolast','3938')])+'</div>')
 +sec('3639','<div class="ai-stps ai-stps-t">'+stp('cin','3640',11,18,15,True)+stp('cout','3641',9,13,11,True)+'</div>'+q('3642')
      +radios('self',[('3643','smart','Smart lock'),('3644','lockbox','Lockbox'),('3645','keypad','Keypad'),('3646','host','We meet the guests in person')])
      +'<div class="ai-g2 ai-g4">'+''.join(fld(i,'<input type="text" autocomplete="off" spellcheck="false" data-ai="%s"/>'%k) for k,i in [('lockloc','3929'),('lockcode','3930'),('wifin','3931'),('wifip','3932')])+'</div>'+at('3933','small','ai-help')
      +q('3925')+radios('inter',[('3926','app','Not available in person; guests message us through the Airbnb app'),('3927','person','Available in person when needed; guests message us through the Airbnb app first'),('3928','live','We live on the property and are around; guests can also message us through the Airbnb app')]))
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
function syncStp(e){var o=e.parentNode.querySelector('output');if(o)o.textContent=e.closest('.ai-hr')?hh(e.value):e.closest('.ai-pc')?e.value+'%':e.value}
function load(){els.forEach(function(e){var k=e.getAttribute('data-ai');if(st[k]===undefined)return;if(e.type==='radio')e.checked=(st[k]===e.value);else if(e.type==='checkbox')e.checked=!!st[k];else{e.value=st[k];if(e.type==='hidden')syncStp(e)}})}
function saveSt(){try{localStorage.setItem(AK,JSON.stringify(st))}catch(e){}}
function v(k){var e=root.querySelector('[data-ai="'+k+'"]');return e?String(e.value||'').trim():''}
function on(k){var e=root.querySelector('[data-ai="'+k+'"]');return !!(e&&e.checked)}
function rv(n){var e=root.querySelector('input[name="ai-'+n+'"]:checked');return e?e.value:''}
function rl(n){var e=root.querySelector('input[name="ai-'+n+'"]:checked');return e?e.getAttribute('data-en'):''}
function list(p){return [].slice.call(root.querySelectorAll('input[data-ai^="'+p+':"]:checked')).map(function(e){return e.getAttribute('data-en')})}
function rules8(shared){var ta=document.querySelector('textarea[data-edit="'+(shared?'house-rules-shared':'house-rules')+'"]');return ta?ta.value.trim():''}
function build(){var L=[],add=function(l,x){if(x)L.push('- '+l+': '+x)},NA='not chosen: make the most reasonable choice and list it as an assumption',TPL=__TPL__,cnt=rv('count')||'entire',many=cnt!=='entire',lang=rl('lang')||'English',pk=st.pick,pl=function(n,w){return n+' '+w+(n==='1'?'':'s')};
 L.push('Please use my browser to create my Airbnb listing'+(many?'s':'')+'. I am already logged in to Airbnb.','',
 'AUTONOMY (most important)',
 '- Do not stop to ask me questions. If something is missing or unclear, make the most reasonable choice, write it down, and list every assumption in the final summary.',
 '- Stop only for: entering payment or ID details, accepting terms, or a contradiction that would change the number of listings.',
 '- Create new listings at https://www.airbnb.com/become-a-host. Ignore any existing drafts.',
 '- You have my permission to click Publish on '+(many?'all listings':'the listing')+' without asking me, as long as you set each one to Unlisted immediately after.',
 '- Accept Airbnb\'s map pin for the address; just mention it in the checklist.',
 '- Never enter payment or ID details and never accept terms for me.',
 '- Write the title and all texts in '+lang+'.','',
 'ORDER OF WORK (follow exactly)',
 '1. Research the location and prices.',
 '2. Create '+(many?'all listings':'the listing')+' up to the Publish screen.',
 '3. Publish each one, then immediately set it to Unlisted.',
 '4. Fill in all post-publish sections on every listing (description sections, house rules, guest safety, property info, check-in instructions, Wi-Fi, all amenities, pricing, fees and discounts, photo tour).',
 '5. FINAL REVIEW: open each listing in the editor and in the guest view, compare every field with this prompt (type, guests, beds, baths, title, descriptions, amenities, house rules, safety, check-in, cancellation, price, cleaning fee, discounts, photo order, photo tour, status Unlisted), and fix anything that differs.',
 '6. Report the review as a table: one row per listing, one column per field, marked OK, Fixed or Missing, with links.','',
 'LISTINGS TO CREATE');
 var roomL=['- Every bedroom subfolder in my photos folder (for example "Bedroom 1", "Bedroom 2") is one room listing.'];
 if(cnt==='entire')L.push('- One listing for the entire property.');
 else if(cnt==='rooms')L.push.apply(L,['- One listing per room.'].concat(roomL));
 else L.push.apply(L,['- One listing for the entire property, plus one listing per room.'].concat(roomL));
 L.push('','THE PROPERTY');var sub=list('sub')[0];
 add('Which best describes the place',(rl('type')||NA)+(sub?' (more specific: '+sub+')':''));
 if(!many)add('Type of place guests will have',rl('space')||NA);
 add('Address',v('addr')||'not given: use the address already in my Airbnb account; if there is none, stop and ask me');
 add('Show precise location',on('precise')?'on':'off');
 var bed=rl('bed');
 add((many?'Entire property':'Basics'),pl(v('guests'),'guest')+', '+pl(v('bedrooms'),'bedroom')+', '+pl(v('beds'),'bed')+(bed?' ('+bed.toLowerCase()+(+v('bedrooms')>1?' in each bedroom':'')+')':'')+', '+pl(v('baths'),'bathroom')+(on('privbath')?' (private en-suite, one per bedroom)':''));
 if(many){add('Each room listing',pl(v('rguests'),'guest')+', '+(bed?bed.toLowerCase().replace(/^two /,'2 ').replace(/^(?!2 )/,'1 '):'its own bed(s)')+(on('rbath')?', 1 private attached bathroom':', shared bathroom')+(on('rlock')?', lockable door':''));
  L.push('- Bathrooms: match the bathroom folders to the bedrooms by number (Bathroom 1 = Bedroom 1, and so on). If a room has no bathroom folder, use the bathroom photo inside that room\'s folder.')}
 add('Standout features',list('feat').join(', '));add('Ideal for',list('ideal').join(', '));add('Vibe and style',list('vibe').join(', '));
 add('Amenities',list('amen').join(', '));if(list('amen').length)L.push('- Every amenity listed above exists, even if it is not in the photos.');
 L.push('','GUEST SAFETY AND PROPERTY INFO');add('Safety devices',list('dev').join(', ')||'none');add('Safety considerations',list('cons').join(', ')||'none');
 add('Does the place have any of these',list('has').join(', ')||'no exterior security camera, no noise monitor, no weapons');
 var inf=list('info');add('Property info',['Guests must climb stairs: '+(inf.indexOf('Guests must climb stairs')>=0?'yes':'no'),'Potential for noise: '+(inf.indexOf('Potential for noise')>=0?'yes':'no')].concat(inf.filter(function(x){return !/stairs|noise/.test(x)})).join(' | '));
 L.push('','PHOTOS');
 if(on('selfph'))L.push('- I will upload the photos myself. Skip the photos, upload nothing, and list it in the checklist.');
 else{L.push('- My photos are in '+(v('path')?'this folder on my computer: '+v('path'):(pk?'a folder called "'+pk.name+'" on my computer':'a folder on my computer (not given: look in my Pictures folder; if you can\'t find it, skip the photos and list it in the checklist)')));
  if(pk&&pk.subs.length)L.push('- Its subfolders: '+pk.subs.map(function(x){return x[0]+' ('+x[1]+' photo'+(x[1]===1?'':'s')+')'}).join(', ')+'.');
  L.push('- Each subfolder is one space (bedroom, bathroom, kitchen, living room, outside). Inside each folder the best photo comes first.',
  '- Start with the strongest photo as the cover (usually the view, the pool or the living area), then follow a natural walk through the place, and use the folder names to put each photo in the right room of Airbnb\'s photo tour.');
  if(many)L.push('- For each room listing, use that room\'s folder and its bathroom first, then the shared spaces.')}
 var inter=rl('inter')||'Not available in person; guests message us through the Airbnb app';
 L.push('','WHAT YOU WRITE FOR ME',
 '- First research the location: look up the address on a map and find what is nearby and worth mentioning (beach, city centre, restaurants, cafés, supermarket, coworking spaces, transport, landmarks), with walking or driving times. Only use places you actually found.',
 '- Title: write 10 simple options and pick the best one within Airbnb\'s character limit. Simple means plain words a guest understands at a glance: the type of place + 1 or 2 standout features + the area, for example "Villa with Pool near Seseh Beach" or "Private Room in Villa with Pool, Seseh". No poetic or made-up words, no brand-style names, no emojis, no symbols like | or ✦, no all caps, and at most one adjective. Show me the other 9 in your summary.'+(many?' Each listing gets its own simple title (for room listings, say it is a private room, for example "Private Room with Bathroom in Pool Villa, Seseh").':''),
 '- Highlights: choose the 2 that fit best.',
 '- Descriptions: follow MY DESCRIPTION TEMPLATE below exactly (same sections, same order, same sentences), and replace every [bracket] with the real details. Fill the Airbnb fields like this: DESCRIPTION goes in the Listing description (keep it within 500 characters: shorten sentences rather than drop them), THE SPACE goes in Your property, GUEST ACCESS in Guest access, DURING YOUR STAY in Interaction with guests ('+inter+'), and OTHER THINGS TO NOTE in Other details to note.',
 '- '+(v('handle')?'Use "'+v('handle')+'" after the @ in the first line.':'I have no Instagram handle: leave out the "@ [...]" part of the first line.'),
 '- For the entire-property listing, adapt the template: the whole property is private, so leave out the sentences about sharing with other guests and describe all rooms, bathrooms and shared spaces as theirs.',
 '- For the nearby places in "Located in…" and "It sits between…", use the places you found in your location research.',
 '- Leave out a sentence only when it does not apply at all (for example no pool), and never invent amenities, brands or services I did not give you (daily cleaning, mattress brand, water filter): if you have no detail for an optional sentence, drop it.',
 '- Keep it honest: only describe what is in my details or what you can see in the photos.',
 '','MY DESCRIPTION TEMPLATE (write it in '+lang+')',TPL,
 '','PRICE (fixed rules, no guessing)',
 '- Nightly price: search Airbnb for similar listings near the address (same type of place, number of guests and bedrooms) for a few dates in the coming weeks, and set the base price slightly below the average of the well-reviewed ones. Use the currency of my Airbnb account. In the summary, show the listings you compared.');
 var c1=v('clean1'),c2=v('clean2');
 add('Cleaning fee',(c1||'normal for the area')+(many?' (entire property), '+(c2||'normal for the area')+' (each room)':''));
 L.push('- Weekly discount '+v('weekly')+'%, monthly discount '+v('monthly')+'%, weekend adjustment '+v('weekend')+'%, new listing promotion '+(on('promo')?'on':'off')+'.');
 var off=[];if(on('notop'))off.push('the top-rated guest discount');if(on('nolast'))off.push('last-minute discounts');if(off.length)L.push('- Turn off '+off.join(' and ')+'.');
 L.push('','BOOKING AND CHECK-IN');
 add('Booking',rl('book')||'Instant Book');add('Check-in from',hh(v('cin')));add('Checkout before',hh(v('cout')));add('Check-in method',rl('self')||NA);
 var ph=function(x,d){return v(x)||'['+d+']'};
 add('Check-in instructions',rv('self')==='host'?'we meet the guests at the property':(rl('self')||'Lockbox')+': '+ph('lockloc','location')+', code '+ph('lockcode','code'));
 add('Wi-Fi',ph('wifin','network')+' / '+ph('wifip','password'));
 L.push('','HOUSE RULES');
 add('Pets',on('pets')?'allowed':'not allowed');add('Events',on('events')?'allowed':'not allowed');add('Smoking, vaping and e-cigarettes',on('smoke')?'allowed':'not allowed');
 add('Quiet hours',on('quiet')?hh(v('qfrom'))+' to '+hh(v('qto')):'none');add('Commercial photography and filming',on('photo')?'allowed':'not allowed');
 var ex=list('rule');['own1','own2','own3'].forEach(function(k){var x=v(k);if(x)ex.push(x)});
 if(on('rules8')){var hr=rules8(cnt==='rooms');if(hr)ex.push(hr)}
 var exl=[];ex.forEach(function(x){x.split('\n').forEach(function(y){y=y.replace(/^\s*[-•*]\s*/,'').trim();if(y)exl.push('  '+y)})});
 if(exl.length)L.push('- Additional rules (write them in the house rules, short and friendly; fill in anything in [brackets] from the details above; leave out anything that repeats or contradicts the rules above, the choices above win):\n'+exl.join('\n'));
 L.push('','CANCELLATION POLICY','- '+(rl('cancel')||'Moderate'),'','FINAL SUMMARY',
 '- The review table from step 6.',
 '- All assumptions you made.',
 '- The 10 title options per listing, the price and the listings you compared.',
 '- A checklist of what I still need to do myself: check the map pin, fill in any [placeholders], verification and payout'+(on('selfph')?', upload the photos':'')+(cnt==='both'?', connect the calendars (or a channel manager) so a booking on one listing blocks the others':'')+', and check every detail (especially the price) before I switch the listing'+(many?'s':'')+' from Unlisted to Listed.');
 
out.value=L.join('\n');
 var n=[v('addr'),list('feat').length,list('ideal').length,list('vibe').length,list('amen').length,on('selfph')||v('path')||st.pick].filter(function(x){return !!x}).length;
 var ce=root.querySelector('.ai-count');if(ce)ce.textContent=n+' / 6 '+((root.querySelector('[data-t="3670"]')||{}).textContent||'');}
function store(e){var k=e.getAttribute('data-ai');st[k]=e.type==='checkbox'?e.checked:e.value;saveSt()}
els.forEach(function(e){if(e.type==='hidden')return;e.addEventListener(e.type==='checkbox'||e.type==='radio'?'change':'input',function(){
 var g=e.closest('[data-single]');if(g&&e.checked)[].slice.call(g.querySelectorAll('input')).forEach(function(x){if(x!==e&&x.checked){x.checked=false;store(x)}});
 store(e);build()})});
[].slice.call(root.querySelectorAll('.ai-stp')).forEach(function(w){var h=w.querySelector('input[type=hidden]');function set(n){var mn=+h.getAttribute('data-min'),mx=+h.getAttribute('data-max');n=Math.max(mn,Math.min(mx,n));h.value=n;syncStp(h);
 w.querySelector('.ai-m').disabled=n<=mn;w.querySelector('.ai-p').disabled=n>=mx;store(h);build()}
 w.querySelector('.ai-m').addEventListener('click',function(){set(+h.value-(+h.getAttribute('data-step')||1))});w.querySelector('.ai-p').addEventListener('click',function(){set(+h.value+(+h.getAttribute('data-step')||1))});w._set=set});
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
js=js.replace('__TPL__',json.dumps(open('/home/claude/nl/desc_template.txt').read().strip(),ensure_ascii=False).replace('</','<\\/'))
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
.ai-g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 14px}.ai-g2 .field{margin-top:14px}.ai-g4{margin-top:6px}
#ai-listing:has(input[name=ai-count][value=entire]:checked) .ai-roomsec,#ai-listing:has(input[name=ai-count][value=entire]:checked) .ai-roomf{display:none}
.ai-disc{margin-top:16px!important}
.ai-own{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.ai-l-ph,.ai-l-sub{display:none}
.ai-pick{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:14px}.ai-pickb{cursor:pointer;margin:0}.ai-picked{font-weight:700;color:#A05F50;font-size:14px}
.ai-stps.ai-stps-t{display:flex;flex-wrap:wrap;gap:10px 44px;margin:4px 0 6px}
.ai-stps-t .ai-stp,.ai-stps-t .ai-stp:nth-child(-n+2){border:0!important;padding:4px 0;justify-content:flex-start;gap:16px}
.ai-quiet .ai-stps-t{margin-top:12px}
@media (max-width:760px){.ai-own,.ai-g2{grid-template-columns:1fr}}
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
