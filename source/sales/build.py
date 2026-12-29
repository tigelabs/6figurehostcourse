"""Builds the public sales pages and the home page into the site's public/ folder.

  python3 source/sales/build.py   (edit the texts in this file, then run it)

Pages: /  /course/  /course/start/  /course/owner/  /course/nomad/  /barcelona/  /bali/  /calculator/
The course pages come from base_body.html (the landing page designed in Claude Design).
"""
import os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'public')
BASE = open(os.path.join(HERE, 'base_body.html'), encoding='utf-8').read()
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Anton&amp;family=Arimo:ital,wght@0,400;0,700;1,400&amp;family=Libre+Baskerville:ital,wght@0,400;1,400&amp;family=Pinyon+Script&amp;display=swap" rel="stylesheet">'

NAV = '''<nav class="nav" aria-label="Main">
<div class="in">
<a class="logo" href="/" aria-label="Rental Insiders home"><span class="sc">Rental</span><span class="dp">Insiders</span></a>
<ul>
<li><a href="/freemasterclass/">Free Masterclass</a></li>
<li><a href="/our-story/"{s}>Our story</a></li>
<li><a href="/course/"{c}>Course</a></li>
<li class="dd"><details><summary>Add-ons</summary>
<ul class="dd-menu">
<li><a href="/calculator/"{k}>Profit Calculator</a></li>
<li><a href="/barcelona/"{b}>Barcelona guide</a></li>
<li><a href="/bali/"{i}>Bali guide</a></li>
</ul></details></li>
<li><a href="/contact/"{t}>Contact</a></li>
</ul>
<script>document.addEventListener('click',function(e){{var d=document.querySelector('.nav .dd details');if(d&&d.open&&!d.contains(e.target))d.open=false}});document.addEventListener('keydown',function(e){{var d=document.querySelector('.nav .dd details');if(e.key==='Escape'&&d&&d.open){{d.open=false;d.querySelector('summary').focus()}}}});</script>
<div class="nav-cur" data-o="cur" role="radiogroup" aria-label="Currency"><button type="button" data-cur="eur" role="radio" aria-checked="false">€ EUR</button><button type="button" data-cur="usd" role="radio" aria-checked="false">$ USD</button></div>
<a class="login" href="/hostcourse/login">Access <span class="lg-x">your course</span></a>
</div>
</nav>'''

FOOT = '''<footer class="foot">
<div class="in">
<span>© 2026 Daniel &amp; Farah · Passion to profit LLC. All rights reserved.</span>
<span class="flinks"><a href="/course/">Course</a><a href="/barcelona/">Barcelona guide</a><a href="/bali/">Bali guide</a><a href="/calculator/">Profit Calculator</a><a href="/our-story/">Our story</a><a href="/contact/">Contact</a><a href="/privacy">Privacy policy</a><a href="mailto:contact@rentalinsiders.site">contact@rentalinsiders.site</a><a href="https://www.instagram.com/rentalinsiders/" target="_blank" rel="noopener">Instagram @rentalinsiders</a></span>
</div>
</footer>'''


import hashlib
def _cssv():
    h = hashlib.sha1()
    for n in ('base.css', 'extra.css', 'home.css'):
        h.update(open(os.path.join(HERE, n), 'rb').read())
    return h.hexdigest()[:10]
CSSV = _cssv()

def page(path, title, desc, body, active='', foot=True):
    nav = NAV.format(c=' aria-current="page"' if active == 'course' else '', b=' aria-current="page"' if active == 'barcelona' else '',
                     i=' aria-current="page"' if active == 'bali' else '', k=' aria-current="page"' if active == 'calculator' else '', t=' aria-current="page"' if active == 'contact' else '', s=' aria-current="page"' if active == 'story' else '')
    if path.strip('/') and path.strip('/') not in ('contact', 'our-story'):
        nav = ''  # landing pages: no menu, so nothing pulls visitors away from the offer
    doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:image" content="https://rentalinsiders.site/assets/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://rentalinsiders.site/assets/share.jpg">
%s
<link rel="stylesheet" href="/assets/sales.css?v=__CSSV__">
<script src="/assets/offer.js?v=14" defer></script>
</head>
<body>
<div class="pg">
%s
%s
%s
</div>
</body>
</html>
''' % (html.escape(title), html.escape(desc), html.escape(title), html.escape(desc), FONTS, nav, body, FOOT if foot else '')
    doc = doc.replace('__CSSV__', CSSV)
    d = os.path.join(OUT, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(doc)
    return len(doc)


def sub(s, old, new, count=1):
    assert old in s, 'not found: ' + old[:80]
    return s.replace(old, new, count)


# ---------------------------------------------------------------- course pages
OFFERBAR_HTML = """<div class="bar obar">
<div class="in">
<p data-o="bar" class="bar-val">The full course + host starter kit: total value <s>$686</s> <b class="bar-now">$343</b></p>
<span class="cd sm" data-o="countdown"></span>
<a href="/checkout" data-o="barbtn">Get the course</a>
<div class="bar-cur" data-o="cur" role="radiogroup" aria-label="Currency"><button type="button" data-cur="eur" role="radio" aria-checked="false">€ EUR</button><button type="button" data-cur="usd" role="radio" aria-checked="false">$ USD</button></div>
</div>
</div>
"""
VALUE_STACK = """<div class="buy vstack">
<p class="vs-h">What it’s worth</p>
<ul class="vs">
<li><span>Rental Insiders Course, 13 lessons</span><b data-o="vs" data-v="297">$343</b></li>
<li><span>Profit &amp; ROI Calculator</span><b data-o="vs" data-v="97">$97</b></li>
<li><span>Host starter kit: contracts, checklists, templates</span><b data-o="vs" data-v="150">$150</b></li>
<li><span>Landlord scripts, pitch brochure and AI prompts</span><b>included</b></li>
</ul>
<p class="vs-tot"><span>Total value</span><b data-o="vs" data-v="544">$544</b></p>
<p class="vs-you">Your price: <b data-o="price">$343</b></p>
<a class="cta" href="#pricing">Choose how you pay</a>
</div>"""
PRICING = """<div class="pricing" id="pricing">
<p class="pr-head" data-o="headline" hidden></p>
<div class="cd" data-o="countdown"></div>
<div class="curt"><span>Choose your currency</span><div class="cur" data-o="cur" role="radiogroup" aria-label="Currency"><button type="button" role="radio" data-cur="eur">€ EUR</button><button type="button" role="radio" data-cur="usd">$ USD</button></div></div>
<div class="pr-cards">
<div class="pr-card best"><span class="pr-badge">Best value</span>
<h3>One-time payment</h3>
<p class="pr-was" data-o="was1"></p>
<p class="pr-now" data-o="now1">$343</p>
<p class="pr-sub">The lowest total price.</p>
<p class="pr-save" data-o="save">Lifetime access, no subscription</p>
<ul class="ticks"><li><span>Lifetime access to the course</span></li><li><span>Profit Calculator + host starter kit included (value <span data-o="vs" data-v="247">$247</span>)</span></li><li><span>All future updates</span></li></ul>
<a class="cta" href="/checkout" data-buy="One-time payment">One-time payment</a>
</div>
<div class="pr-card">
<h3>Split pay</h3>
<p class="pr-was" data-o="was2"></p>
<p class="pr-now" data-o="now2">3 × $114</p>
<p class="pr-sub" data-o="tot2">$342 total, paid monthly</p>
<p class="pr-save pr-save2" data-o="split-note">Start today, pay in 4 months</p>
<ul class="ticks"><li><span>Lifetime access to the course</span></li><li><span>Profit Calculator + host starter kit included (value <span data-o="vs" data-v="247">$247</span>)</span></li><li><span>All future updates</span></li></ul>
<a class="cta ghost" href="/checkout?plan=split" data-buy="Split pay">Split pay</a>
</div>
</div>
<p class="pr-note">Secure payment by Stripe. Digital product, no refunds after purchase.</p>
<p class="pr-old"><b>Bought our guide before?</b> You get the new course for free. <a href="/hostcourse/login">Log in with your access code</a>, or write to <a href="mailto:contact@rentalinsiders.site">contact@rentalinsiders.site</a> if you can’t find it.</p>
</div>"""
OLD_BUYERS_FAQ = '<details><summary>I bought your guide before. Do I have to pay again?</summary><p>No. Everyone who bought our guide gets the new course for free. Log in with the access code you already have, or write to <a href="mailto:contact@rentalinsiders.site">contact@rentalinsiders.site</a> and we’ll send it to you.</p></details>\n'
def course_base():
    s = BASE
    s = re.sub(r'<div class="bar">.*?</div>\n</div>\n', lambda m: OFFERBAR_HTML, s, count=1, flags=re.S)
    s = sub(s, '<span class="pill">Now an interactive guide + host starter kit</span>', '<span class="pill">Interactive course + host starter kit</span>')
    s = sub(s, '<p class="lead">The step-by-step system to build a profitable, legal rental business, even without owning property.</p>', '<p class="lead">The step-by-step system to build a profitable, legal rental business (with or without owning property).</p>')
    s = s.replace('href="#offer"', 'href="/checkout"')
    s = s.replace('Get instant access for $149', '<span data-o="cta">Get instant access for $343</span>')
    s = re.sub(r'<div class="buy">.*?</div>\n</div>\n</div>', lambda m: VALUE_STACK + '\n</div>\n' + PRICING + '\n</div>', s, count=1, flags=re.S)
    s = s.replace('<details open><summary>When do I get access?</summary>', OLD_BUYERS_FAQ + '<details open><summary>When do I get access?</summary>', 1)
    s = re.sub(r'<img class="photo" src="/assets/sales/c9292e2a0b9965c2ce6ed45ed6d0dd7b.webp"[^>]*>\n', '', s, count=1)
    s = s.replace('<div class="stage">', '<div class="stage mk">', 1)
    s = s.replace('<div class="base"></div>\n</div>\n</div>\n</div>\n</header>', '<div class="base"></div>\n</div>\n<figure class="tabk"><div class="ipad"><img src="/assets/sales/kit-ipad.webp" width="1024" height="768" alt="The host starter kit inside the course on an iPad: launch roadmap, must-have tools, decision-making matrix and the profit calculator"></div></figure>\n</div>\n</div>\n</header>', 1)
    s = sub(s, '<video src="/assets/sales/0c82ae4341b1f2fc221c4fe50e96a4f3.mp4" poster="/assets/sales/52df027710a89acb2f932c71a4329f54.webp"', '<video src="/assets/sales/course-tour.mp4" poster="/assets/sales/course-tour.webp"')
    s = sub(s, 'aria-label="A scroll through the guide: the start page, a chapter, the launch roadmap, the setup checklist and the profit calculator"', 'aria-label="A scroll through the course: the start page, a lesson, the launch roadmap, the profit calculator and the host starter kit"')
    # the welcome video is not recorded yet: show Farah and Daniel instead of a placeholder
    s = re.sub(r'<div class="video">.*?</div>\n', '<img src="/assets/sales/us.webp" alt="Farah and Daniel together" style="width:100%;aspect-ratio:4/5;object-fit:cover">\n', s, count=1, flags=re.S)
    s = sub(s, 'This guide is built from that kind of knowledge.', 'This course is built from that kind of knowledge.')
    s = sub(s, '<span class="sc b">Not an ebook</span><span class="dp">A guide you work inside</span>', '<span class="sc b">Not an ebook</span><span class="dp">A course you work inside</span>')
    s = s.replace('inside the guide', 'inside the course').replace('Inside the guide', 'Inside the course')
    s = sub(s, '<h3 class="dp3">The interactive Rental Insiders Guide</h3>', '<h3 class="dp3">The interactive Rental Insiders Course</h3>')
    s = sub(s, '<li><span>Profit and ROI calculators for arbitrage, ownership and leasehold</span></li>\n</ul></div>',
            '<li><span>Profit and ROI calculators for arbitrage, ownership and leasehold</span></li>\n</ul></div>\n<div><h3 class="dp3">Coming soon</h3>\n<ul class="ticks">\n<li><span>Barcelona and Bali Host Guides, to add to your course</span></li>\n</ul></div>')
    s = re.sub(r'<details><summary>Can I get an invoice\?</summary>.*?</details>\n', '', s, count=1, flags=re.S)
    s = re.sub(r'<details><summary>Do you offer refunds\?</summary>.*?</details>', '<details><summary>Do you offer refunds?</summary><p>As this is a digital product, no refunds can be given after purchase. By making a purchase you accept this.</p><p>An exception can be made when you accidentally purchase it twice with the same email address. Write to <a href="mailto:contact@rentalinsiders.site">contact@rentalinsiders.site</a> and tell us which email you used.</p></details>', s, count=1, flags=re.S)
    s = sub(s, '<details open><summary>When do I get access?</summary><p>Right after checkout. You can start the first lesson the same minute.</p></details>',
            '<details open><summary>When do I get access?</summary><p>Right after checkout. You see your personal access code on the screen, you are logged in, and we email you the code too. You can start the first lesson the same minute, on up to 5 devices.</p></details>')
    s = re.sub(r'<footer class="foot">.*?</footer>\n?', '', s, count=1, flags=re.S)
    return s


HOME_NOTES_SRC = open(os.path.join(HERE, 'home_body.html'), encoding='utf-8').read()


STORY_MOSAIC = '<div class="pics mosaic">\n<figure class="m-couch"><img src="/assets/canvas/448c86283a913d760f37c98877c4eaa2.webp" width="1080" height="1440" alt="The couch Farah slept on, hidden behind a beach blanket" loading="lazy"></figure>\n<div class="m-col"><p class="m-note"><span>Where it started</span>From sleeping on the couch behind a beach blanket and subletting my own bedroom…</p><figure class="m-farah"><img src="/assets/sales/story-farah.webp" width="384" height="684" alt="Farah leaning on the terrace of our rooftop apartment in Barcelona at sunset" loading="lazy"></figure></div>\n<figure class="m-roof"><img src="/assets/sales/story-rooftop.webp" width="672" height="600" alt="Two deck chairs and a barbecue on our rooftop terrace in Barcelona, under string lights" loading="lazy"></figure>\n<figure class="m-bali"><img src="/assets/sales/story-bali.webp" width="1080" height="628" alt="The courtyard of our villa in Bali: a thatched awning, a built-in bench with cushions and a plunge pool" loading="lazy"><figcaption>…to today: multiple properties around the world.</figcaption></figure>\n</div>'

SCRUB_JS = """<script>
// Demo videos: on a computer they play while the pointer is over them; scrolling over them moves the video forward or back.
[].forEach.call(document.querySelectorAll('[data-scrubzone]'),function(z){var v=z.querySelector('video[data-scrub]');if(!v)return;var over=false,idle=null;
function play(){var p=v.play();if(p&&p.catch)p.catch(function(){})}
// Start buffering a little before the video comes into view, so it is ready on hover.
if('IntersectionObserver' in window){new IntersectionObserver(function(es,o){if(es[0].isIntersecting){v.preload='auto';o.disconnect()}},{rootMargin:'400px 0px'}).observe(z);
// Phones and tablets have no hover: play while at least half the video is on screen.
if(matchMedia('(hover: none)').matches&&!matchMedia('(prefers-reduced-motion: reduce)').matches)new IntersectionObserver(function(es){es[0].intersectionRatio>=.5?play():v.pause()},{threshold:[0,.5]}).observe(z)}
z.addEventListener('mouseenter',function(){over=true;play()});z.addEventListener('mouseleave',function(){over=false;clearTimeout(idle);v.pause()});
z.addEventListener('click',function(){v.paused?play():v.pause()});
z.addEventListener('wheel',function(e){if(!v.duration)return;var d=e.deltaY*(e.deltaMode===1?16:1),t=v.currentTime+d*0.02;
if((d<0&&v.currentTime<=0.05)||(d>0&&v.currentTime>=v.duration-0.05))return;
e.preventDefault();v.pause();v.currentTime=Math.max(0,Math.min(v.duration-0.01,t));clearTimeout(idle);idle=setTimeout(function(){if(over)play()},900)},{passive:false});});
</script>"""


def vtab(src, poster, label):
    return ('<figure class="tab vtab" data-scrubzone><div class="ipad"><video src="%s" poster="%s" muted loop playsinline preload="metadata" data-scrub aria-label="%s"></video></div>'
            '<figcaption>Hover to see it in action, scroll to move through it.</figcaption></figure>') % (src, poster, label)


def demo_videos(s):
    """Course variants: same iPad demo videos as the designed course page (2026-11-24)."""
    s = re.sub(r'<figure class="shot"><img src="/assets/sales/32cd20fd9b83435046416700bcd794db.webp"[^>]*></figure>',
               lambda m: vtab('/assets/sales/launch-roadmap.mp4?v=2', '/assets/sales/launch-roadmap.webp', 'The launch roadmap inside the course: your hosting plan, the questions that adapt it to your situation, and the weekly tasks'), s, count=1)
    s = re.sub(r'<figure class="shot"><img src="/assets/sales/269a1d817ac08fda791d377cf99c7bc6.webp"[^>]*></figure>',
               lambda m: vtab('/assets/sales/setup-checklist.mp4?v=2', '/assets/sales/setup-checklist.webp', 'The full setup checklist inside the course: filters for must-have, recommended and nice to have, the estimated budget, and each room with items, quantities and prices'), s, count=1)
    s = re.sub(r'<figure class="tab"><div class="ipad"><img src="/assets/sales/91704d75617ebd52941e0ad615df6340.webp"[^>]*></div>.*?</figure>',
               lambda m: vtab('/assets/sales/calculator-demo-v2.mp4?v=2', '/assets/sales/calculator-demo-v2.webp', 'A walk through the profit and ROI calculator: business expenses, the rental arbitrage numbers, the occupancy table, the 5-year profit and the break-even chart'), s, count=1, flags=re.S)
    s = re.sub(r'<img src="/assets/sales/eead1ca9095a1ffcb644315184a39f62.webp"[^>]*>', lambda m: STORY_MOSAIC, s, count=1)
    s = s.replace('<div class="curt">', '<div class="prmock"><img src="/assets/course-mockup-wide.webp?v=1" width="1540" height="1050" alt="The Rental Insiders Course on a laptop, tablet and phone" loading="lazy"></div>\n' + '<div class="curt">', 1)
    s = s.replace('<span class="sc b">Before you sign</span><span class="dp">Run the numbers on a place</span>', '<span class="sc b">Our favorite tool</span><span class="dp">Run the numbers on a place</span>', 1)
    return s + '\n' + SCRUB_JS

VARIANTS = {
    'course': dict(
        title='Rental Insiders Course · Build a profitable rental business', desc='The step-by-step course by Daniel & Farah to build a profitable, legal rental business, even without owning property.'),
    'course/start': dict(
        title='Start a rental business without owning property · Rental Insiders Course',
        desc='Rental arbitrage and co-hosting, step by step: start a profitable rental business without buying property, even on a small budget.',
        pill='For beginners · no property needed',
        lead='Start a profitable rental business <b>without buying property</b>, with rental arbitrage or co-hosting, even on a small budget.',
        ticks=['<b>Pick the model that fits your budget.</b> Co-hosting needs almost no money; rental arbitrage needs a deposit, the first rent and furniture.',
               '<b>Get a landlord to say yes</b> with our exact scripts, pitch and follow-up messages.',
               '<b>Know if a place makes money before you sign</b> with the built-in profit and ROI calculator.'],
        sound=['You would love to start a rental business, but <b>buying property is not an option</b> for you right now.',
               'You keep hearing about rental arbitrage and co-hosting, but <b>you don’t know where to start</b> or if it is legal.',
               'You are afraid of <b>signing a lease that doesn’t pay off.</b>',
               'You want a <b>clear, step-by-step plan</b>, not a hundred tips from social media.'],
        first_qa='“I don&#x27;t own any property.”',
        photo=('/assets/sales/hero-bedroom.webp', 'A bright bedroom in one of our rentals: a teak bed with white linen and a woven pendant lamp')),
    'course/owner': dict(
        title='Turn your property into a 5-star rental · Rental Insiders Course',
        desc='Already own an apartment, a house or a spare room? Turn it into a profitable short- or mid-term rental that runs with systems, not with your evenings.',
        pill='For property owners',
        lead='Turn the property you already own into a <b>5-star rental that earns more</b>, and runs with systems instead of your evenings and weekends.',
        ticks=['<b>Run the numbers</b> on short-term, mid-term and long-term before you decide, with the ownership calculator.',
               '<b>Set it up and list it so it books itself:</b> what to buy, what to skip, and a listing that sells.',
               '<b>Hand off the day-to-day</b> to a cleaner, a manager and automated messages you set up once.'],
        sound=['You own an apartment, a house or a spare room, and <b>you know it could earn more</b> than it does now.',
               'You worry about <b>guests damaging the place</b> or about the local rules.',
               'You don’t want a second job: you want the property to <b>run without you being there.</b>',
               'You want to do it <b>properly and legally</b>, with contracts, checklists and a team you trust.'],
        first_qa='“What if guests damage the place?”',
        photo=('/assets/sales/bcn-room.webp', 'A calm white bedroom with an arched ceiling in one of our Barcelona apartments'),
        good="<p>Here is the good part: <b>you already have the hardest piece, the property.</b> What you need is the right rental model for it, a listing that sells, and systems that keep working while you get on with your life.</p>"),
    'course/nomad': dict(
        title='Rental income you can run from anywhere · Rental Insiders Course',
        desc='Build a rental business that funds a life of travel: self check-in, automated messages and a local team, so you can manage it from anywhere.',
        pill='For digital nomads and expats',
        lead='Build a rental income that lets you <b>live, travel and work from anywhere</b>, run by systems and a local team.',
        ticks=['<b>Automate check-in and guest messages</b> so nobody waits for you to wake up in another time zone.',
               '<b>Build a local team you trust:</b> cleaner, manager and handyman, with agreements and checklists ready.',
               '<b>Scale to more homes in more countries</b>, the way we did in Barcelona and Bali.'],
        sound=['You want income that <b>doesn’t depend on where you are</b>, your clients or your next post.',
               'You love the idea of <b>homes in different places</b> you can rent out and stay in.',
               'You need a business that <b>runs from your phone</b>, with self check-in and automated messages.',
               'You are ready to <b>put in the work now</b> to enjoy the freedom later.'],
        first_qa=None,
        good="<p>Here is the good part: <b>you don't need to live next to your rentals.</b> You need a model that fits your budget, a local team you trust, and systems that keep working while you are on the other side of the world.</p>",
        photo=('/assets/sales/pool-palm.webp', 'A palm leaning over the pool at one of our villas in Bali')),
}


def course_page(key):
    v = VARIANTS[key]
    s = course_base()
    if 'pill' in v:
        s = re.sub(r'<span class="pill">.*?</span>', '<span class="pill">%s</span>' % v['pill'], s, count=1)
        s = re.sub(r'(<header class="hero">.*?)<p class="lead">.*?</p>', lambda m: m.group(1) + '<p class="lead">%s</p>' % v['lead'], s, count=1, flags=re.S)
        s = re.sub(r'(<header class="hero">.*?)<ul class="ticks">.*?</ul>', lambda m: m.group(1) + '<ul class="ticks">\n%s\n</ul>' % '\n'.join('<li><span>%s</span></li>' % t for t in v['ticks']), s, count=1, flags=re.S)
        s = re.sub(r'(<span class="sc b">Does this</span>.*?)<ul class="ticks">.*?</ul>', lambda m: m.group(1) + '<ul class="ticks">\n%s\n</ul>' % '\n'.join('<li><span>%s</span></li>' % t for t in v['sound']), s, count=1, flags=re.S)
    if v.get('good'):
        s = re.sub(r'<p>Here is the good part:.*?</p>', lambda m: v['good'], s, count=1)
    if v.get('first_qa'):
        items = re.findall(r'<li><p class="q">.*?</li>', s, flags=re.S)
        first = [i for i in items if v['first_qa'].replace('&#x27;', "'") in html.unescape(i)]
        if first:
            rest = [i for i in items if i is not first[0]]
            block = '\n'.join([first[0]] + rest)
            s = re.sub(r'(<ul class="qa">\n).*?(\n</ul>)', lambda m: m.group(1) + block + m.group(2), s, count=1, flags=re.S)
    if v.get('photo'):
        src, alt = v['photo']
        notes = re.search(r'<div class="h-pay h-notes">.*?</script>', HOME_NOTES_SRC, flags=re.S).group(0)
        fig = '<figure class="h-photo vphoto">\n<img src="%s" width="900" height="1200" alt="%s">\n%s\n</figure>' % (src, alt, notes)
        s = re.sub(r'<div class="stage mk">.*?</figure>\n</div>', lambda m: fig, s, count=1, flags=re.S)
    s = demo_videos(s)
    return page(key + '/', v['title'], v['desc'], s, 'course')


# ---------------------------------------------------------------- guide pages
def offer(name, items, was, now, href, note):
    return '''<section class="sec taupe" id="offer">
<div class="in">
<div class="head"><h2 class="lock"><span class="sc">Everything</span><span class="dp">You get inside</span></h2></div>
<div class="offer">
<div class="list"><div><h3 class="dp3">%s</h3><ul class="ticks">%s</ul></div></div>
<div class="buy">
<p class="was">Total value <s><span data-o="m" data-amt="%d">$%d</span></s></p>
<p class="price"><span data-o="m" data-amt="%d">$%d</span></p>
<small>One payment, lifetime access. No subscription.</small>
<a class="cta" href="%s">Get instant access</a>
<small>%s</small>
</div>
</div>
</div>
</section>''' % (name, ''.join('<li><span>%s</span></li>' % i for i in items), was, was, now, now, href, note)


def faq(items):
    return '<section class="sec"><div class="in two flip top"><h2 class="lock"><span class="sc">Questions</span><span class="dp">Before you buy</span></h2><div class="faq">%s</div></div></section>' % ''.join(
        '<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if n == 0 else '', q, a) for n, (q, a) in enumerate(items))


def crosssell():
    return '''<section class="sec night">
<div class="in two">
<div class="copy">
<h2 class="lock"><span class="sc">New to hosting?</span><span class="dp">Start with the course</span></h2>
<p class="lead">The city guide shows you the local rules and numbers. The Rental Insiders Course shows you how to launch, run and scale the business itself, with the host starter kit and the profit calculator included.</p>
<div class="ctawrap"><a class="cta" href="/course/">See the course</a><small>Already includes the Profit Calculator.</small></div>
</div>
<img src="/assets/course-mockup.webp?v=2" width="1400" height="957" alt="The Rental Insiders Course on a laptop, tablet and phone" loading="lazy">
</div>
</section>'''


GUIDES = {
    'barcelona': dict(
        title='Barcelona Host Guide · Legal mid-term rentals in Barcelona', active='barcelona',
        desc='How to run a legal, profitable rental business in Barcelona with mid-term stays, and copy the model to any city in Europe.',
        script='Barcelona', price=59, img='/assets/sales/bcn-cover.webp', imgw=675, imgh=1200, imgalt='Rooftops of Barcelona at sunset with the Sagrada Família in the distance',
        pill='Interactive guide + mid-term rental toolkit',
        lead='How to run a <b>legal, profitable rental business</b> in Barcelona with mid-term stays, and copy the model to any city in Europe.',
        ticks=['<b>Understand the rules</b>: the 32-day rule, tourist licences and the 2028 deadline, and the 2026 Catalan law.',
               '<b>Rent by rooms within the new cap</b> and add real services the right way.',
               '<b>Choose individual or company</b> with the taxes explained, and a worked example.'],
        sound_h=('Barcelona is', 'one of the best markets in Europe'),
        sound='<p>It is also one of the strictest. New tourist licences are not issued, the ones that exist end in November 2028, and since January 2026 mid-term rentals are regulated too. Operating an illegal tourist flat can cost up to €600,000.</p><p><b>Does that mean you should not invest? No.</b> It means you need to understand the rules better than everyone else. Every time the rules get stricter, the people who do it right get less competition.</p><p>We run five apartments in Barcelona without a single tourist licence. This guide is how.</p>',
        quote='“In Barcelona, the legal model is not the safe option. It is the only option.”',
        side='/assets/sales/bcn-room.webp', sidealt='A light bedroom in one of our Barcelona apartments',
        parts=[('Part 1', 'Understanding Barcelona', 'The numbers, the three ways to rent, what really happens with tourist licences, and the neighbourhoods.', ['Barcelona by the numbers', 'The three ways to rent (and the 32-day rule)', 'Tourist licences and the 2028 deadline', 'Choose your neighbourhood']),
               ('Part 2', 'The legal mid-term model', 'Seasonal rentals of 32 days or more under the 2026 Catalan law, renting by rooms, the platforms, and individual or company.', ['Seasonal rentals done right', 'Renting by rooms and the rent cap', 'Platforms, registration and enforcement', 'Individual or company? (taxes explained)']),
               ('Part 3', 'Running &amp; scaling', 'How we run a mid-term apartment day to day, the real numbers of a flat, and taking the model to other European cities.', ['Run it day to day', 'The numbers of a Barcelona apartment', 'Take the model to other European cities', 'Mistakes to avoid in Barcelona'])],
        feats=[('Rent cap checker', 'Put in the cap, the rooms and your planned rent. It tells you if you are within the law, or how far over.'),
               ('Flat profit calculator', 'Income, costs and a vacancy reserve, per month and per year, for any flat on your shortlist.'),
               ('Company tax estimate', 'See what a micro-company pays in corporate tax and dividends on your profit.'),
               ('Neighbourhood scorecard', 'Score up to three areas on eight criteria and see which one fits your guest best.'),
               ('Contract and document checklists', 'Seasonal contract essentials, guest documents, legal and tax, ready to tick off.'),
               ('AI prompts and the PDF', 'Prompts to compare areas and prepare your lawyer meeting, plus the full guide as a PDF.')],
        items=['12 interactive lessons in 3 parts', 'Rent cap checker, flat profit and company tax calculators', 'Neighbourhood scorecard', 'Checklists for contracts, guest documents, legal and tax, and new cities', 'Your Barcelona roadmap', 'The full guide as a PDF'],
        faq=[('When do I get access?', 'Right after checkout. You get your personal access code on the screen and by email, and you open the guide straight away.'),
             ('Is this legal advice?', 'No. The guide shares our experience and public information as of October 2026. Catalan and Spanish rules change fast, so always confirm your case with a lawyer and a tax advisor.'),
             ('Do I need the course too?', 'No, the guide works on its own. If you are new to hosting, the Rental Insiders Course covers how to launch, run and scale the business itself.'),
             ('Does it only work in Barcelona?', 'The rules are specific to Barcelona and Catalonia, but lesson 11 shows you how to take the mid-term model to other European cities.'),
             ('Do you offer refunds?', 'As this is a digital product, no refunds can be given after purchase. If you bought it twice by accident, write to <a href="mailto:contact@rentalinsiders.site">contact@rentalinsiders.site</a>.')]),
    'bali': dict(
        title='Bali Host Guide · Invest in a villa rental in Bali, legally', active='bali',
        desc='How to legally invest, build and run a profitable villa rental in Bali, even as a foreigner.',
        script='Bali', price=49, img='/assets/sales/bali-cover.webp', imgw=673, imgh=1200, imgalt='A modern villa with a pool deck at sunset',
        pill='Interactive guide + Bali investor toolkit',
        lead='How to <b>legally invest, build and run</b> a profitable villa rental in Bali, even as a foreigner.',
        ticks=['<b>Know what you can own</b>: freehold, leasehold, Hak Pakai and HGB, and why the colour of the land decides everything.',
               '<b>Set up legally</b>: your PT PMA, the investor KITAS and the licences to rent short-term.',
               '<b>Buy, build and run</b> a villa that lasts, through the rain, the water and the waste.'],
        sound_h=('Bali can give you', 'a villa that pays for itself'),
        sound='<p>But Bali also eats unprepared investors for breakfast. You cannot own land as a foreigner. The zone of a plot matters more than the view. Many villas are built to be sold, not to last. And unlicensed rentals are being delisted from the platforms.</p><p><b>Does that mean you should not invest? No.</b> It means the bar is higher, and that is exactly your opportunity. When the rules get tighter, the hosts who did it right get less competition, better rankings and higher prices.</p><p>We walked away from more deals than we signed. This guide is everything we learned on the ground.</p>',
        quote='“In Bali, the cheapest deal is usually the most expensive one.”',
        side='/assets/sales/bali-bath.webp', sidealt='A guest reading in a sculptural bathtub in a Bali villa',
        parts=[('Part 1', 'Understanding the island', 'The numbers, the areas, how land ownership works for foreigners, and zoning.', ['Bali by the numbers', 'Choose your area', 'Who can own what (freehold vs leasehold)', 'Zoning: the colour that decides everything']),
               ('Part 2', 'Setting up legally', 'Your PT PMA, the investor visa, and the licences to rent short-term without risking a closure notice.', ['Your PT PMA', 'The investor visa', 'Licences to rent short-term (the 2026 crackdown)']),
               ('Part 3', 'Buying, building &amp; running', 'How to spot a badly built villa, how to build one that lasts, the aesthetic that gets booked, and the day-to-day reality.', ['Buying a finished villa', 'Building your own villa', 'The Bali aesthetic that gets booked', 'Running a villa day to day', 'Mistakes to avoid in Bali'])],
        feats=[('Lease comparison', 'Compare two villas by price per remaining year, the number that really matters with leasehold.'),
               ('Revenue check', 'Your nightly rate and occupancy against the Bali average listing, with the 10% local tax.'),
               ('Zoning tool', 'Pick the colour of a plot and see what you can build and rent there.'),
               ('Leasehold and land checklists', 'Every clause and check to tick off before you pay the balance.'),
               ('Villa inspection checklist', 'Twenty checks for cracks, water, pool, systems and drainage before you sign.'),
               ('AI prompts and the PDF', 'Prompts to compare areas, review a lease and prepare your zoning questions, plus the full guide as a PDF.')],
        items=['12 interactive lessons in 3 parts', 'Lease comparison, revenue check and zoning tools', 'Checklists for leasehold, land due diligence, villa inspection and KITAS documents', 'Licensing roadmap and your Bali investor roadmap', 'The full guide as a PDF'],
        faq=[('When do I get access?', 'Right after checkout. You get your personal access code on the screen and by email, and you open the guide straight away.'),
             ('Is this legal advice?', 'No. The guide shares our experience and public information as of October 2026. Indonesian rules change often and differ per regency, so always confirm your case with a licensed notary, lawyer or consultant.'),
             ('Do I need the course too?', 'No, the guide works on its own. If you are new to hosting, the Rental Insiders Course covers how to launch, run and scale the business itself.'),
             ('Can a foreigner really do this?', 'Yes, through leasehold or a company, never through a nominee. The guide explains each legal route.'),
             ('Do you offer refunds?', 'As this is a digital product, no refunds can be given after purchase. If you bought it twice by accident, write to <a href="mailto:contact@rentalinsiders.site">contact@rentalinsiders.site</a>.')]),
}


def guide_page(key):
    g = GUIDES[key]
    href = '/checkout?item=%s' % key
    hero = '''<div class="bar obar"><div class="in"><p class="bar-val"><b>Launch offer.</b> The interactive %s guide: total value <s><span data-o="m" data-amt="79">$79</span></s> <b class="bar-now"><span data-o="m" data-amt="%d">$%d</span></b></p><a href="%s">Start today</a>
<div class="bar-cur" data-o="cur" role="radiogroup" aria-label="Currency"><button type="button" data-cur="eur" role="radio" aria-checked="false">€ EUR</button><button type="button" data-cur="usd" role="radio" aria-checked="false">$ USD</button></div></div></div>
<header class="hero">
<div class="in">
<div class="txt">
<span class="pill">%s</span>
<h1><span class="sc">%s</span><span class="dp">Host Guide</span></h1>
<p class="lead">%s</p>
<ul class="ticks">%s</ul>
<div class="ctawrap"><a class="cta" href="%s">Get instant access for&nbsp;<span data-o="m" data-amt="%d">$%d</span></a><small>Secure checkout. Lifetime access. Works on phone and laptop.</small></div>
</div>
<div class="stage"><img class="photo" src="%s" width="%d" height="%d" alt="%s"></div>
</div>
</header>''' % (g['script'], g['price'], g['price'], href, g['pill'], g['script'], g['lead'], ''.join('<li><span>%s</span></li>' % t for t in g['ticks']), href, g['price'], g['price'], g['img'], g['imgw'], g['imgh'], g['imgalt'])
    truth = '''<section class="sec sand"><div class="in two">
<div><div class="head"><h2 class="lock"><span class="sc b">%s</span><span class="dp">%s</span></h2></div><div class="copy">%s</div><p class="lead" style="margin-top:24px">%s</p></div>
<img src="%s" alt="%s" style="width:100%%;aspect-ratio:4/5;object-fit:cover" loading="lazy">
</div></section>''' % (g['sound_h'][0], g['sound_h'][1], g['sound'], g['quote'], g['side'], g['sidealt'])
    parts = '''<section class="sec night"><div class="in">
<div class="head"><h2 class="lock"><span class="sc">The guide</span><span class="dp">Three parts, %d lessons</span></h2><p class="lead narrow">Read it in order: first you understand the rules, then you set up the legal model, then you run and scale it. Every lesson ends with a task.</p></div>
<div>%s</div>
<div class="ctawrap" style="margin-top:48px"><a class="cta" href="%s">Get instant access for&nbsp;<span data-o="m" data-amt="%d">$%d</span></a><small>Secure checkout. Lifetime access.</small></div>
</div></section>''' % (sum(len(p[3]) for p in g['parts']), ''.join(
        '<div class="part"><div><div class="sc">%s</div><h3 class="dp3">%s</h3></div><div><p>%s</p><ul class="chs">%s</ul></div></div>' % (a, b, c, ''.join('<li><span class="n">%02d</span><span>%s</span></li>' % (n, t) for n, t in d))
        for a, b, c, d in [(p[0], p[1], p[2], list(zip(range(1 + sum(len(q[3]) for q in g['parts'][:i]), 100), p[3]))) for i, p in enumerate(g['parts'])]), href, g['price'], g['price'])
    feats = '''<section class="sec"><div class="in">
<div class="head"><h2 class="lock"><span class="sc b">Not a PDF</span><span class="dp">A guide you work inside</span></h2><p class="lead narrow">It opens in your browser, remembers where you stopped and does the maths for you. The PDF is included too.</p></div>
<ul class="feat">%s</ul>
</div></section>''' % ''.join('<li><h3 class="dp3">%s</h3><p>%s</p></li>' % f for f in g['feats'])
    body = '\n'.join([hero, truth, parts, feats, offer('The interactive %s Host Guide' % g['script'], g['items'], 79, g['price'], href, 'Secure payment by Stripe. Add the Profit &amp; ROI Calculator at checkout for $37.'), crosssell(), faq(g['faq'])])
    return page(key + '/', g['title'], g['desc'], body, g['active'])


# ---------------------------------------------------------------- calculator page
def calculator_page():
    href = '/checkout?item=calculator'
    body = '''<div class="bar obar"><div class="in"><p class="bar-val"><b>Launch offer.</b> The Profit &amp; ROI Calculator: total value <s><span data-o="m" data-amt="97">$97</span></s> <b class="bar-now"><span data-o="m" data-amt="37">$37</span></b></p><a href="%(h)s">Get it now</a>
<div class="bar-cur" data-o="cur" role="radiogroup" aria-label="Currency"><button type="button" data-cur="eur" role="radio" aria-checked="false">€ EUR</button><button type="button" data-cur="usd" role="radio" aria-checked="false">$ USD</button></div></div></div>
<header class="hero calc">
<div class="in">
<div class="txt">
<span class="pill">Interactive calculator · works in your browser</span>
<h1><span class="sc">Profit &amp;</span><span class="dp">ROI Calculator</span></h1>
<p class="lead">See in seconds if a property is <b>profitable before you rent or buy it.</b> No maths, no formulas, no guessing.</p>
<ul class="ticks">
<li><span><b>Profit, ROI and break-even</b> calculated for you, at three occupancy rates.</span></li>
<li><span><b>Works for rental arbitrage, leasehold and ownership</b>, so the numbers match your model.</span></li>
<li><span><b>Test prices, rooms and costs</b> and see right away what changes.</span></li>
</ul>
<div class="ctawrap"><a class="cta" href="%(h)s">Get instant access for&nbsp;<span data-o="m" data-amt="37">$37</span></a><small>Secure checkout. Lifetime access. Already included in the course.</small></div>
</div>
<figure class="tab"><div class="ipad"><video autoplay muted loop playsinline preload="metadata" poster="/assets/sales/calculator-demo.webp" src="/assets/sales/calculator-demo.mp4" aria-label="A walk through the Profit Calculator: entering rent and rooms, then the profit table, the 5-year view and the break-even chart" style="display:block;width:100%%;aspect-ratio:4/3;object-fit:cover;border-radius:8px;background:#fff"></video></div><figcaption>The calculator in action.</figcaption></figure>
</div>
</header>
<section class="sec night"><div class="in">
<div class="head"><h2 class="lock"><span class="sc">Before you sign</span><span class="dp">Decide with numbers, not hope</span></h2></div>
<div class="fit">
<div class="no"><h3 class="dp3">Without the calculator</h3><ul>
<li><i aria-hidden="true">✕</i><span>“I think this deal might work…”</span></li>
<li><i aria-hidden="true">✕</i><span>Hours trying to calculate the numbers</span></li>
<li><i aria-hidden="true">✕</i><span>Constant doubt before signing a lease</span></li>
<li><i aria-hidden="true">✕</i><span>Overthinking every decision</span></li></ul></div>
<div class="yes"><h3 class="dp3">With the calculator</h3><ul>
<li><i aria-hidden="true">✓</i><span>Know right away if a deal is good or bad</span></li>
<li><i aria-hidden="true">✓</i><span>Initial investment, profit, ROI and break-even calculated for you</span></li>
<li><i aria-hidden="true">✓</i><span>Make confident decisions</span></li>
<li><i aria-hidden="true">✓</i><span>Decisions based on data, not stress</span></li></ul></div>
</div>
</div></section>
<section class="sec"><div class="in">
<div class="head"><h2 class="lock"><span class="sc b">What it does</span><span class="dp">Everything you need to judge a property</span></h2></div>
<ul class="feat">
<li><h3 class="dp3">Your business costs</h3><p>Utilities, team and other monthly costs, plus one-time setup costs room by room, with an AI prompt to estimate them for your city.</p></li>
<li><h3 class="dp3">Three business models</h3><p>Renting, buying or leasing a property, each with its own fields and results.</p></li>
<li><h3 class="dp3">Three scenarios</h3><p>Worst, average and best case occupancy, each with monthly income, costs, profit, ROI and break-even.</p></li>
<li><h3 class="dp3">Break-even chart</h3><p>See month by month when your profit covers your initial investment.</p></li>
<li><h3 class="dp3">5-year view</h3><p>Your estimated profit after five years with one, two or four similar properties.</p></li>
<li><h3 class="dp3">Any currency</h3><p>Switch currency in one click. Your numbers are saved on your device.</p></li>
</ul>
<div class="chips-row"><span>New hosts</span><span>Arbitrage hosts</span><span>Property investors</span><span>Leasehold investors</span><span>Anyone running the numbers on a deal</span></div>
</div></section>
%(offer)s
%(cross)s
%(faq)s''' % dict(h=href, offer=offer('The Profit &amp; ROI Calculator', ['Calculators for rental arbitrage, ownership and leasehold', 'Business cost overview with an AI prompt for your city', 'Three occupancy scenarios, break-even chart and 5-year view', 'Multi-currency, saved on your device'], 97, 37, href, 'Secure payment by Stripe. Included in the Rental Insiders Course.'),
                      cross='''<section class="sec night"><div class="in two"><div class="copy"><h2 class="lock"><span class="sc">Want the full system?</span><span class="dp">The calculator is in the course</span></h2><p class="lead">The Rental Insiders Course includes this calculator, the host starter kit and 13 lessons to launch, run and scale your rental business.</p><div class="ctawrap"><a class="cta" href="/course/">See the course</a></div></div><img src="/assets/course-mockup.webp?v=2" width="1400" height="957" alt="The Rental Insiders Course on a laptop, tablet and phone" loading="lazy"></div></section>''',
                      faq=faq([('Do I need Excel?', 'No. The calculator works in your browser, on your phone or laptop. Nothing to download.'),
                               ('I am bad at maths. Will I understand it?', 'Yes. You only type in the basics, like rent, rooms and nightly price. Every field has a short “What is this?” explanation.'),
                               ('What currencies does it support?', 'EUR, USD, CAD, BRL, IDR, THB, AUD, MXN, JPY, CHF and AED.'),
                               ('Is this a one-time payment?', 'Yes. You pay once and keep lifetime access.'),
                               ('Is it included in the course?', 'Yes. If you buy the Rental Insiders Course, the calculator is already inside.')]))
    return page('calculator/', 'Profit & ROI Calculator · Know if a property is profitable', 'See in seconds if a property is profitable before you rent or buy it: profit, ROI and break-even for arbitrage, leasehold and ownership.', body, 'calculator')


# ---------------------------------------------------------------- home page
def home_page():
    body = open(os.path.join(HERE, 'home_body.html'), encoding='utf-8').read()
    return page('', 'Rental Insiders · Daniel & Farah', 'Ten years of hosting in Barcelona and Bali, turned into a course, city guides and a calculator to build a profitable, legal rental business.', body)


# ---------------------------------------------------------------- masterclass video
MC_SECTION = """<section class="mcv2" aria-label="Free masterclass video">
<div class="mcv2-in">
<p class="mcv2-k">Free masterclass</p>
<h1 class="mcv2-t"><span>How we built a 6-figure rental business</span> <span>without buying a single property 🏠🔑</span></h1>
<p class="mcv2-sub">&amp; the exact roadmap to build yours, even if the rules are strict!</p>
<div class="mcv2-bonus" id="mcv2-bonus" hidden><p><b>Bonus: 24 extra hours.</b> Your access had ended, so we opened the masterclass for you one more time. It closes in</p><div class="mcv2-bcd cd" id="mcv2-bcd" aria-live="off"></div></div>
<div class="mcv2-frame" id="mcv2-frame"><button type="button" class="mcv2-play" id="mcv2-play" aria-label="Play the free masterclass video"><img src="/assets/sales/mc-thumb.webp" width="1280" height="720" alt="Daniel and Farah smiling at sunset in Bali"><span class="mcv2-btn" aria-hidden="true"><svg viewBox="0 0 24 24" width="34" height="34"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg></span><span class="mcv2-cap">Watch the free masterclass</span></button></div>
<script>(function(){
/* Masterclass access is checked on the server (/api/mc, src/mc.js): the video id only comes from there while the masterclass is open. */
var b=document.getElementById('mcv2-play'),fr=document.getElementById('mcv2-frame');if(!b||!fr)return;
var q=location.search.match(/[?&]c=([A-Za-z0-9-]{4,20})/),vid=null,ready=false,want=null,done=false;
function emit(s){window.FH_MCS=s;try{document.dispatchEvent(new CustomEvent('fhmc',{detail:s}))}catch(e){}}
function go(muted){if(done)return;if(!ready){want=muted;return}if(!vid)return;done=true;var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+vid+'?rel=0&modestbranding=1&playsinline=1&autoplay=1&enablejsapi=1'+(muted?'&mute=1':'');f.title='Rental Insiders masterclass';f.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen';f.allowFullscreen=true;b.replaceWith(f);if(muted){var u=document.createElement('button');u.type='button';u.className='mcv2-unmute';u.innerHTML='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9H4z" fill="currentColor"/><path d="M16 9l5 6M21 9l-5 6" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>Tap for sound';u.addEventListener('click',function(){function c(fn,a){f.contentWindow.postMessage(JSON.stringify({event:'command',func:fn,args:a||[]}),'*');}c('seekTo',[0,true]);c('unMute');c('setVolume',[100]);c('playVideo');u.remove();});fr.appendChild(u);}}
function two(n){return(n<10?'0':'')+n}
function bonus(end){var box=document.getElementById('mcv2-bonus'),el=document.getElementById('mcv2-bcd');if(!box||!el)return;box.hidden=false;var skew=Date.now()-(window.FH_MCS&&window.FH_MCS.now||Date.now());function t(){var l=Math.max(0,end-(Date.now()-skew));if(l<=0){location.reload();return}var h=Math.floor(l/36e5),m=Math.floor(l/6e4)%60,s=Math.floor(l/1e3)%60;el.innerHTML='<span class="cd-u"><b>'+two(h)+'</b><i>Hours</i></span><span class="cd-u"><b>'+two(m)+'</b><i>Min</i></span><span class="cd-u"><b>'+two(s)+'</b><i>Sec</i></span>';}t();setInterval(t,1000);}
function closed(){var c=document.getElementById('mc-closed');if(!c)return;document.body.insertBefore(c,document.body.firstChild);c.hidden=false;document.documentElement.classList.add('mc-closed');window.scrollTo(0,0);document.title='This masterclass is closed · Rental Insiders';}
b.addEventListener('click',function(){go(false);});
setTimeout(function(){go(true);},2000);
fetch('/api/mc?open=1'+(q?'&c='+q[1]:''),{credentials:'same-origin',cache:'no-store'}).then(function(r){return r.json()}).then(function(s){
  emit(s);ready=true;
  if(s.state==='closed'){closed();return}
  vid=s.video||null;
  if(s.state==='bonus'&&s.bonusEnd)bonus(s.bonusEnd);
  if(want!==null)go(want);
}).catch(function(){ready=true;emit({state:'error'});});
})();</script>
<span data-if="isDisc" style="display:contents"><div class="mcv2-note"><p>*In the video we still mention our old guide and its price. We have now upgraded it to the full Rental Insiders Course, which has much more value. It is normally sold for <s><span data-h="p297"></span></s>, but with the masterclass discount it is <b><span data-h="p197"></span></b>. We will update this masterclass soon.</p></div></span><span data-if="mcGone" style="display:contents"><div class="mcv2-note"><p>*In the video we still mention our old guide and its price. We have now upgraded it to the full Rental Insiders Course. Your masterclass discount has ended. The course is now <b><span data-h="p297"></span></b>.</p></div></span>
<span data-if="showCd" style="display:contents"><div class="mcv2-cd"><p data-h="cdLabel"></p><div class="cd"><span data-for="cd" data-as="u" style="display:contents"><template><span class="cd-u"><b>{{u.v}}</b><i>{{u.l}}</i></span></template></span></div></div></span>
<div class="ctawrap mcv2-cta"><a class="cta" data-a-href="co" target="_blank"><span><span data-h="ctaTxt"></span></span></a></div>
</div>
</section>
<section class="pg mc-closed" id="mc-closed" hidden aria-labelledby="mc-closed-t">
<div class="mc-closed-in">
<a class="mc-closed-logo" href="/" aria-label="Rental Insiders home"><span class="sc">Rental</span><span class="dp">Insiders</span></a>
<p class="mcv2-k">Free masterclass</p>
<h1 class="mc-closed-t" id="mc-closed-t">This masterclass is closed</h1>
<p class="mc-closed-p">The free masterclass was open for a limited time. Everything we teach in it, and much more, is in the Rental Insiders Course.</p>
<div class="ctawrap"><a class="cta" href="/course/">See the course</a></div>
</div>
</section>
"""
MC_CSS = """<style>
/* free masterclass page = the course sales page with the masterclass video on top */
.mcv2{background:#211814;color:var(--cream);padding:clamp(40px,6vw,80px) clamp(20px,4.5vw,72px) clamp(48px,6vw,88px)}
.mcv2-in{max-width:980px;margin:0 auto;display:flex;flex-direction:column;align-items:center;text-align:center;gap:14px}
.mcv2-k{margin:0;font-family:var(--script);font-size:clamp(30px,3vw,40px);line-height:1;color:#fff}
.mcv2-t{margin:6px 0 12px;font-family:var(--display);font-weight:400;text-transform:uppercase;font-size:clamp(28px,3vw,44px);line-height:1.06;letter-spacing:.01em;color:#fff;max-width:none}
.mcv2-t span{display:block;white-space:nowrap}
.mcv2-cta{margin-top:22px;display:flex;justify-content:center}
.mcv2-bonus{margin:0 0 16px;width:100%;max-width:760px;display:flex;flex-direction:column;align-items:center;gap:10px;background:rgba(200,115,79,.16);border:1px solid rgba(200,115,79,.55);border-radius:14px;padding:14px 18px}
.mcv2-bonus[hidden]{display:none}
.mcv2-bonus p{margin:0;font-size:15px;line-height:1.5;text-align:center}
.mcv2-bonus b{color:#fff}
.mcv2-bcd{display:flex;gap:8px}
.mc-closed{min-height:100vh;display:flex;align-items:center;justify-content:center;background:#211814;color:#fff;padding:48px 22px;text-align:center}
.mc-closed[hidden]{display:none}
html.mc-closed body>*:not(#mc-closed){display:none!important}
.mc-closed-in{max-width:620px;display:flex;flex-direction:column;align-items:center}
.mc-closed .mc-closed-logo{color:#fff;text-decoration:none;margin-bottom:44px;display:inline-flex;align-items:baseline;gap:10px}
.mc-closed-logo .sc{font-family:var(--script);font-size:26px}
.mc-closed-logo .dp{font-family:var(--display);text-transform:uppercase;font-size:22px;letter-spacing:.02em}
.mc-closed .mc-closed-t{margin:10px 0 18px;font-family:var(--display);font-weight:400;text-transform:uppercase;font-size:clamp(30px,5vw,52px);line-height:1.04;color:#fff}
.mc-closed .mc-closed-p{margin:0 0 30px;max-width:560px;font-family:var(--body);font-size:17px;line-height:1.6;opacity:.9}
.mc-closed .cta{color:#fff;background:var(--terra);border-color:var(--terra)}
.mc-closed .cta:hover{color:#fff;filter:brightness(1.08)}
.mc-closed .mcv2-k{font-family:var(--script);font-size:30px;margin:0;color:#fff}
.mcv2-cd{margin-top:18px;display:flex;flex-direction:column;align-items:center;gap:10px}
.mcv2-cd p{margin:0;font-weight:700;font-size:15px}
@media (max-width:700px){.mcv2-t{font-size:5.4vw}.mcv2-btn{width:60px;height:60px}.mcv2-btn svg{width:26px;height:26px}.mcv2-cap{bottom:12px;font-size:18px}}
.mcv2-sub{margin:0 0 24px;color:#fff;font-family:var(--body);font-style:normal;font-weight:400;font-size:clamp(16px,1.5vw,19px);opacity:.92}
.mcv2-frame{width:100%;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#000;box-shadow:0 30px 60px -26px rgba(0,0,0,.7)}
.mcv2-frame iframe{width:100%;height:100%;border:0;display:block}
.mcv2-frame{position:relative}.mcv2-unmute{position:absolute;left:50%;top:62px;transform:translateX(-50%);display:inline-flex;align-items:center;gap:8px;padding:11px 18px;border:0;border-radius:999px;background:var(--orange,#c8734f);color:#fff;font:600 15px/1 var(--body);cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.35);z-index:2}.mcv2-unmute:hover{filter:brightness(1.07)}.mcv2-unmute:focus-visible{outline:3px solid #fff;outline-offset:3px}
.mcv2-play{all:unset;box-sizing:border-box;position:relative;display:block;width:100%;height:100%;cursor:pointer}
.mcv2-play img{display:block;width:100%;height:100%;object-fit:cover}
.mcv2-play::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.55))}
.mcv2-btn{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:88px;height:88px;border-radius:50%;background:var(--terra);color:#fff;display:grid;place-items:center;z-index:1;box-shadow:0 14px 30px -10px rgba(0,0,0,.6);transition:transform .2s}
.mcv2-btn svg{margin-left:4px}
.mcv2-play:hover .mcv2-btn{transform:translate(-50%,-50%) scale(1.07)}
.mcv2-play:focus-visible{outline:3px solid var(--cream);outline-offset:3px}
.mcv2-cap{position:absolute;left:0;right:0;bottom:22px;z-index:1;text-align:center;font-family:var(--display);text-transform:uppercase;font-size:clamp(20px,2.4vw,32px);letter-spacing:.01em;color:#fff}
.mcv2-note{margin-top:14px;max-width:760px;background:rgba(253,250,243,.08);border:1px solid rgba(253,250,243,.18);border-radius:14px;padding:14px 18px}
.mcv2-note p{margin:0;font-size:14.5px;line-height:1.55;text-align:center}
.mcv2-note b{color:#fff}
</style>
"""


def masterclass_page():
    """The free masterclass page: video on top, then the whole course sales page.
    The masterclass price runs 3 days per visitor (window.FH_MC, /api/mc)."""
    s = open(os.path.join(HERE, 'course_designed.html'), encoding='utf-8').read()
    s = s.replace('<title>The Rental Insiders Course · Daniel &amp; Farah</title>', '<title>Free masterclass · Rental Insiders</title>', 1)
    s = s.replace('<meta property="og:title" content="The Rental Insiders Course · Daniel &amp; Farah">', '<meta property="og:title" content="Free masterclass · Rental Insiders">', 1)
    d = 'Watch the free masterclass: how to build a profitable rental business, even without owning property.'
    s = s.replace('<meta name="description" content="The step-by-step system to build a profitable rental business (even without owning property).">', '<meta name="description" content="%s">' % d, 1)
    s = s.replace('<meta property="og:description" content="The step-by-step system to build a profitable rental business (even without owning property).">', '<meta property="og:description" content="%s">' % d, 1)
    s = s.replace('<head>\n', '<head>\n<script>window.FH_MC = true;</script>\n', 1)
    s = s.replace('</head>', MC_CSS + '</head>', 1)
    assert '<header class="hero">' in s
    s = s.replace('<header class="hero">', MC_SECTION + '\n<header class="hero">', 1)
    # Since 11 Dec 2026 public/masterclassvideo/index.html is edited by hand (the owner's approved design
    # lives only there). Rebuilding it from here would undo that design, so this page is not written.
    return 'masterclassvideo/index.html (kept, edited by hand)'


def contact_page():
    body = '''<main class="ct">
<div class="in">
<div class="ct-copy">
<h1 class="h-h2"><span class="sc">Contact</span>Ask us anything</h1>
<p class="ct-lead">Questions about the course, the add-ons or your own place? Send us a message and we’ll reply by email.</p>
<form class="ct-form" id="ct-form" novalidate>
<label>Your name<input name="name" autocomplete="name" required maxlength="100"></label>
<label>Your email<input name="email" type="email" autocomplete="email" required maxlength="200"></label>
<label>What is it about?<select name="topic"><option>The online course</option><option>Add-ons (guides or calculator)</option><option>My access or a payment</option><option>Partnership or press</option><option>Something else</option></select></label>
<label>Your message<textarea name="message" rows="6" required maxlength="5000"></textarea></label>
<label class="ct-hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
<button class="cta" type="submit">Send message</button>
<p class="ct-status" role="status" aria-live="polite"></p>
</form>
<p class="ct-alt">Prefer email? Write to <a href="mailto:contact@rentalinsiders.site">contact@rentalinsiders.site</a>. You can also find us on <a href="https://www.instagram.com/rentalinsiders/" target="_blank" rel="noopener">Instagram @rentalinsiders</a>.</p>
</div>
</div>
</main>
<script>
(function(){var f=document.getElementById('ct-form'),st=f.querySelector('.ct-status'),btn=f.querySelector('button'),t0=Date.now();
f.addEventListener('submit',function(e){e.preventDefault();
var d={name:f.name.value.trim(),email:f.email.value.trim(),topic:f.topic.value,message:f.message.value.trim(),website:f.website.value,t:t0};
if(!d.name){st.textContent='Please add your name.';f.name.focus();return}
if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(d.email)){st.textContent='Please check your email address. We need it to reply.';f.email.focus();return}
if(d.message.length<5){st.textContent='Please write your message.';f.message.focus();return}
btn.disabled=true;btn.textContent='Sending…';st.textContent='';st.className='ct-status';
fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}).then(function(r){return r.json().then(function(j){return {ok:r.ok,j:j}})}).then(function(x){
if(x.ok&&x.j.ok){f.reset();st.className='ct-status ok';st.textContent='Message sent. Thank you! We’ll reply to '+d.email+'.';btn.textContent='Message sent'}
else{st.className='ct-status err';st.textContent=(x.j&&x.j.error)||'Your message didn’t go through. Please try again.';btn.disabled=false;btn.textContent='Send message'}
}).catch(function(){st.className='ct-status err';st.textContent='Your message didn’t go through. Check your connection and try again.';btn.disabled=false;btn.textContent='Send message'});
});})();
</script>'''
    return page('contact/', 'Contact · Rental Insiders', 'Questions about the Rental Insiders Course, the guides or the calculator? Send Daniel & Farah a message.', body, 'contact')


def story_page():
    tl = open(os.path.join(HERE, 'story_tl.html'), encoding='utf-8').read()
    body = '''<header class="st-hero">
<div class="in">
<h1 class="h-h2"><span class="sc">Our story</span>From sleeping on the couch to having multiple homes around the world</h1>
<p class="st-lead">How two broke housemates in Barcelona built a hosting business with properties in Spain and Bali, without owning a single one of them.</p>
<p class="st-by">Daniel &amp; Farah</p>
</div>
</header>
<main class="st">
<div class="in">
''' + tl + '''
</div>
</main>
<section class="h-end">
<div class="in">
<h2 class="h-h2"><span class="sc">Your turn</span>Start your own hosting journey</h2>
<div class="h-ctas"><a class="cta" href="/course/">Start here</a></div>
</div>
</section>'''
    return page('our-story/', 'Our story · Rental Insiders', 'How Daniel & Farah went from sleeping on the couch in Barcelona to a hosting business with homes around the world, without owning property.', body, 'story')


def free_masterclass_page():
    body = '''<main class="fm">
<div class="fm-img"><img src="/assets/sales/mc-signup.webp" width="1344" height="1386" alt="A sunny poolside bench with cushions under a straw roof at one of our villas in Bali"></div>
<div class="fm-side">
<div class="fm-box">
<h1 class="fm-h">Free masterclass</h1>
<p class="fm-sub">How we built a 6-figure rental business without buying a single property 🏠🔑</p>
<p class="fm-txt">&amp; the exact roadmap to build yours, even if the rules are strict!</p>
<form class="fm-form" id="fm-form" novalidate>
<label class="fm-l"><span class="fm-sr">Email address</span><input name="email" type="email" autocomplete="email" placeholder="Email address" required maxlength="200"></label>
<label class="fm-l"><span class="fm-sr">First name</span><input name="first" autocomplete="given-name" placeholder="First name" required maxlength="80"></label>
<label class="fm-hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
<button class="fm-btn" type="submit">Join waitlist</button>
<p class="fm-soon">* Coming soon</p>
<p class="fm-status" role="status" aria-live="polite"></p>
</form>
<div class="fm-done" id="fm-done" hidden>
<p class="fm-sub fm-in">You’re in</p>
<p class="fm-txt fm-chk">You’re on the waitlist.</p>
<p class="fm-small">Check your (spam) email inbox for the confirmation, and add us to your safe contacts so you don’t miss out!</p>
</div>
</div>
</div>
</main>
<script>
(function(){var f=document.getElementById('fm-form'),st=f.querySelector('.fm-status'),b=f.querySelector('button'),t0=Date.now();
f.addEventListener('submit',function(e){e.preventDefault();
var d={email:f.email.value.trim(),first:f.first.value.trim(),website:f.website.value,t:t0};
if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(d.email)){st.textContent='Please check your email address.';f.email.focus();return}
if(!d.first){st.textContent='Please add your first name.';f.first.focus();return}
// Show "You're in" straight away; the sign-up is sent in the background (we go back to the form only if it fails).
var done=document.getElementById('fm-done');st.textContent='';f.hidden=true;done.hidden=false;
function back(msg){done.hidden=true;f.hidden=false;st.textContent=msg;b.disabled=false;}
fetch('/api/masterclass',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}).then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j}})}).then(function(x){
if(!(x.ok&&x.j.ok))back((x.j&&x.j.error)||'Something went wrong. Please try again.');
}).catch(function(){back('Something went wrong. Check your connection and try again.')})});})();
</script>'''
    return page('freemasterclass/', 'Join the masterclass waitlist · Rental Insiders', 'Join the waitlist for our free masterclass: how we built our Airbnb business without owning property. We’re relaunching it soon.', body, foot=False)


if __name__ == '__main__':
    open(os.path.join(OUT, 'assets/sales.css'), 'w').write(open(os.path.join(HERE, 'base.css')).read() + '\n' + open(os.path.join(HERE, 'extra.css')).read() + '\n' + open(os.path.join(HERE, 'home.css')).read())
    for k in VARIANTS: print(k, course_page(k))
    # The main course page (/course/) is the page designed on the Claude Design canvas:
    # a finished, self-contained file. It replaces the template version built above.
    designed = os.path.join(HERE, 'course_designed.html')
    if os.path.exists(designed):
        open(os.path.join(OUT, 'course', 'index.html'), 'w', encoding='utf-8').write(open(designed, encoding='utf-8').read())
        print('course (designed)')
    for k in GUIDES: print(k, guide_page(k))
    print('calculator', calculator_page())
    print('home', home_page())
    print('masterclass', masterclass_page())
    print('contact', contact_page())
    print('story', story_page())
    print('freemasterclass', free_masterclass_page())
