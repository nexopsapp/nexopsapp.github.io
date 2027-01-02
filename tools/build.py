"""NexOps website:  python tools/build.py
Home (index.html) mein sirf <!--nx:top--> aur <!--nx:end--> wale hisse yahan se bante hain.
Un ke beech ki line (rabte ka email) script nahi chherti, wo seedha index.html mein badlein.
Version version.json se aata hai, is liye naye release par bas version.json badalna kaafi hai."""
import json, os, re, html, datetime

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
p_ = lambda *a: os.path.join(ROOT, *a)
BASE = "https://nexopsapp.github.io/"
DL = "https://github.com/nexopsapp/nexopsapp.github.io/releases/latest/download/"
APK, WIN = "NexOps.apk", "NexOps-Windows.zip"
VER = json.load(open(p_("version.json"), encoding="utf-8"))["version"]
REL = json.load(open(p_("tools", "release.json"), encoding="utf-8"))
TABLE = json.load(open(p_("tools", "tables.json"), encoding="utf-8"))["plans"]
TODAY = datetime.date.today().isoformat()
WA = "https://wa.me/923396258977?text=Assalam%20o%20Alaikum%2C%20NexOps%20ke%20baare%20mein"
WA_ON = "https://wa.me/923396258977?text=Assalam%20o%20Alaikum%2C%20NexOps%20online%20(company)%20version%20ke%20baare%20mein"
V = "2"

I = {
 "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
 "pc": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M9 20h6m-3-4v4"/>',
 "next": '<path d="M5 12h14m-5-5 5 5-5 5"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2m0 15v2M2.5 12h2m15 0h2M5.3 5.3l1.4 1.4m10.6 10.6 1.4 1.4m0-13.4-1.4 1.4M6.7 17.3l-1.4 1.4"/>',
 "moon": '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/>',
}
ic = lambda k, c="": f'<svg class="i {c}" viewBox="0 0 24 24" aria-hidden="true">{I[k]}</svg>'
live = lambda f, k, v: f'<span data-rel="{f}" data-k="{k}">{v}</span>'
size = lambda f: live(f, "size", f'{REL[f]["size"] / 1e6:.0f} MB')
ver = lambda: live("", "ver", VER)
s = lambda body, i="", c="": f'<section class="s"{f" id={chr(34)}{i}{chr(34)}" if i else ""}><div class="wrap {c}">{body}</div></section>\n'
btn = lambda t, h, c="": f'<a class="btn {c}" href="{h}">{t}</a>'
ok = lambda xs: '<ul class="ok">' + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
num = lambda xs: '<ol class="num">' + "".join(f"<li>{x}</li>" for x in xs) + "</ol>"
facts = lambda xs: '<ul class="facts">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in xs) + "</ul>"
rows = lambda xs: '<ol class="steps rows">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in xs) + "</ol>"
fig = lambda k, l: f'<div class="figbox" data-fig="{k}" data-label="{l}"></div>'
faq = lambda xs: "<div>" + "".join(f"<details><summary>{html.escape(q)}{ic('chev')}</summary><p>{a}</p></details>" for q, a in xs) + "</div>"


def shot(f, alt, cap, w, h, lazy=True):
    return f'<figure><img src="img/{f}.jpg" width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if lazy else ""} decoding="async"><figcaption>{cap}</figcaption></figure>'


CTA = f"""<div class="cta" id="cta"><a class="btn" data-os="apk" href="{DL}{APK}">{ic('phone')}<span>Android APK<small>{size(APK)}</small></span></a><a class="btn line" data-os="win" href="{DL}{WIN}">{ic('pc')}<span>Windows PC<small>{size(WIN)}</small></span></a></div>"""
GUIDES = [("download.html", "Install karein", "Phone aur PC par, qadam ba qadam"), ("sn-mac-tracking.html", "SN aur MAC ka hisaab", "Ek ONT ki poori kahani"),
          ("cable-stock-hisaab.html", "Cable ka hisaab meter mein", "Loop ki reading se"), ("ftth-stock-management-software.html", "In English", "FTTH stock software for ISPs")]


def guides(skip=""):
    return s("<h2>Guides</h2><ul class=\"guides\">" + "".join(f'<li><a href="{f}">{t}</a><span>{d}</span></li>' for f, t, d in GUIDES if f != skip) + "</ul>")


def head(file, title, desc, lang="ur-Latn", ld="", home=False):
    url = BASE + ("" if home else file)
    nav = [("./", "Home", home), ("./#who", "Qeemat", False), ("download.html", "Download", file == "download.html"), ("./#faq", "Sawal", False)]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#f6c52e" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1b1e25" media="(prefers-color-scheme: dark)">
<meta name="author" content="WSNex">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="NexOps">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{ld}
</script>
<link rel="icon" href="nexops-icon.svg"><link rel="apple-touch-icon" href="icon-192.png">
<link rel="preload" href="assets/schibsted.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css?v={V}">
<script>try{{var m=localStorage.getItem('nx_site_mode');if(m==='dark'||(!m&&matchMedia('(prefers-color-scheme: dark)').matches))document.documentElement.classList.add('dark')}}catch(e){{}}</script>
</head>
<body{' class="home"' if home else ''}>
<header><div class="wrap bar"><a class="brand" href="./"><img src="nexops-icon.svg" width="32" height="32" alt="NexOps"><span>NexOps</span></a>
<nav aria-label="Main">{"".join(f'<a href="{h}"{" aria-current=page" if c else ""}>{t}</a>' for h, t, c in nav)}</nav>
<button class="mode" id="mode" type="button" aria-label="Light / Dark">{ic('moon', 'moon')}{ic('sun', 'sun')}</button></div></header>
<main>
"""


FOOT = f"""</main>
<footer><div class="wrap"><strong>NexOps</strong><span>Developed by <a href="https://wsnex.github.io/">WSNex</a></span><ul><li><a href="download.html">Download</a></li><li><a href="sn-mac-tracking.html">SN / MAC</a></li><li><a href="cable-stock-hisaab.html">Cable</a></li><li><a href="ftth-stock-management-software.html">English</a></li></ul><p>© {TODAY[:4]} WSNex, Gujranwala</p></div></footer>
<script src="assets/site.js?v={V}" defer></script>
</body>
</html>
"""

# "softwareVersion": "x.y" ki shakal wahi rakhein, release script isi ko badalti hai
APP_LD = """{"@context":"https://schema.org","@type":"SoftwareApplication","name":"NexOps","applicationCategory":"BusinessApplication",
 "operatingSystem":"Android, Windows","description":"FTTH / ISP stock management: ONT, STB, fiber cable loops, complaints, recovery, staff transfers. Works offline on office WiFi with admin PC or admin Android phone.",
 "url":"https://nexopsapp.github.io/","image":"https://nexopsapp.github.io/img/og.png","softwareVersion": "%s",
 "offers":[{"@type":"Offer","name":"Akela (single use)","price":"3000","priceCurrency":"PKR"},{"@type":"Offer","name":"Office network (admin + 10 users)","price":"12000","priceCurrency":"PKR"}],
 "author":{"@type":"Organization","name":"WSNex","url":"https://wsnex.github.io/"}}""" % VER

FAQ = [("Internet zaroori hai?", "Nahi. Akela mein bilkul nahi. Office mein staff ke phones admin PC ya phone se usi WiFi ya hotspot par jurte hain."),
       ("Update karne se data to nahi jayega?", "Nahi. App ke andar Update se naya version aata hai, data wahin rehta hai. Phir bhi hafte mein ek dafa khud backup banta hai."),
       ("Purana Excel data daal sakte hain?", "Haan. Purana data import ho jata hai, naam ya ID na bhi ho to bhi, aur search mein milta hai."),
       ("Baad mein Akela se Office par ja sakte hain?", "Haan. WhatsApp karein. Data wahi rehta hai, sirf naya license key lagta hai.")]

home_top = head("", "NexOps: FTTH Stock Management Software for ISPs, Pakistan", "ONT, STB aur fiber cable ka poora hisaab: stock, connection, complaint, recovery aur staff transfers. Android aur Windows, internet ke baghair. 7 din free.", ld=APP_LD, home=True) + f"""<section class="hero"><div class="wrap"><div class="lead"><h1>Har ONT, har meter cable ka hisaab</h1>
<p class="sub">FTTH aur ISP stock ka software. Phone aur PC par, internet ke baghair bhi.</p>{CTA}
<p class="hint">7 din free, phir ek dafa Rs 3,000 se. Version {ver()}. Android 7+, Windows 10 / 11.</p></div>
<div class="duo"><img class="pc" src="img/pc1.jpg" width="960" height="600" alt="NexOps PC dashboard: har product ka stock"><img class="ph" src="img/screen1.jpg" width="540" height="1110" alt="NexOps Android home: mera stock aur server online"></div></div></section>
""" + s("""<div class="sum"><div><b>40</b><span>Opening</span></div><i aria-hidden="true">−</i><div><b>15</b><span>Use hue</span></div><i aria-hidden="true">=</i><div class="eq"><b>25</b><span>Baqi ONT</span></div>
<p>Misaal. Jo aaya, jo laga aur jo bacha, teeno app khud jorti hai. Kis ne lagaya aur kis customer par, ye bhi saath likha hota hai.</p></div>""") \
 + s(f"""<div class="show"><div><h2>Phone par field ka kaam</h2><p class="sub">Ye asal app ki screens hain.</p></div><div class="phones">{shot("screen2", "NexOps Use form: customer ID se khud bhari maloomat aur cable handover", "Use form: ID likhein, baqi khud", 540, 1110)}{shot("screen3", "NexOps kaam report teams ke hisaab se", "Kaam report, team ke hisaab se", 540, 1110)}{shot("screen4", "NexOps cloud backup recovery code aur stock report", "Cloud backup aur stock report", 540, 1110)}</div></div>
<h2 style="margin-top:32px">PC par office ka kaam</h2><div class="pcs" style="margin-top:16px">{shot("pc4", "NexOps PC stock report opening se balance tak", "Stock report: opening se balance tak, har product", 960, 600)}{shot("pc2", "NexOps PC Use form", "Use aur complaint form", 960, 600)}{shot("pc3", "NexOps PC kaam report", "Har bande ka kaam, rozana graph", 960, 600)}</div>""", "screens") \
 + s(f"""<h2>Aap ka kaam kaisa hai?</h2><ul class="ways">
<li><a href="#akela"><h3>Akela kaam karta hoon</h3><p>Ek banda, ek phone ya ek PC. Apna stock aur apne connections.</p><b>Rs 3,000</b>{ic('next')}</a></li>
<li><a href="#office"><h3>Office ya chhota ISP</h3><p>Admin aur 4 se 10 log. Staff ke phones office WiFi par admin se jurte hain.</p><b>Rs 12,000</b>{ic('next')}</a></li>
<li><a href="#online"><h3>Kai branches, online</h3><p>Field staff kahin se bhi internet par.</p><b>Jald aa raha</b>{ic('next')}</a></li></ul>""", "who") \
 + s(f"""<div><h2>Akela</h2><p class="sub">Apna store khud sambhalte hain, ek hi jagah, ek hi device par. Kisi approval ki zaroorat nahi.</p>{ok(["Sirf phone ya sirf PC, server nahi", "Apne products khud banayein, badlein, hatayein", "Connection form: naam, ID, package, area, DC / FAT, GPS, power", "SN / MAC scan, ONT ya STB khud pehchane", "SN, MAC ya customer se poori history", "Purana data import, opening stock tareekh ke saath", "Hafte mein ek dafa khud backup", "Excel aur PDF reports", "Light / dark aur rang apni pasand ke", "App ke andar se update, data wahin"])}</div>
<div class="side"><p class="price">Rs 3,000<small>ek dafa, lifetime</small></p>{btn("Android APK", DL + APK)}{btn("Windows PC", DL + WIN, "line")}{num(["Install karein, 7 din free", "Phone par <b>Akela</b> chunein, PC par <b>Sirf main</b>", "Products aur opening stock daalein, kaam shuru"])}</div>""", "akela", "plan") \
 + s(f"""<div><h2>Office network</h2><p class="sub">Admin <b>PC ya Android phone</b>, aur staff ke phones usi WiFi ya hotspot par. Akela wala sab kuch, aur team ka poora nizaam.</p>{ok(["Admin PC (EXE) ya admin phone (APK)", "Har team sirf apna data dekhe", "Staff ka data Team Admin, phir Super Admin tak (WiFi / P2P)", "Naya product sirf Super Admin ki approval se", "Kaam report: kis ne kitne connection aur complaint", "Maal issue karein, lene wala accept kare", "Phone QR se register, admin approve kare", "Data staff ke phone mein bhi, admin ke paas bhi", "PIN ya fingerprint lock, encrypted sync", "Super Admin apna role kisi ko de sakta hai"])}</div>
<div class="side"><p class="price">Rs 12,000<small>ek dafa, admin aur 10 users. Is se zyada: Rs 500 fi user</small></p>{btn("Office PC (server)", DL + WIN)}{btn("Admin phone / staff APK", DL + APK, "line")}{num(["PC setup mein <b>Team</b>, ya admin phone par <b>Team admin</b>", "Users banayein: <b>Admin</b> ya <b>Staff</b>", "Staff phone par <b>Company / team</b>, phir admin ka QR scan"])}</div>""", "office", "plan") \
 + s(f"""<div><h2>Companies, online</h2><p class="sub">Jald aa raha hai. Kai branches aur field staff internet par. Hum aap ka account bana kar dete hain.</p>{ok(["Owner, Admin / Supervisor aur staff", "Har jagah se login, web aur APK"])}</div>
<div class="side"><p class="price">Monthly<small>har branch ka. Abhi offline (WiFi) version istemal karein</small></p>{btn("WhatsApp par rabta", WA_ON)}</div>""", "online", "plan") \
 + s("""<h2>FTTH ke rozana ke kaam ke liye</h2><div class="groups">
<div><h3>Stock</h3><ul><li>SN / MAC tracking</li><li>Cable loops, meter khud</li><li>Opening stock, decimal bhi (0.5)</li><li>Minimum stock alert</li></ul></div>
<div><h3>Field ka kaam</h3><ul><li>Connection form, GPS, power</li><li>Complaint: naya lagaya, purana nikala</li><li>Recovery aur faulty devices</li><li>Form ki photos</li></ul></div>
<div><h3>Scan aur search</h3><ul><li>Photo se SN / MAC parhe</li><li>Camera, USB, Bluetooth scanner</li><li>ONT ya STB khud pehchane</li><li>SN, MAC, customer se search</li></ul></div>
<div><h3>Report aur hifazat</h3><ul><li>Stock, ledger, customer history</li><li>Kaam report, tareekh ke hisaab se</li><li>Print, PDF, Excel</li><li>PIN, encryption, weekly backup</li></ul></div></div>""", "features") \
 + s(f"""<div><h2>Akela ya Office?</h2><p class="sub">Stock ka kaam dono mein ek jaisa hai. Farq sirf team ka hai.</p></div><div class="ax" style="margin-top:0">{TABLE}</div>""", "compare", "split") \
 + s("""<h2>Trial aur license</h2><p class="sub">Pehle 7 din poora version free. Pasand aaye to:</p><ol class="steps four">
<li><h3>Machine ID copy karein</h3><p>Phone: Menu, phir License. PC: About, phir License.</p></li>
<li><h3>WhatsApp karein</h3><p>Machine ID, plan aur apna ya company ka naam <a href="https://wa.me/923396258977">0339-6258977</a> par.</p></li>
<li><h3>Payment</h3><p>Easypaisa, JazzCash ya bank.</p></li>
<li><h3>Activate</h3><p>License key paste kar ke ACTIVATE. Data pehle jaisa rehta hai.</p></li></ol>
<p class="small gap">1 saal ki updates free. Key sirf usi device ke liye hai.</p>""", "buy") \
 + s("<h2>Aam sawal</h2>" + faq(FAQ), "faq", "split") + guides() \
 + f"""<section class="s" id="contact"><div class="wrap contact"><div class="t"><h2>WSNex se rabta</h2><p class="sub">License, online version, ya apne kaam ke mutabiq software.</p></div>
  <a class="btn" id="wa" href="{WA}">WhatsApp 0339 6258977</a>
"""
home_end = "</div></section>\n" + FOOT


def crumb(name, file):
    return json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "NexOps", "item": BASE}, {"@type": "ListItem", "position": 2, "name": name, "item": BASE + file}]}, ensure_ascii=False)


def page(file, name, title, desc, h1, sub, body, lang="ur-Latn"):
    return head(file, title, desc, lang, crumb(name, file)) + f'<section class="hero"><div class="wrap"><h1>{h1}</h1><p class="sub">{sub}</p></div></section>\n' + body + FOOT


def files():
    return "".join(f'<div class="file"><h3><a href="{DL}{f}">{f}</a></h3><dl><dt>Kis ke liye</dt><dd>{w}</dd><dt>Size</dt><dd>{size(f)}</dd><dt>SHA256</dt><dd><code>{live(f, "sha", REL[f]["sha"])}</code></dd></dl></div>'
                   for f, w in ((APK, "Android 7 ya naya"), (WIN, "Windows 10 / 11. Is mein PC ka program, APK aur guide teeno hain")))


get = lambda t="NexOps 7 din free chala kar dekhein": s(f'<div><h2>{t}</h2><p class="sub">Phir ek dafa Rs 3,000 se. Koi mahana kiraya nahi.</p></div>{CTA}', c="split")

PAGES = {
 "download.html": page("download.html", "Download", "NexOps Download: Android APK aur Windows PC Install Guide", "NexOps ka latest Android APK aur Windows PC program. Phone aur PC par install ka tareeqa, staff ke phone jorna, file size aur SHA256.",
  "NexOps download aur install", f"Version {ver()}. Pehle 7 din poora version free.",
  s(CTA) + s("<h2>Android phone par</h2>" + rows([("APK kholein", "Download ki hui file kholein aur \"Install unknown apps\" ki ijazat dein."), ("Apna tareeqa chunein", "<b>Akela</b>: sab kuch isi phone mein, PC nahi chahiye. <b>Company / team</b>: admin ke PC ya phone se jurna hai."), ("Team ho to QR scan karein", "PC par NexOps ka <b>Connect</b> page kholein aur app mein <b>QR scan</b> dabayein. Usi WiFi par <b>Dhoondein</b> bhi chalta hai."), ("Login aur approval", "Admin ka diya username aur password likhein. Admin apne PC par <b>Phones (APK)</b> se naya phone approve karta hai.")]), "android") \
  + s("<h2>Windows PC par</h2>" + rows([("Zip kholein, folder pakki jagah rakhein", "<code>NexOps-Server</code> folder ko jaise <code>D:\\NexOps-Server</code> par copy karein. Desktop ya Downloads mein na rakhein. Data isi folder mein hota hai, isay kabhi delete na karein."), ("NexOps.exe chalayein", "Windows \"unknown app\" kahe to <b>More info</b>, phir <b>Run anyway</b>. File par paid certificate nahi, is liye ye warning aati hai. Shak ho to neeche SHA256 milayein."), ("Firewall ki ijazat", "<b>Private networks</b> allow karein, warna staff ke phones nahi jurenge."), ("Pehla admin banayein", "Company ka naam, <b>Sirf main</b> ya <b>Team</b>, apna username aur password. Ye main admin hai, password yaad rakhein.")]) + '<p class="small gap">Window band karne se server band nahi hota. Ghari ke paas NexOps icon par right click kar ke band karein.</p>', "windows") \
  + s("<h2>Files</h2>" + files() + '<p class="small">SHA256 dekhne ke liye Windows mein: <code>certutil -hashfile NexOps-Windows.zip SHA256</code></p>') \
  + s("<h2>Sawal</h2>" + faq([("Naya PC lena ho to data kaise le jayein?", "Purane PC ka poora NexOps-Server folder copy karein, ya Backup page se restore karein. Naye PC ki Machine ID alag hoti hai, is liye nayi license key ke liye WSNex se rabta karein."), ("Phone gum ho jaye to?", "Team mein admin PC par Phones (APK) page se us phone ko band kar dein. Akela ho to data backup se wapas aata hai, is liye har hafte ka backup WhatsApp ya Google Drive par bhi rakhein."), ("Akela chuna tha, ab staff rakhna hai?", "PC par About mein Team mode tick karein. Office ka license alag hota hai.")]), c="split") + guides("download.html")),
 "sn-mac-tracking.html": page("sn-mac-tracking.html", "SN / MAC tracking", "ONT Serial Number aur MAC Tracking Software | NexOps", "Har ONT aur STB ka SN aur MAC: kab aaya, kis ke paas gaya, kis customer par laga, kab faulty hua. Scan, photo ya Excel se. NexOps.",
  "Har ONT ki poori kahani, SN se", "SN ya MAC likhein ya scan karein. Kab aaya, kis ke paas raha, kahan laga, sab samne.",
  s("<div><h2>Ek device ka safar</h2>" + rows([("Stock mein aaya", "Ek ek scan karein, ya SN aur MAC ki Excel file chunein. Ginti aap ki likhi quantity ke barabar ho tabhi stock mein jata hai."), ("Staff ko mila", "Store se issue hota hai aur lene wala scan kar ke accept karta hai. Jo device na mile wo Missing mein likha jata hai."), ("Customer par laga", "Use form mein SN scan hota hai. Customer ID, area, DC aur FAT saath likhe jate hain."), ("Wapas ya faulty", "Complaint mein purana nikala aur naya lagaya dono likhe jate hain. Faulty device store se vendor tak nazar mein rehta hai.")]) + "</div>" + fig("router", "Router ki tehein khuli hui"), c="split fig") \
  + s("<h2>Scan ke tareeqe</h2>" + facts([("Camera", "Phone se barcode ya QR."), ("Photo", "Label ki photo se SN aur MAC khud parh leta hai."), ("Scanner gun", "PC par USB, phone par Bluetooth."), ("Khud pehchan", "ONT hai ya STB, app khud pehchanti hai."), ("Ghalti theek", "SN ya MAC ghalat likha gaya ho to badla ja sakta hai."), ("Apne sticker", "Device ke barcode ya QR labels A4 sheet par print karein.")])) \
  + s("<h2>Sawal</h2>" + faq([("Jo ONT NexOps se pehle lag chuke hain?", "Purana data Excel se import karein. Us ka aap ke mojooda stock par asar nahi hota, sirf search aur customer history mein aata hai."), ("Ek SN do dafa aa jaye to?", "Duplicate entries dhoond kar saaf karne ka alag page hai."), ("Sirf MAC likha ho to?", "MAC se bhi device milta hai.")]), c="split") + get() + guides("sn-mac-tracking.html")),
 "cable-stock-hisaab.html": page("cable-stock-hisaab.html", "Cable ka hisaab", "Fiber Drop Cable Stock ka Hisaab Meter Mein | NexOps", "Drop cable ka stock meter mein: har loop ya drum ki starting aur ending reading, kitni lagi, kitni bachi. ISP aur cable operators ke liye NexOps.",
  "Drop cable ka hisaab, meter mein", "Har loop ki reading likhein. Kitni lagi aur kitni bachi, app khud nikalti hai.",
  s("""<div class="sum"><div><b>1300</b><span>Ending reading</span></div><i aria-hidden="true">−</i><div><b>1000</b><span>Starting reading</span></div><i aria-hidden="true">=</i><div class="eq"><b>300 m</b><span>Loop mein cable</span></div><p>Misaal. Cable par chhapi reading hi likhni hai, naapne ki zaroorat nahi.</p></div>""") \
  + s("<h2>Kaise chalta hai</h2>" + rows([("Cable ko product banayein", "Naap <b>Meter</b> rakhein aur <b>Loop / drum readings</b> tick karein."), ("Har loop daalein", "Stock In mein har drum ya coil ki starting aur ending reading likhein."), ("Use karte waqt reading", "Connection mein jitni lagi us ki reading likhein. App usi loop ki bachi hui reading se milati hai."), ("Staff ko loop dein", "Transfer mein bheji aur mili reading dono likhi jati hain, is liye farq foran pakra jata hai.")])) \
  + s("<h2>Jahan cable gum hoti hai</h2>" + facts([("Handover wali cable", "Customer ko pehle cable di gayi ho to connection ke waqt stock se dobara nahi katti."), ("Bachi hui cable", "Loop mein kitni baqi hai, har waqt nazar aata hai."), ("Kis ne kitni lagayi", "Kaam report mein har bande ki cable meter mein."), ("Cable milan", "Handover aur connection ki cable mein farq ho to alag list banti hai."), ("Loop ka sticker", "Har loop ka QR label print karein, scan karte hi pehchan."), ("Kam ho to alert", "Minimum stock se neeche jate hi ishara.")])) \
  + s("<h2>Sawal</h2>" + faq([("Kya foot mein bhi ho sakta hai?", "Haan. Product ka naap Meter, Foot, Pieces ya KG rakh sakte hain."), ("Patch cord aur splitter?", "Wo pieces mein ginte hain, baqi sab tareeqa wahi hai.")]), c="split") + get() + guides("cable-stock-hisaab.html")),
 "ftth-stock-management-software.html": page("ftth-stock-management-software.html", "FTTH stock management software", "FTTH Stock Management Software for ISPs in Pakistan | NexOps", "Stock management software for FTTH and cable operators: ONT serials, drop cable by the metre, connections, complaints, recovery and team stock. Works offline.",
  "FTTH stock management software for ISPs", "NexOps tracks every ONT, set-top box and metre of drop cable, from the store to the customer.",
  s("<div><h2>What it does for an ISP</h2>" + ok(["ONTs and set-top boxes tracked by serial number and MAC", "Drop cable counted by loop reading, in metres", "New connection, complaint, relocation and recovery forms", "Stock issued to staff and accepted by them", "Customer, DC, FAT, GPS and optical power on every job", "Work report for each person and team", "Faulty devices followed to the vendor", "Print, PDF and Excel reports"]) + "</div>" + fig("cabinet", "Stock cabinet with drawers"), c="split fig") \
  + s("<h2>How teams use it</h2>" + facts([("No internet needed", "Staff phones connect to the admin PC or phone over office WiFi or a hotspot."), ("Entries wait their turn", "A phone that is away from the office keeps its entries and sends them when it is back."), ("Your data stays with you", "It is stored on your own PC or phone, with regular backups.")])) \
  + s(f'<div><h2>Price</h2><p class="sub">Paid once, with no monthly fee. The first 7 days are free, and updates are free for one year.</p></div><div>{facts([("Single user", "Rs 3,000. One phone or one PC."), ("Office team", "Rs 12,000. Admin and 10 users, then Rs 500 for each extra user."), ("Online, many branches", "Coming soon, billed monthly.")])}</div>', c="split") \
  + s("<h2>Questions</h2>" + faq([("Does it handle customer billing?", "No. NexOps is for stock and field work only."), ("Can we import our old records?", "Yes, from Excel or CSV. Old records appear in search and customer history without changing your current stock."), ("Which devices does it run on?", "Android 7 or newer, and Windows 10 or 11.")]), c="split") + get("Try NexOps free for 7 days").replace("Phir ek dafa Rs 3,000 se. Koi mahana kiraya nahi.", "Then from Rs 3,000, paid once.") + guides("ftth-stock-management-software.html"), lang="en"),
}


def write(f, t):
    with open(p_(f), "w", encoding="utf-8") as fh:
        fh.write(t)


# Home: sirf dono nishan wale hisse badlein
old = open(p_("index.html"), encoding="utf-8").read()
T1, T2, E1 = "<!--nx:top-->", "<!--/nx:top-->", "<!--nx:end-->"
a, b = old.index(T2), old.index(E1)
write("index.html", home_top + T2 + old[a + len(T2):b] + E1 + home_end)
for f, t in PAGES.items():
    write(f, t)
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{f}</loc><lastmod>{TODAY}</lastmod></url>\n" for f in ["", *PAGES]) + "</urlset>\n")
write("404.html", head("404.html", "Page nahi mila | NexOps", "Ye page nahi mila.", ld="{}").replace('content="index,follow,max-image-preview:large"', 'content="noindex"').replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="/">', 1) + '<section class="hero"><div class="wrap"><h1>Ye page nahi mila</h1><p class="sub">Shayad link purana hai.</p></div></section>' + guides() + FOOT)
print("pages:", len(PAGES) + 1, "version", VER)
