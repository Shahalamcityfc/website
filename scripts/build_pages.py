"""Build the English and Bahasa Malaysia SACFC pages. Run from the project root."""
from dataclasses import dataclass
from os import environ
from pathlib import Path
from html import escape
from urllib.parse import urlencode
from city_home import build_home
from match_results import build_results
from season_programme import SQUAD_PROGRAMMES
from social_icons import social_icon
from bilingual import language_switch, write_bilingual_page, assert_complete

ROOT = Path(__file__).resolve().parents[1] / 'dist'
ORIGIN = environ.get('SITE_BASE_URL', 'https://shah-alam-city-fc.latifi-bakhra85.chatgpt.site').rstrip('/')
WHATSAPP = 'https://wa.me/60103865366'
CHANNEL = 'https://whatsapp.com/channel/0029VaoCNrr4inorsdtONQ0m'
ACADEMY_INSTAGRAM = 'https://www.instagram.com/sacfcacademy?srtk=dXo0Yzg3Zm96M3l5&utm_source=qr'
ACADEMY_WHATSAPP = 'https://wa.me/60183676442'
ACADEMY_VENUE = 'Sportizza, Batu 3, Shah Alam'
ACADEMY_DIRECTIONS = 'https://www.google.com/maps/search/?' + urlencode({'api': 1, 'query': ACADEMY_VENUE})
ACADEMY_TRAINING = 'Saturdays and Sundays, 10 am to noon'
RECRUITMENT_PAGE = 'academy-recruitment-2027.html'
RECRUITMENT_TITLE = '2027 Academy recruitment is open'
RECRUITMENT_POSTER = 'assets/academy/recruitment-2027.jpg'
RECRUITMENT_WHATSAPP = 'https://wa.me/message/75KBEJS2OHQLI1?src=qr'
ELITE_TRIAL_PAGE = 'u14-elite-trials.html'
ELITE_TRIAL_TITLE = 'Open trials for the U14 Elite squad'
ELITE_TRIAL_POSTER = 'assets/academy/u14-elite-2026-12-12.jpg'
ELITE_TRIAL_VENUE = 'Footballhub @ Bandar Seri Coalfields'
GIRLS_QF_PAGE = 'girls-quarter-finals-2026.html'
GIRLS_QF_TITLE = 'SACFC Girls U12 and U15 teams reach quarter-finals on tournament debut'
GIRLS_QF_DESCRIPTION = 'Shah Alam City FC’s U12 and U15 girls’ teams reached the quarter-finals of the Sime Darby FC tournament on their debut.'
GIRLS_QF_HERO = 'assets/news/girls-qf-hero.webp'
WEEKLY_PAGE = 'weekly-news-2026-12-22.html'
WEEKLY_TITLE = 'SACFC Weekly News Update'
WEEKLY_DESCRIPTION = 'Pre-season is underway, girls’ recruitment is open, U14 Elite trials continue and 2027 sponsorship opportunities are available.'
WEEKLY_HERO = 'assets/news/weekly-news-hero.webp'
PROGRAMME_PAGE = 'programme-2027.html'
PROGRAMME_TITLE = 'SACFC’s 2027 programme'
PROGRAMME_DESCRIPTION = 'See which competitions our first team, Elite, Girls and Academy squads are preparing for in 2027.'
PROGRAMME_COVER = 'assets/news/programme-2027-cover.jpg?v=2'
PROGRAMME_POSTER = 'assets/news/programme-2027.png?v=2'
CLUB_PROFILE = 'assets/club-profile/sacfc-2027-en.pdf?v=2'
SPORTS_COMMISSIONER = 'Sports Commissioner of Malaysia'
CLUB_REGISTRATION_NO = 'C-SGR-00022'
SOCIAL = [
    ('Instagram', 'https://www.instagram.com/shahalamcityfc?igsh=MWU1eXp4MG12eWl3dw%3D%3D&utm_source=qr'),
    ('Instagram SACFC Academy', ACADEMY_INSTAGRAM),
    ('Facebook', 'https://www.facebook.com/ShahAlamCityFC?mibextid=LQQJ4d'),
    ('TikTok', 'https://www.tiktok.com/@shahalamcityfootballclub?_t=8qEJyOlxfO9&_r=1'),
    ('Threads', 'https://www.threads.net/@shahalamcityfc'),
    ('YouTube', 'https://youtube.com/@shahalamcityfc?si=oYxHAAKX7q2wdd8D'),
    ('WhatsApp Channel', CHANNEL),
]
NAV = [('Home', 'index.html'), ('Club', 'club.html'), ('Teams', 'teams.html'), ('Matches', 'match-centre.html'),
       ('Academy', 'academy.html'), ('Partnerships', 'partners.html')]
SPONSORS = [
    ('KMCM JRSY', 'kmcm-jrsy.png', 1000, 1000),
    ('MAGPHY', 'magphy.webp', 768, 384),
    ('365 Travel & Tours', '365-travel-tours.png', 1000, 1000),
    ('Carabao', 'carabao.png', 1000, 1000),
    ('Sri Rampai G7 Seafood', 'sri-rampai-g7-seafood.png', 1000, 1000),
    ('Saladin Visuals', 'saladin-visuals.png', 1000, 1000),
]


@dataclass(frozen=True)
class TeamPhoto:
    path: str
    size: tuple[int, int]
    alt: str

    def image(self, *, priority=False):
        width, height = self.size
        loading = 'fetchpriority="high"' if priority else 'loading="lazy"'
        return (f'<img src="{self.path}" width="{width}" height="{height}" '
                f'alt="{escape(self.alt)}" {loading}>')


ACADEMY_PHOTOS = {
    'U8': TeamPhoto('assets/academy/u8-team.webp', (1600, 900), 'Shah Alam City FC U8 academy team'),
    'U10': TeamPhoto('assets/academy/u10-team.webp', (1200, 1600), 'Shah Alam City FC U10 academy team'),
    'U12': TeamPhoto('assets/academy/u12-team.webp', (1080, 810), 'Shah Alam City FC U12 academy team'),
    'U16': TeamPhoto('assets/academy/u16-team.webp', (1600, 1066), 'Shah Alam City FC U16 academy team'),
}
ACADEMY_PROMO_PHOTO = TeamPhoto(
    'assets/academy/training-promo.webp', (1600, 1067),
    'A SACFC Academy player training with a football',
)
FIRST_TEAM_PHOTO = TeamPhoto(
    'assets/first-team/team-lineup.webp', (1600, 1066),
    'The Shah Alam City FC first team lines up before a match',
)


@dataclass(frozen=True)
class Person:
    name: str
    photo: str
    roles: tuple[str, ...]
    co_founder: bool = False
    size: tuple[int, int] = (1000, 1250)
    position: str = ''


PEOPLE = {
    'latifi-bakhra': Person(
        'Latifi Bakhra', 'assets/portraits/drive-8547.webp',
        ('CEO & Club President',), co_founder=True),
    'khairulakarmin': Person(
        'Khairulakramin', 'assets/portraits/drive-8524.webp',
        ('Chief Operating Officer (COO)', 'U14 Elite Team Head Coach'), co_founder=True),
    'saiful-shaheen': Person(
        'Saiful Shaheen', 'assets/portraits/drive-8536.webp',
        ('Chief Financial Officer (CFO)', 'First Team Head Coach'), co_founder=True),
    'melvyn-khoo': Person(
        'Melvyn Khoo Hiok Tong', 'assets/portraits/drive-8416.webp',
        ('Head of Academy Development', 'U16 Elite Head Coach')),
    'muhammad-syamim': Person(
        'Muhammad Syamim', 'assets/portraits/drive-8408.webp',
        ('Head of Media', 'SACFC Academy Admin', 'SACFC Girls Team Head Coach')),
    'afiq-amrie': Person(
        'Afiq Amrie', 'assets/people/afiq-amrie.webp',
        ('Head of Admin & Club Secretary',), size=(900, 1600), position='50% 17%'),
    'muhammad-afiq': Person(
        'Afiq Firdaus', 'assets/portraits/drive-9257.webp', ('U8 Coach',)),
    'ikwan-nur-hadri': Person(
        'Ikwan Nur Hadri', 'assets/portraits/drive-8504.webp', ('U10 Coach',)),
    'muhammad-afif-qusairy': Person(
        'Muhammad Afif Qusairy', 'assets/portraits/drive-8484.webp', ('U12 Coach',)),
    'akil-mokhtar': Person(
        'Akil Mokhtar', 'assets/portraits/drive-8518.webp', ('U14 Elite Assistant Head Coach',)),
    'muhamad-syauki': Person(
        'Muhamad Syauki', 'assets/portraits/drive-8436.webp', ('U16 Coach',)),
    'muhammad-haziq': Person(
        'Muhammad Haziq', 'assets/portraits/drive-8465.webp', ('U16 Coach',)),
    'mohd-nasarudin': Person(
        'Mohd Nasarudin', 'assets/portraits/drive-8423.webp', ('Goalkeeper Coach',)),
    'muhammad-muzakkir': Person(
        'Muhammad Muzakkir', 'assets/portraits/photos-8534.webp',
        ('U14 Elite Team Manager', 'Special Task Officer')),
    'muhammad-izzat': Person(
        'Muhammad Izzat', 'assets/people/muhammad-izzat.webp', ('First Team Manager',),
        size=(1600, 1071), position='60% 50%'),
    'muhammad-aiman': Person(
        'Muhammad Nasyriq Aiman', 'assets/people/muhammad-aiman.webp', ('Video Editor',),
        size=(1200, 1800), position='50% 85%'),
}
TOP_MANAGEMENT = ('latifi-bakhra', 'khairulakarmin', 'saiful-shaheen')
DIVISION_HEADS = ('melvyn-khoo', 'muhammad-syamim', 'afiq-amrie')
COACHES = (
    'muhammad-afiq', 'ikwan-nur-hadri', 'muhammad-afif-qusairy', 'akil-mokhtar',
    'muhamad-syauki', 'muhammad-haziq', 'mohd-nasarudin',
)
TEAM_STAFF = ('muhammad-izzat', 'muhammad-muzakkir', 'muhammad-aiman')

CAPTIONS = [
    ('Moving the game forward', 'pitch'), ('Competing in the air', 'pitch'),
    ('Playing through pressure', 'pitch'), ('Every challenge matters', 'pitch'),
    ('Together on the pitch', 'pitch'), ('Commitment in every duel', 'pitch'),
    ('Keeping the ball moving', 'pitch'), ('Finding the next pass', 'pitch'),
    ('First-team matchday action', 'pitch'), ('Making the run', 'pitch'),
    ('Together before the game', 'club'), ('The Shah Alam City FC first team', 'club'),
    ('One team. One purpose.', 'club'), ('Preparation on the touchline', 'club'),
    ('Composure on the ball', 'pitch'), ('The team behind the team', 'club'),
    ('A moment on the touchline', 'club'), ('Ready to represent our city', 'club'),
    ('Taking the game to the opposition', 'pitch'), ('Following the play', 'pitch'),
    ('Connection on the touchline', 'club'), ('Inside the team huddle', 'club'),
    ('Driving forward', 'pitch'), ('A moment between the posts', 'pitch'),
    ('Playing with purpose', 'pitch'), ('Listening. Learning. Preparing.', 'club'),
    ('The next pass', 'pitch'), ('Finding space', 'pitch'),
    ('Every yard counts', 'pitch'), ('A shared commitment', 'club'),
    ('Shah Alam City FC in action', 'pitch'),
]

def pic(number, cls='', priority=False, alt=None):
    caption = alt or CAPTIONS[number-1][0] + ' — Shah Alam City FC'
    return (f'<img class="{cls}" src="assets/first-team/photo-{number:02d}.webp" '
            f'alt="{escape(caption)}" width="1500" height="1000" '
            + ('fetchpriority="high"' if priority else 'loading="lazy"') + '>')

def button(label, url, style='', external=False):
    target = ' target="_blank" rel="noopener noreferrer"' if external else ''
    return f'<a class="button {style}" href="{escape(url)}"{target}>{label}</a>'

def heading(kicker, title, link='', label=''):
    return (f'<div class="section-heading"><div><p class="eyebrow">{kicker}</p><h2>{title}</h2></div>'
            + (f'<a class="text-link" href="{link}">{label}</a>' if link else '') + '</div>')

def header(current):
    page_filename = current
    social_links = dict(SOCIAL)
    if current == 'first-team.html':
        current = 'teams.html'
    nav_items = []
    for label, url in NAV:
        if label == 'Club':
            club_active = current in ('club.html', 'our-people.html', RECRUITMENT_PAGE, ELITE_TRIAL_PAGE, PROGRAMME_PAGE)
            nav_items.append(f'''<div class="nav-group{' is-current' if club_active else ''}"><a href="club.html"{' aria-current="page"' if current=='club.html' else ''}>Club</a><button class="nav-submenu-toggle" type="button" aria-label="Show Club menu" aria-controls="club-menu" aria-expanded="false"><span aria-hidden="true">⋯</span></button><div class="nav-submenu" id="club-menu" hidden><a href="club.html"{' aria-current="page"' if current=='club.html' else ''}>Our story</a><a href="our-people.html"{' aria-current="page"' if current=='our-people.html' else ''}>Our people</a></div></div>''')
        else:
            nav_items.append(f'<a href="{url}"'+(' aria-current="page"' if url==current else '')+f'>{label}</a>')
    nav = ''.join(nav_items)
    return f'''<a class="skip-link" href="#main">Skip to content</a>
    <div class="topbar"><div class="container topbar-inner"><span>SHAH ALAM, SELANGOR <i></i> EST. 2018</span>
    <div><a href="{escape(social_links['Facebook'])}" target="_blank" rel="noopener noreferrer">Facebook</a><a href="{escape(social_links['Instagram'])}" target="_blank" rel="noopener noreferrer">Instagram</a><a href="{CHANNEL}" target="_blank" rel="noopener noreferrer">WhatsApp Channel</a>{language_switch(page_filename)}</div></div></div>
    <header class="site-header"><div class="container nav-wrap">
    <a class="brand" href="index.html" aria-label="Shah Alam City FC home"><img src="assets/crest.png" width="66" height="66" alt="Shah Alam City FC crest"><span>SHAH ALAM<small>CITY FOOTBALL CLUB</small></span></a>
    <button class="menu-toggle" type="button" aria-label="Open menu" aria-controls="main-nav" aria-expanded="false"><span></span><span></span></button>
    <nav id="main-nav" aria-label="Main navigation">{nav}<a class="nav-cta" href="contact.html">Get in touch </a></nav></div></header>'''

def footer():
    socials=''.join(f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer"><span class="social-link-label">{social_icon(label)}<span>{label}</span></span></a>' for label,url in SOCIAL)
    return f'''<footer id="hubungi"><div class="container">
    <div class="footer-top"><div class="footer-about"><a class="brand" href="index.html"><img src="assets/crest.png" width="78" height="78" alt="Shah Alam City FC crest"><span>SHAH ALAM<small>CITY FOOTBALL CLUB</small></span></a><p>From Shah Alam. For Shah Alam.<br>One city. One pack.</p></div>
    <div class="footer-links"><h3>THE CLUB</h3><a href="club.html">Our story</a><a href="our-people.html">Our people</a><a href="first-team.html">First team</a><a href="academy.html">Academy</a><a href="match-centre.html">Match centre</a><a href="partners.html">Partner with us</a></div>
    <div class="footer-links"><h3>CONTACT</h3><a href="mailto:admin@shahalamcityfc.com">admin@shahalamcityfc.com</a><a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">+60 10-386 5366</a><a href="{escape(ACADEMY_DIRECTIONS)}" target="_blank" rel="noopener noreferrer"><span>Academy</span><br>{ACADEMY_VENUE}</a></div>
    <div class="footer-links social-links"><h3>FOLLOW OUR SOCIAL MEDIA</h3>{socials}</div></div>
    <div class="footer-registration-grid">
        <section class="footer-registrations" id="ssm-registration" aria-labelledby="ssm-registration-title">
            <h2 id="ssm-registration-title">SSM Business Registrations</h2>
            <dl>
                <div>
                    <dt>SACFC MANAGEMENT ENTERPRISE</dt>
                    <dd>Registration No. <span>202403033308 (IP0593428-V)</span></dd>
                </div>
                <div>
                    <dt>WOLVES EVENTS MANAGEMENT</dt>
                    <dd>Registration No. <span>202603175883 (SA0655221-X)</span></dd>
                </div>
            </dl>
        </section>
        <section class="footer-registrations" id="sports-registration" aria-labelledby="sports-registration-title">
            <h2 id="sports-registration-title">{SPORTS_COMMISSIONER}</h2>
            <dl>
                <dt>Kelab Bolasepak Shah Alam City</dt>
                <dd>Registration No. <span>{CLUB_REGISTRATION_NO}</span></dd>
            </dl>
        </section>
    </div>
    <div class="footer-bottom"><span>© <span id="copyright-year">2026</span> Shah Alam City FC.</span><span>OUR CITY. OUR COLOURS. OUR CLUB.</span><a href="#top">BACK TO TOP</a></div></div></footer>
    <dialog class="lightbox" id="gallery-dialog" aria-label="First-team photo viewer"><button class="dialog-close" type="button" aria-label="Close photo">×</button><div class="lightbox-stage"><button class="photo-prev" type="button" aria-label="Previous photo">Previous</button><img id="gallery-image" src="assets/first-team/photo-09.webp" alt=""><button class="photo-next" type="button" aria-label="Next photo">Next</button></div><div class="lightbox-caption"><p id="gallery-caption"></p><span id="gallery-count" aria-live="polite"></span></div></dialog>'''

def shell(filename, title, description, body, hero_image='assets/first-team/photo-09.webp'):
    html=f'''<!doctype html>
<html lang="en" data-page="{filename}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} | Shah Alam City FC</title><meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#5b142b"><meta property="og:title" content="{escape(title)} | Shah Alam City FC"><meta property="og:description" content="{escape(description)}"><meta property="og:type" content="website"><meta property="og:image" content="{ORIGIN}/{hero_image}"><meta property="og:locale" content="en_GB">
<link rel="icon" href="assets/favicon.png"><link rel="stylesheet" href="styles.css?v=5b142b.4"><link rel="stylesheet" href="city-concept.css?v=5b142b"><script src="language.js"></script><script src="app.js" defer></script>
</head><body id="top" class="city-concept{' city-home' if filename=='index.html' else ''}">{header(filename)}<main id="main">{body}</main>{footer()}</body></html>'''
    write_bilingual_page(ROOT, filename, html, ORIGIN)

def photo_grid(numbers):
    cards=[]
    for n in numbers:
        caption, category = CAPTIONS[n-1]
        album_label = 'MATCHDAY' if category == 'pitch' else 'BEHIND THE SCENES'
        cards.append(f'''<button class="gallery-item" type="button" data-photo="assets/first-team/photo-{n:02d}.webp"
        data-caption="{escape(caption)}" aria-label="Open photo: {escape(caption)}">
        {pic(n)}<span><small>{album_label}</small><strong>{escape(caption)}</strong></span></button>''')
    return '<div class="gallery-grid">'+''.join(cards)+'</div>'

def page_hero(kicker,title,copy,number=12,cls=''):
    return f'''<section class="page-hero {cls}">{pic(number,'cover',True)}<div class="hero-overlay"></div><div class="container page-hero-inner"><p class="eyebrow light">{kicker}</p><h1>{title}</h1><p>{copy}</p></div></section>'''

def compact_cta(title='YOUR NEXT CHAPTER<br>STARTS HERE.',copy='Parents, guardians and adult players can contact our team about trials, training and the right pathway.',label='Start a conversation',url='contact.html'):
    return f'<section class="compact-cta"><div class="container"><div><p class="eyebrow">BE PART OF THE WOLVES</p><h2>{title}</h2><p>{copy}</p></div>{button(label,url,"button-dark")}</div></section>'

def fixture_card():
    return f'''<article class="fixture-card"><div class="card-top"><span class="eyebrow">FIRST TEAM</span><a href="match-centre.html">MATCH CENTRE</a></div><div class="fixture-content"><img src="assets/crest.png" width="88" height="88" alt="Shah Alam City FC crest"><div><p class="mini-label">NEXT FIXTURE</p><h3>THE NEXT CHALLENGE<br>IS ON THE HORIZON.</h3><p>Match details will appear here once confirmed by the club.</p></div></div><div class="fixture-foot"><span><small>DATE &amp; VENUE</small>To be announced</span><a class="text-link" href="{CHANNEL}" target="_blank" rel="noopener noreferrer">Get match updates </a></div></article>'''

def milestone():
    return f'''<a class="milestone-card" href="first-team.html#season">{pic(13)}<div><p class="eyebrow light">THE NEXT CHAPTER</p><h3>DIVISION ONE.<br>HERE WE COME.</h3><p>Promotion earned in 2026.<br>FAS Division 1 · 2027 season.</p><span class="text-link">Follow the journey </span></div></a>'''

def pathway():
    stages=[('01','GRASSROOTS','U8 · U10','Discover the game. Build confidence.'),('02','DEVELOPMENT','U12 · U14 · U16','Refine technique. Understand the game.'),('03','YOUTH','U18','Develop consistency. Prepare for senior football.'),('04','SENIOR','FIRST TEAM','Represent the club and our city.')]
    return '<ol class="pathway">'+''.join(f'<li><span>{no}</span><div><small>{label}</small><h3>{age}</h3><p>{text}</p></div></li>' for no,label,age,text in stages)+'</ol>'

def partner_options():
    options = [
        ('club-kit', 'Club & kit', 'Back the first team in FAS Division 1. Discuss your logo on team shirts, matchday graphics or highlight videos.'),
        ('academy', 'Academy, elite squads & community', 'Fund a clinic, training equipment or tournament places for our academy, girls’ team or U14 and U16 Elite squads.'),
        ('in-kind', 'Products & services', 'Provide drinks, equipment, recovery services or media support for a team or club event.'),
    ]
    cards = []
    for key, title, copy in options:
        query = urlencode({'topic': 'Sponsorship', 'partnership': key})
        cards.append(f'''<article><h3>{escape(title)}</h3><p>{escape(copy)}</p>
            <a class="text-link" href="contact.html?{escape(query)}#enquiry-form">Discuss a partnership</a></article>''')
    return '<div class="partner-options sponsorship-options">' + ''.join(cards) + '</div>'


def sponsor_audience():
    channels = dict(SOCIAL)
    rows = [
        ('Instagram', '19 Aug – 16 Nov 2026', '820,650', '161,898', ''),
        ('Facebook', '90 days', '270k', '149k', ''),
        ('TikTok', '17 Aug – 31 Oct 2026', '408.2k', '220.7k', '18 Sep – 16 Nov 2026'),
        ('Threads', '90 days', '69,496', '27,460', ''),
    ]
    table_rows = []
    for platform, period, views, viewers, viewer_period in rows:
        table_rows.append(f'''<tr><th scope="row"><a class="inline-link" href="{escape(channels[platform])}">{platform}</a></th>
            <td>{views}<small>{period}</small></td><td>{viewers}<small>{viewer_period or period}</small></td></tr>''')
    more_channels = ''.join(
        f'<a class="social-link-label" href="{escape(channels[name])}">{social_icon(name)}<span>{name}</span></a>'
        for name in ('Instagram SACFC Academy', 'YouTube', 'WhatsApp Channel')
    )
    return f'''<section class="section partner-audience" id="digital-audience" aria-labelledby="audience-title">
      <div class="container audience-grid">
        <div><h2 id="audience-title">Our digital audience</h2>
          <p>On Facebook, 21.9% of the club’s followers are in Shah Alam and 94.5% are in Malaysia.</p>
          <p>The club’s Instagram account had 9,464 followers on 16 November 2026.</p>
          <div class="audience-channels">{more_channels}</div>
        </div>
        <div><table class="audience-table">
          <caption>Club account insights recorded on 18 November 2026</caption>
          <thead><tr><th scope="col">Platform</th><th scope="col">Views</th><th scope="col">Viewers</th></tr></thead>
          <tbody>{''.join(table_rows)}</tbody>
        </table><p class="audience-note">TikTok counts post views. Instagram may include views on Facebook. People can view content more than once and use several platforms.</p></div>
      </div></section>'''

def sponsor_section(compact=False):
    cards = ''.join(
        f'<li class="sponsor-card"><div class="sponsor-mark"><img src="assets/sponsors/{filename}" '
        f'alt="{escape(name)} logo" width="{width}" height="{height}" loading="lazy"></div>'
        f'<p>{escape(name)}</p></li>' for name, filename, width, height in SPONSORS)
    title = 'BACKING THE WOLVES.' if compact else 'THE TEAM<br>BEHIND OUR TEAM.'
    section_heading = heading('OUR SPONSORS', title,
        'partners.html#sponsors' if compact else '', 'Meet our sponsors')
    copy = '' if compact else '<p class="sponsor-intro">Thank you to the sponsors supporting Shah Alam City FC and our football community.</p>'
    return (f'<section class="section sponsor-section{ " sponsor-section-compact" if compact else ""}" id="sponsors">'
        f'<div class="container">{section_heading}{copy}'
        f'<ul class="sponsor-grid" aria-label="Shah Alam City FC sponsors">{cards}</ul></div></section>')

def person_image(person):
    width, height = person.size
    position = f' style="object-position:{person.position}"' if person.position else ''
    return (f'<img src="{person.photo}" alt="{escape(person.name)}" '
            f'width="{width}" height="{height}" loading="lazy"{position}>')


def people_cards(slugs, grid_class='', name_level=3):
    cards = []
    name_tag = f'h{name_level}'
    for slug in slugs:
        person = PEOPLE[slug]
        founder = '<p class="person-founder">CO-FOUNDER</p>' if person.co_founder else ''
        role, *secondary_roles = person.roles
        secondary = ''.join(f'<p class="person-second-role">{escape(title)}</p>' for title in secondary_roles)
        cards.append(f'''<article class="person-card" id="{slug}" aria-labelledby="name-{slug}">
        <div class="person-photo">{person_image(person)}</div>
        <div class="person-details">{founder}<{name_tag} class="person-name" id="name-{slug}">{escape(person.name)}</{name_tag}>
        <p class="person-role">{escape(role)}</p>{secondary}</div></article>''')
    return f'<div class="people-grid {grid_class}">' + ''.join(cards) + '</div>'

def academy_faq():
    return f'''<div class="faq-list">
    <details><summary>Does my child need experience to join?<span>+</span></summary><p>Beginners are welcome to enquire. Our team can recommend a group based on the player’s age and experience.</p></details>
    <details><summary>Where does academy training take place?<span>+</span></summary><p>Training takes place at <strong>{ACADEMY_VENUE}</strong>.</p></details>
    <details><summary>How can I enquire about a trial?<span>+</span></summary><p><a class="inline-link" href="{ACADEMY_WHATSAPP}" target="_blank" rel="noopener noreferrer">Ask En. Syamim on WhatsApp about available trial slots.</a></p></details>
    <details><summary>How do I choose the right age group?<span>+</span></summary><p>If you are unsure, choose “Help me choose” in the enquiry form. Our team will guide you based on age, experience and available groups.</p></details></div>'''

founder_portraits = ''.join(person_image(PEOPLE[slug]) for slug in TOP_MANAGEMENT)
recruitment_date = '<time datetime="2026-11-17">17 November 2026</time>'
elite_news_date = '<time datetime="2026-11-24">24 November 2026</time>'
programme_date = '<time datetime="2026-11-27">27 November 2026</time>'
girls_qf_date = '<time datetime="2026-12-15">15 December 2026</time>'
weekly_news_date = '<time datetime="2026-12-22">22 December 2026</time>'
club_news = f'''<section class="section club-news" id="club-news" aria-labelledby="club-news-title">
  <div class="container">
    <div class="city-section-title"><h2 id="club-news-title">Club News</h2></div>
    <div class="club-news-list">
    <a class="club-news-card feature-news-card" href="{WEEKLY_PAGE}">
      <img src="{WEEKLY_HERO}" width="1600" height="1067" alt="" loading="lazy">
      <div class="club-news-card-copy">
        {weekly_news_date}
        <h3>{WEEKLY_TITLE}</h3>
        <p>Pre-season action, girls’ recruitment, U14 Elite trials and 2027 sponsorship.</p>
        <span class="text-link">Read the story</span>
      </div>
    </a>
    <a class="club-news-card feature-news-card" href="{GIRLS_QF_PAGE}">
      <img src="{GIRLS_QF_HERO}" width="1600" height="1067" alt="" loading="lazy">
      <div class="club-news-card-copy">
        {girls_qf_date}
        <h3>{GIRLS_QF_TITLE}</h3>
        <p>SACFC Girls U12 and U15 reached the quarter-finals on their tournament debut.</p>
        <span class="text-link">Read the story</span>
      </div>
    </a>
    <a class="club-news-card programme-news-card" href="{PROGRAMME_PAGE}">
      <img src="{PROGRAMME_COVER}" width="1122" height="656" alt="" loading="lazy">
      <div class="club-news-card-copy">
        {programme_date}
        <h3>{PROGRAMME_TITLE}</h3>
        <p>{PROGRAMME_DESCRIPTION}</p>
        <span class="text-link">View the programme</span>
      </div>
    </a>
    <a class="club-news-card trial-news-card" href="{ELITE_TRIAL_PAGE}">
      <img src="{ELITE_TRIAL_POSTER}" width="1122" height="1402" alt="" loading="lazy">
      <div class="club-news-card-copy">
        {elite_news_date}
        <h3>{ELITE_TRIAL_TITLE}</h3>
        <p>Players born in 2014 can attend the selection session on 12 December.</p>
        <span class="text-link">View trial details</span>
      </div>
    </a>
    <a class="club-news-card" href="{RECRUITMENT_PAGE}">
      {ACADEMY_PROMO_PHOTO.image()}
      <div class="club-news-card-copy">
        {recruitment_date}
        <h3>{RECRUITMENT_TITLE}</h3>
        <p>Boys and girls aged 6–13 can register for the 2027 intake.</p>
        <span class="text-link">Read announcement</span>
      </div>
    </a>
    </div>
  </div>
</section>'''
home = build_home(pic, button, sponsor_section, SOCIAL, CHANNEL, founder_portraits, ACADEMY_PHOTOS, club_news)
shell('index.html','One City. One Pack.','The official Shah Alam City FC website. First-team football, academy pathways, club stories and partnerships. From Shah Alam. For Shah Alam.',home)

programme_sections = []
for squad, ages, competitions in SQUAD_PROGRAMMES:
    age_line = f' <small>{escape(ages)}</small>' if ages else ''
    items = ''.join(f'<li>{escape(name)}</li>' for name in competitions)
    programme_sections.append(
        f'<section><h2>{escape(squad)}{age_line}</h2>'
        f'<ul class="recruitment-competitions">{items}</ul></section>'
    )
programme_article = f'''<article class="section club-news-post">
  <div class="container club-news-post-grid">
    <div>
      <div class="club-news-post-meta"><a class="inline-link" href="index.html#club-news">Club News</a>{programme_date}</div>
      <h1>{PROGRAMME_TITLE}</h1>
      <p class="club-news-post-intro">Our first team steps up to FAS Division 1 in 2027, while our U12 and U16 girls’ squads prepare for FAM Liga Puteri.</p>
      <div class="programme-squads">{''.join(programme_sections)}</div>
    </div>
    <figure class="recruitment-poster">
      <img src="assets/news/programme-2027.webp?v=2" width="1122" height="1402" alt="Official SACFC 2027 programme poster in Bahasa Malaysia" fetchpriority="high">
      <figcaption><a class="inline-link" href="{PROGRAMME_POSTER}" target="_blank" rel="noopener noreferrer">View full poster</a></figcaption>
    </figure>
  </div>
</article>'''
shell(PROGRAMME_PAGE, PROGRAMME_TITLE, PROGRAMME_DESCRIPTION, programme_article, PROGRAMME_COVER)

academy_recruitment = f'''<article class="section club-news-post">
  <div class="container club-news-post-grid">
    <div>
      <div class="club-news-post-meta"><a class="inline-link" href="index.html#club-news">Club News</a>{recruitment_date}</div>
      <h1>{RECRUITMENT_TITLE}</h1>
      <p class="club-news-post-intro">SACFC Academy welcomes boys and girls aged 6–13 who want to play competitively for The Wolves.</p>
      <h2>Competitions</h2>
      <ul class="recruitment-competitions">
        <li>FAS Grassroot League 2027</li>
        <li>FAM Liga Puteri 2027</li>
      </ul>
      <dl class="recruitment-details">
        <div><dt>Training schedule</dt><dd>{ACADEMY_TRAINING}</dd></div>
        <div><dt>Training venue</dt><dd>{ACADEMY_VENUE}</dd><dd><a class="inline-link" href="{escape(ACADEMY_DIRECTIONS)}" target="_blank" rel="noopener noreferrer">Get directions</a></dd></div>
      </dl>
      <div class="recruitment-actions">
        {button('Register now',RECRUITMENT_WHATSAPP,'button-maroon',external=True)}
        <a class="inline-link" href="academy.html#academy-registration">Academy fees and registration</a>
      </div>
    </div>
    <figure class="recruitment-poster">
      <img src="{RECRUITMENT_POSTER}" width="1025" height="1280" alt="SACFC Academy 2027 recruitment poster with registration QR code" fetchpriority="high">
      <figcaption><a class="inline-link" href="{RECRUITMENT_POSTER}" target="_blank" rel="noopener noreferrer">View full poster</a></figcaption>
    </figure>
  </div>
</article>'''
shell(RECRUITMENT_PAGE, RECRUITMENT_TITLE, 'SACFC Academy is recruiting boys and girls aged 6–13 for the FAS Grassroot League and FAM Liga Puteri in 2027.', academy_recruitment, RECRUITMENT_POSTER)

elite_trial_description = 'SACFC invites Elite and AT players born in 2014 to try out for the 2027/28 U14 Elite squad.'
elite_trial_map = 'https://www.google.com/maps/search/?' + urlencode({'api': 1, 'query': ELITE_TRIAL_VENUE})
elite_trial = f'''<article class="section club-news-post">
  <div class="container club-news-post-grid">
    <div>
      <div class="club-news-post-meta"><a class="inline-link" href="index.html#club-news">Club News</a>{elite_news_date}</div>
      <h1>{ELITE_TRIAL_TITLE}</h1>
      <p class="club-news-post-intro">{elite_trial_description}</p>
      <dl class="recruitment-details">
        <div><dt>Trial session</dt><dd><time datetime="2026-12-12T08:00:00+08:00">Saturday, 12 December 2026 at 8.00 am</time></dd></div>
        <div><dt>Trial venue</dt><dd>{ELITE_TRIAL_VENUE}</dd><dd><a class="inline-link" href="{escape(elite_trial_map)}" target="_blank" rel="noopener noreferrer">Get directions</a></dd></div>
        <div><dt>Target competitions for 2027/28</dt><dd>FAS Grassroots League, Milo Cup, MYL and OFL League.</dd></div>
        <div><dt>Squad staff</dt><dd>Khairulakramin leads the squad, with assistant coach Akil Mokhtar and team manager Muhammad Muzakkir.</dd></div>
      </dl>
      <h2>Confirm attendance on WhatsApp</h2>
      <div class="recruitment-actions trial-contacts">
        {button('Coach Kamen · 016-257 3694','https://wa.me/60162573694','button-maroon',external=True)}
        {button('Coach Akil · 013-321 1038','https://wa.me/60133211038','button-dark',external=True)}
      </div>
      <aside class="trial-note"><p>These trials select players for the U14 Elite squad. Regular U14 Academy enrolment has a separate registration process.</p>
        <a class="inline-link" href="contact.html?topic=Academy&amp;category=U14#enquiry-form">Enquire about the U14 Academy</a></aside>
    </div>
    <figure class="recruitment-poster">
      <img src="{ELITE_TRIAL_POSTER}" width="1122" height="1402" alt="Official SACFC U14 Elite open trials poster" fetchpriority="high">
      <figcaption><a class="inline-link" href="{ELITE_TRIAL_POSTER}" target="_blank" rel="noopener noreferrer">View the official poster (English)</a></figcaption>
    </figure>
  </div></article>'''
shell(ELITE_TRIAL_PAGE, ELITE_TRIAL_TITLE, elite_trial_description, elite_trial, ELITE_TRIAL_POSTER)

girls_qf_gallery = [
    ('assets/news/girls-qf-1.webp', 1600, 1066, 'The SACFC squad and coaching staff on the bench during a match.'),
    ('assets/news/girls-qf-2.webp', 1600, 1066, 'A SACFC defender challenges for the ball near the penalty area.'),
    ('assets/news/girls-qf-3.webp', 1600, 1066, 'The coaching staff follow the play from the touchline.'),
    ('assets/news/girls-qf-4.webp', 1600, 1067, 'A SACFC Girls player looks up with the ball at her feet.'),
    ('assets/news/girls-qf-5.webp', 1600, 1067, 'A SACFC Girls player drives forward past a KL Havana defender.'),
    ('assets/news/girls-qf-6.webp', 1600, 1067, 'A SACFC Girls player controls the ball as a KL Havana player closes in.'),
    ('assets/news/girls-qf-7.webp', 1600, 1066, 'A SACFC Girls player battles for the ball near the goal with the referee watching.'),
    ('assets/news/girls-qf-8.webp', 1600, 1067, 'The SACFC goalkeeper clears the ball from the goal area.'),
    ('assets/news/girls-qf-9.webp', 1600, 1067, 'SACFC’s No. 12 closes down a KL Havana player in midfield.'),
    ('assets/news/girls-qf-10.webp', 1600, 1067, 'Two SACFC Girls players contest the ball.'),
]
girls_qf_figures = ''.join(
    f'<figure><img src="{src}" width="{w}" height="{h}" alt="{escape(caption)}" loading="lazy"><figcaption>{escape(caption)}</figcaption></figure>'
    for src, w, h, caption in girls_qf_gallery
)
girls_qf_hero_caption = 'A SACFC Girls player drives forward with the ball.'
girls_qf = f'''<article class="section club-news-post">
  <div class="container club-news-post-grid">
    <div>
      <div class="club-news-post-meta"><a class="inline-link" href="index.html#club-news">Club News</a>{girls_qf_date}</div>
      <h1>{GIRLS_QF_TITLE}</h1>
      <p class="club-news-post-intro">After just three training sessions together, Shah Alam City FC’s Under-12 and Under-15 girls’ teams both reached the quarter-finals of the Sime Darby FC tournament. The two-day competition was the first for both squads, giving the players a result to be proud of as they closed out 2026. The tournament was held from 11 to 13 December at Padang Sime Darby, Bukit Jelutong.</p>
      <p>The coaches and club management thank every player for giving her all on the pitch and every parent who made time to cheer the teams on from the touchline.</p>
      <p>Looking ahead to 2027, SACFC Girls have received an invitation to compete in the FAM Liga Puteri and are also planning to enter the FAS Girls League. The club will now focus on recruiting players and setting a regular training schedule so both squads can keep developing together.</p>
    </div>
    <figure class="recruitment-poster news-hero-figure">
      <img src="{GIRLS_QF_HERO}" width="1600" height="1067" alt="{escape(girls_qf_hero_caption)}" fetchpriority="high">
      <figcaption>{escape(girls_qf_hero_caption)}</figcaption>
    </figure>
  </div>
  <div class="container news-gallery">{girls_qf_figures}</div>
</article>'''
shell(GIRLS_QF_PAGE, GIRLS_QF_TITLE, GIRLS_QF_DESCRIPTION, girls_qf, GIRLS_QF_HERO)

weekly_news_gallery = [
    ('assets/news/weekly-news-1.webp', 1600, 1067, 'A SACFC player drives forward with the ball against Air Selangor.'),
    ('assets/news/weekly-news-2.webp', 1600, 1067, 'SACFC’s No. 20 controls the ball in midfield.'),
    ('assets/news/weekly-news-3.webp', 1600, 1067, 'The SACFC coaching and backroom team before the match.'),
]
weekly_news_figures = ''.join(
    f'<figure><img src="{src}" width="{w}" height="{h}" alt="{escape(caption)}" loading="lazy"><figcaption>{escape(caption)}</figcaption></figure>'
    for src, w, h, caption in weekly_news_gallery
)
weekly_news_hero_caption = 'The SACFC squad before kick-off against Air Selangor.'
weekly_news = f'''<article class="section club-news-post">
  <div class="container club-news-post-grid">
    <div>
      <div class="club-news-post-meta"><a class="inline-link" href="index.html#club-news">Club News</a>{weekly_news_date}</div>
      <h1>{WEEKLY_TITLE}</h1>
      <h2>Pre-season underway as new faces compete for first-team places</h2>
      <p class="club-news-post-intro">SHAH ALAM – Shah Alam City FC (SACFC) have returned to pre-season action as preparations gather pace ahead of the 2027 FAS Division 1 campaign.</p>
      <p>The first team have completed three matches in the Wolves Pre Season League, with the coaching staff taking the opportunity to assess new signings and promising young talents competing for a place in next season’s squad.</p>
      <p>Matches take place every Sunday at Arena 26, Shah Alam, with kick-off times at 4.00pm and 5.30pm.</p>
      <h2>Girls’ recruitment remains open</h2>
      <p>SACFC continue to expand their commitment to girls’ football, with recruitment remaining open for the Under-12 and Under-16 categories.</p>
      <p>Interested players and parents are encouraged to contact our Academy Admin – <a class="inline-link" href="tel:+60183676442">018-367 6442</a>.</p>
      <h2>U14 Elite Squad trials continue</h2>
      <p>The search for promising young talent continues, with the next U14 Elite Squad trial scheduled for 27 December 2026 at 8.00am at Football Hub, Bandar Seri Coalfield.</p>
      <p>Interested players born in 2014 may contact:</p>
      <ul class="recruitment-competitions">
        <li><a class="inline-link" href="tel:+60162573694">Coach Kamen – 016-257 3694</a></li>
        <li><a class="inline-link" href="tel:+60133211038">Coach Akil – 013-321 1038</a></li>
      </ul>
      <h2>2027 sponsorship opportunities</h2>
      <p>SACFC continue to welcome new sponsorship partners ahead of the 2027 season. The club invites businesses and brands to support community football development while gaining meaningful brand exposure through the club’s digital platforms, academy activities and community initiatives.</p>
      <p>For sponsorship enquiries, please contact <a class="inline-link" href="mailto:latifi@shahalamcityfc.com">latifi@shahalamcityfc.com</a>.</p>
      <p><strong>One City. One Team. Shah Alam City FC.</strong></p>
    </div>
    <figure class="recruitment-poster news-hero-figure">
      <img src="{WEEKLY_HERO}" width="1600" height="1067" alt="{escape(weekly_news_hero_caption)}" fetchpriority="high">
      <figcaption>{escape(weekly_news_hero_caption)}</figcaption>
    </figure>
  </div>
  <div class="container news-gallery">{weekly_news_figures}</div>
</article>'''
shell(WEEKLY_PAGE, WEEKLY_TITLE, WEEKLY_DESCRIPTION, weekly_news, WEEKLY_HERO)

first=f'''<section class="first-team-hero"><div class="container first-team-head"><div><p class="eyebrow light">SHAH ALAM CITY FC · FIRST TEAM</p><h1>WE CARRY<br><em>OUR CITY.</em></h1><p>Commitment in every session.<br>Pride in every match.</p></div><figure>{FIRST_TEAM_PHOTO.image(priority=True)}<figcaption>ONE BADGE. ONE TEAM. ONE CITY.</figcaption></figure></div></section>'''
first+=f'''<section class="section"><div class="container intro-grid"><div><p class="eyebrow">THE FIRST TEAM</p><h2>ONE BADGE.<br>EVERY CHALLENGE.</h2></div><div><p class="lead">Our first team represents the ambition, identity and community of Shah Alam City FC.</p><p>We play with purpose: possession, technical quality, tactical understanding and discipline. The work happens together, from the training pitch to the final whistle.</p>{button('Contact team management','contact.html?topic=First+team','button-maroon')}</div></div></section>
<section class="season-section section" id="season"><div class="container season-grid"><div>{pic(13)}</div><div><p class="eyebrow light">OUR NEXT CHAPTER</p><h2>THE STEP UP.<br><em>THE SAME BELIEF.</em></h2><p>After reaching the FAS Division 2 semi-finals in 2026, Shah Alam City FC earned promotion to Division 1 for the 2027 season.</p><div class="season-facts"><div><small>2026</small><strong>FAS DIVISION 2<br>SEMI-FINALISTS</strong></div><div><small>2027</small><strong>FAS DIVISION 1<br>THE NEXT CHAPTER</strong></div></div><a href="match-centre.html" class="text-link">Match centre </a></div></div></section>
<section class="section" id="matchday-photos"><div class="container">{heading('MATCHDAY &amp; BEYOND','CLOSER TO THE TEAM.')}{photo_grid([4,18,20,24,29,21])}</div></section>
<section class="section warm-section"><div class="container">{heading('THE TEAM BEHIND THE TEAM','BUILT TOGETHER.')}<div class="wide-feature">{pic(16)}<div><p class="eyebrow">COACHING &amp; SUPPORT</p><h3>THE WORK<br>BEHIND THE WHISTLE.</h3><p>Coaches, support staff and the community help create the environment in which our players prepare, learn and compete.</p><a class="text-link" href="club.html">Meet the club </a></div></div></div></section>'''
first+=compact_cta('BACK THE BADGE.<br>BUILD THE FUTURE.','Explore how your organisation can support the first team, grassroots football or the wider club.','Become a partner','partners.html')
first = first.replace('Coaches, support staff and the community help create the environment in which our players prepare, learn and compete.', 'Head Coach <a class="inline-link" href="our-people.html#saiful-shaheen">Saiful Shaheen</a> and First Team Manager <a class="inline-link" href="our-people.html#muhammad-izzat">Muhammad Izzat</a> lead our first-team coaching and management.').replace('<a class="text-link" href="club.html">Meet the club </a>', '<a class="text-link" href="our-people.html">Meet our people </a>')
shell('first-team.html','First Team','Meet the Shah Alam City FC first team. Our playing identity, the next chapter in FAS Division 1 and first-team matchday photography.',first,FIRST_TEAM_PHOTO.path)

teams=page_hero('OUR FOOTBALL FAMILY','ONE CLUB.<br><em>MANY JOURNEYS.</em>','A shared identity, from grassroots football to the first team.',13)
teams+=f'''<section class="section"><div class="container">{heading('EXPLORE OUR TEAMS','FIND YOUR PATHWAY.')}
<div class="team-directory"><a class="directory-card directory-featured" href="first-team.html">{FIRST_TEAM_PHOTO.image()}<div><p class="eyebrow light">SENIOR FOOTBALL</p><h2>FIRST TEAM</h2><p>Representing our club and our city in competitive football.</p><span class="text-link">Meet the first team </span></div></a>
<article class="directory-card"><img src="assets/youth.webp" width="1024" height="683" alt="Shah Alam City FC under-18 youth squad" loading="lazy"><div><p class="eyebrow light">YOUTH FOOTBALL</p><h2>U18</h2><p>Developing consistency, competitive experience and the foundations for senior football.</p>{button('Enquire about U18','contact.html?topic=Academy&category=U18')}</div></article>
<article class="directory-card">{ACADEMY_PHOTOS['U16'].image()}<div><p class="eyebrow light">DEVELOPMENT FOOTBALL</p><h2>U16</h2><p>Refining technique, game understanding and discipline as players take the next step.</p>{button('Enquire about U16','contact.html?topic=Academy&category=U16')}</div></article></div></div></section>
<section class="section warm-section"><div class="container intro-grid"><div><p class="eyebrow">THE START OF THE JOURNEY</p><h2>SMALL STEPS.<br>BIG DREAMS.</h2></div><div><p class="lead">Our academy offers a place to learn, enjoy football and grow with a team.</p><p>Explore the age groups, the development pathway and how parents or guardians can enquire about a trial.</p>{button('Visit the academy','academy.html','button-maroon')}</div></div></section>'''
shell('teams.html','Our Teams','Explore Shah Alam City FC: the first team, under-18 youth squad, under-16 development and academy pathway.',teams,'assets/first-team/photo-13.webp')

ages=[
('U8','GRASSROOTS · UNDER 8','DISCOVER FOOTBALL.<br>BUILD CONFIDENCE.','Learn to control the ball, move and play together. Supportive coaching makes every session an enjoyable introduction to the game.'),
('U10','GRASSROOTS · UNDER 10','SHARPEN SKILLS.<br>DARE TO TRY.','Develop individual technique through passing, ball control and game situations. Learn to make decisions and work with teammates.'),
('U12','DEVELOPMENT · UNDER 12','READ THE GAME.<br>BUILD GAME SENSE.','Strengthen technique and understand space, positioning and teamwork. Build the foundations for the next stage of the game.'),
('U14','DEVELOPMENT · UNDER 14','PREPARE TO PLAY.<br>GROW IN DISCIPLINE.','Continue developing technique, tactical understanding and responsibility within the team. Build confidence through training and match experience.'),
('U16','DEVELOPMENT · UNDER 16','DEVELOP YOUR GAME.<br>TAKE THE NEXT STEP.','Refine skills and game understanding in preparation for youth football. Focus on consistency, discipline and team spirit.')]
age_tabs=''.join(f'<button type="button" role="tab" id="age-{age}" aria-controls="panel-{age}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}" data-age="{age}">{age}</button>' for i,(age,*_) in enumerate(ages))
age_panels = []
for i, (age, label, title, description) in enumerate(ages):
    photo = ACADEMY_PHOTOS.get(age)
    panel_class = 'age-panel' if photo else 'age-panel age-panel-text'
    age_panels.append(f'''<div class="{panel_class}" id="panel-{age}" role="tabpanel" aria-labelledby="age-{age}" tabindex="0"{' hidden' if i else ''}>{photo.image() if photo else ''}
    <div><p class="eyebrow light">{label}</p><h3>{title}</h3><p>{description}</p><div class="academy-location"><div>{ACADEMY_VENUE}</div></div>{button(f'Enquire about {age}',f'contact.html?topic=Academy&category={age}','button-white')}<small class="programme-note">Our team will confirm the group, schedule, fees and availability before registration.</small></div></div>''')
academy=f'''<section class="academy-intro"><div class="container"><div><p class="eyebrow">THE WOLVES ACADEMY</p><h1>THE FIRST TOUCH.<br>THE NEXT STEP.<br><em>THEIR OWN JOURNEY.</em></h1><p>Football is a place to belong. We help young players enjoy the game, build strong foundations and grow in confidence.</p>{button('Fees and registration','#academy-registration','button-maroon')}</div><div class="academy-intro-photo">{ACADEMY_PROMO_PHOTO.image(priority=True)}<span>GROWING PLAYERS. BUILDING CHARACTER.</span></div></div></section>
<section class="section academy-signup" id="academy-registration" aria-labelledby="academy-registration-title">
  <div class="container">
    <div class="section-heading"><h2 id="academy-registration-title">Academy registration</h2><a class="inline-link" href="{RECRUITMENT_PAGE}">2027 player recruitment</a></div>
    <div class="academy-signup-grid">
      <div class="academy-signup-fees">
        <dl class="academy-fee-list">
          <div><dt>Registration fee</dt><dd>RM150</dd></div>
          <div><dt>Monthly fee</dt><dd>RM120</dd></div>
        </dl>
        <p>Each player receives two training jerseys and a football.</p>
        {button('Register interest',ACADEMY_WHATSAPP,'button-white',external=True)}
        <p class="academy-signup-contact"><span>En. Syamim</span> · <span>018-367 6442</span></p>
      </div>
      <div class="academy-signup-details">
        <div>
          <h3>Training schedule</h3>
          <p><strong>{ACADEMY_TRAINING}</strong></p>
          <p>Led by qualified and experienced coaches.</p>
          <p class="academy-signup-venue"><strong>{ACADEMY_VENUE}</strong><a class="inline-link" href="{escape(ACADEMY_DIRECTIONS)}" target="_blank" rel="noopener noreferrer">Get directions</a></p>
        </div>
        <div>
          <h3>Annual programme</h3>
          <ul>
            <li>Liga Jr. FAS</li>
            <li>Grassroots leagues</li>
            <li>Carnival tournaments in Malaysia and abroad</li>
          </ul>
          <a class="inline-link" href="#age-groups">Explore our age groups</a>
        </div>
      </div>
    </div>
  </div>
</section>
<section class="section"><div class="container">{heading('THE PLAYER PATHWAY','A FOUNDATION<br>FOR WHAT COMES NEXT.')}<div class="academy-pathway-layout"><p class="lead">Technical, intelligent and disciplined players. Confident people, ready to learn and contribute to a team.</p>{pathway()}</div></div></section>
<section class="section warm-section" id="age-groups"><div class="container">{heading('FIND THE RIGHT START','EXPLORE THE AGE GROUPS.')}<div class="academy-programmes"><div class="age-tabs" role="tablist" aria-label="Academy age groups">{age_tabs}</div>{''.join(age_panels)}</div></div></section>
<section class="section"><div class="container"><div class="three-principles"><div><span>01</span><h3>STRONG FOUNDATIONS</h3><p>Ball control, passing, movement and individual technique.</p></div><div><span>02</span><h3>INTELLIGENT FOOTBALL</h3><p>Reading the game, finding space and making decisions.</p></div><div><span>03</span><h3>VALUES THAT LAST</h3><p>Teamwork, discipline and respect, on and off the pitch.</p></div></div></div></section>
<section class="section warm-section"><div class="container faq-grid"><div><p class="eyebrow">FOR PARENTS &amp; GUARDIANS</p><h2>BEFORE<br>KICK-OFF.</h2><p>Here are a few things to know before getting in touch.</p></div>{academy_faq()}</div></section>'''
academy+=compact_cta('THEIR NEXT STEP.<br>YOUR FIRST ENQUIRY.','Parents and guardians can contact our team to find the right group and confirm a trial session.','Register interest',ACADEMY_WHATSAPP)
academy = academy.replace('</div><div class="academy-intro-photo">', '<a class="text-link academy-people-link" href="our-people.html#football">Meet our coaches </a></div><div class="academy-intro-photo">', 1)
academy = academy.replace('</div><div class="academy-intro-photo">', f'<a class="academy-social-link" href="{escape(ACADEMY_INSTAGRAM)}" target="_blank" rel="noopener noreferrer">{social_icon("Instagram")}<span>Follow SACFC Academy on Instagram</span></a></div><div class="academy-intro-photo">', 1)
shell('academy.html','The Wolves Academy','Explore the Shah Alam City FC academy. Age groups U8 to U16, the player development pathway, location and trial enquiries for parents and guardians.',academy,ACADEMY_PROMO_PHOTO.path)

partners = f'''<section class="partners-hero"><div class="container">
    <div><p class="eyebrow">2027 sponsorship</p><h1>Sponsorship &amp; collaboration</h1>
      <p>Support Shah Alam City FC in FAS Division 1, help equip an academy squad or bring a football programme to local families.</p>
      <div class="partner-actions">{button('Request a sponsorship proposal','contact.html?topic=Sponsorship#enquiry-form','button-dark')}
        <a class="inline-link" href="{CLUB_PROFILE}">2027 club profile (PDF)</a></div></div>
    <div>{FIRST_TEAM_PHOTO.image(priority=True)}<span>Carabao on the first-team shirt</span></div>
</div></section>
<section class="section" id="opportunities"><div class="container">
  <div class="section-heading"><h2>Ways to partner in 2027</h2></div>{partner_options()}
  <p class="small-note">Scope, rights, deliverables and duration are agreed with club management for each partnership.</p>
</div></section>
{sponsor_audience()}
{sponsor_section()}
<section class="section warm-section partner-clinic"><div class="container wide-feature">{ACADEMY_PROMO_PHOTO.image()}
  <div><p class="eyebrow">Example partnership</p><h2>A community football clinic</h2>
    <p>Your organisation could provide training equipment while SACFC coaches run the session. After the clinic, the club can share attendance figures, event photos and views on the posts covering it.</p>
    {button('Discuss a partnership','contact.html?topic=Sponsorship&partnership=academy#enquiry-form','button-maroon')}
  </div></div></section>'''
shell('partners.html','Sponsors & Partnerships','Meet the sponsors supporting Shah Alam City FC. Explore club and kit sponsorship, academy and community support, and product or service partnerships.',partners,'assets/first-team/photo-11.webp')

club=page_hero('FROM SHAH ALAM. FOR SHAH ALAM.','MORE THAN<br><em>90 MINUTES.</em>','A club rooted in its city, built by its people.',13)
club+=f'''<section class="section" id="kelab"><div class="container intro-grid"><div><p class="eyebrow">OUR STORY · EST. 2018</p><h2>ROOTED HERE.<br>GROWING TOGETHER.</h2></div><div><p class="lead">Shah Alam City FC began in 2018 with community spirit and a love of football.</p><p>We give players a place to learn, compete and grow. From grassroots teams to the first team, the aim is a shared football identity and a club that our community can be proud of.</p><p>Our mission is to develop football talent from the grassroots, with the knowledge and guidance to progress in the game. Our vision is to contribute to the development of football in Selangor and Malaysia.</p><div class="registration-note">SHAH ALAM, SELANGOR <span>·</span> <a href="#sports-registration"><span>{SPORTS_COMMISSIONER}</span> · <span>{CLUB_REGISTRATION_NO}</span></a></div></div></div></section>
<section class="section warm-section"><div class="container wide-feature"><img src="assets/flag.webp" width="1080" height="810" alt="Shah Alam City FC flag with the wolf crest" loading="lazy"><div><p class="eyebrow">OUR FOOTBALL</p><h3>POSSESSION<br>WITH PURPOSE.</h3><p>Intelligent, technical and disciplined players. A team that understands the ball, the space and each other.</p><div class="value-tags"><span>TECHNIQUE</span><span>TEAMWORK</span><span>RESPECT</span></div><p>Our values extend beyond the game: confidence, responsibility, resilience and enjoyment.</p></div></div></section>
<section class="section" id="journey"><div class="container journey-layout">
    <div><p class="eyebrow">THE JOURNEY SO FAR</p><h2>EVERY STEP.<br>OUR STORY.</h2><p>A journey shaped by players, coaches, parents, volunteers and the wider Shah Alam community.</p></div>
    <ol class="timeline">
        <li><span>2018</span><div><h3>THE CLUB IS FOUNDED</h3><p>A football club for the Shah Alam community.</p></div></li>
        <li><span>2019</span><div><h3>THE CLUB’S FIRST TITLE</h3><p>The club entered the Shah Alam Community League, won its first title and qualified for the Selangor Champions League play-off.</p></div></li>
        <li><span>2022</span><div><h3>SACFC ACADEMY OPENS</h3><p>SACFC Academy started at the football pitch in Seksyen 24, Shah Alam. As player numbers grew, the academy moved to Sportizza, Batu 3, Shah Alam to meet its training needs.</p></div></li>
        <li><span>2024</span><div><h3>FAS FOUNDATION LEAGUE DEBUT</h3><p>The first team made its debut in the Foundation League organised by the Football Association of Selangor (FAS).</p></div></li>
        <li><span>2025</span><div><h3>FAS DIVISION 2</h3><p>The first team competed in the division in both the 2025 and 2026 seasons.</p></div></li>
        <li><span>2026</span><div><h3>PROMOTION TO FAS DIVISION 1</h3><p>The first team reached the FAS Division 2 semi-finals and earned promotion to FAS Division 1 for the 2027 season.</p></div></li>
    </ol>
</div></section>'''
club+=compact_cta('OUR CLUB.<br>YOUR NEXT CHAPTER.','Join a conversation about football, development, partnerships or supporting the club.','Get in touch','contact.html')
club = club.replace('<div class="registration-note">', '<a class="text-link club-people-link" href="our-people.html">Meet our people </a><div class="registration-note">', 1)
shell('club.html','Our Club','The story of Shah Alam City FC, established in 2018. Our community, football identity, values and journey through Selangor football.',club,'assets/first-team/photo-13.webp')

people=f'''<section class="people-hero"><div class="container"><div class="people-breadcrumb"><a href="club.html">Club</a><span aria-hidden="true">/</span><span>Our people</span></div><div class="people-hero-content"><div><p class="eyebrow light">THE PEOPLE BEHIND THE PACK</p><h1>OUR<br><em>PEOPLE.</em></h1></div><p>Meet the leadership, coaches and staff of Shah Alam City FC. A shared commitment to our club, our players and our community.</p></div></div></section>
<nav class="people-jump" aria-label="Our people sections"><div class="container">
    <a href="#leadership">Top Management</a>
    <a href="#divisions">Heads of Division</a>
    <a href="#football">Coaches</a>
</div></nav>
<section class="section people-section" id="leadership" aria-labelledby="leadership-title"><div class="container">
    <div class="people-section-heading"><h2 id="leadership-title">Top Management</h2></div>
    {people_cards(TOP_MANAGEMENT, 'people-grid-leadership')}
</div></section>
<section class="section people-section warm-section" id="divisions" aria-labelledby="divisions-title"><div class="container">
    <div class="people-section-heading"><h2 id="divisions-title">Heads of Division</h2></div>
    {people_cards(DIVISION_HEADS, 'people-grid-leadership')}
</div></section>
<section class="section people-section" id="football" aria-labelledby="coaches-title"><div class="container">
    <div class="people-section-heading"><h2 id="coaches-title">Coaches</h2></div>
    {people_cards(COACHES, 'people-grid-coaches')}
    <p class="people-cross-reference"><a href="#saiful-shaheen">First Team Head Coach</a><span aria-hidden="true"> · </span><a href="#khairulakarmin">U14 Elite Team Head Coach</a></p>
    <div class="people-staff" id="team-staff">
        <h3>Team Staff</h3>
        {people_cards(TEAM_STAFF, 'people-grid-staff', name_level=4)}
    </div>
</div></section>'''
people+=compact_cta('LET’S TALK<br>FOOTBALL.','Contact the club about our teams, academy, media or partnership opportunities.','Contact the club','contact.html')
shell('our-people.html','Our People','Meet the Shah Alam City FC leadership, coaches and staff. Club co-founders, first-team management, academy coaches, media and administration.',people,PEOPLE['latifi-bakhra'].photo)

matches=f'''<section class="title-section match-centre-title"><div class="container"><p class="eyebrow">FOLLOW THE WOLVES</p><h1>MATCH <em>CENTRE.</em></h1><p>First-team fixtures, results and the next chapter of our football journey.</p></div></section>
<section class="section match-section"><div class="container"><div class="match-tabs" role="tablist" aria-label="Match information"><button id="tab-results" type="button" role="tab" aria-controls="results-panel" aria-selected="true">Results</button><button id="tab-fixtures" type="button" role="tab" aria-controls="fixtures-panel" aria-selected="false" tabindex="-1">Fixtures</button></div>
<div id="results-panel" role="tabpanel" aria-labelledby="tab-results">{build_results(ROOT)}<a class="text-link result-gallery-link" href="first-team.html#matchday-photos">View matchday photos</a></div>
<div id="fixtures-panel" role="tabpanel" aria-labelledby="tab-fixtures" hidden><div class="match-announcement"><img src="assets/crest.png" width="120" height="120" alt="Shah Alam City FC crest"><div><p class="eyebrow">UPCOMING FIRST-TEAM FIXTURES</p><h2>THE NEXT CHALLENGE<br>IS ON THE HORIZON.</h2><p>Upcoming fixtures will be published here once dates, opponents and venues are confirmed by the club.</p>{button('Follow fixture announcements',CHANNEL,'button-maroon',True)}</div></div></div>
</div></section><section class="section warm-section"><div class="container">{heading('OUR NEXT CHAPTER','FAS DIVISION ONE.<br>2027.')}<div class="football-grid">{milestone()}<div class="match-recap"><p class="eyebrow">2026 CAMPAIGN</p><h3>A STEP FORWARD.<br>A SHARED BELIEF.</h3><p>A FAS Division 2 semi-final appearance and promotion for the 2027 season mark another step in the club’s journey.</p><a class="text-link" href="club.html#journey">Explore our story </a></div></div></div></section>'''
shell('match-centre.html','Match Centre','Shah Alam City FC match centre. Follow official fixture announcements, results and the club’s journey into FAS Division 1.',matches)

# Keep shared links to the former gallery working in both languages.
for path, lang, title in (('', 'en', 'Our People'), ('bm/', 'ms', 'Warga Kelab')):
    (ROOT / path / 'gallery.html').write_text(f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Shah Alam City FC</title>
<meta http-equiv="refresh" content="0; url=our-people.html">
<link rel="canonical" href="{ORIGIN}/{path}our-people.html">
</head><body><a href="our-people.html">{title}</a></body></html>''')

contact=f'''<section class="contact-section section"><div class="container contact-grid"><div><p class="eyebrow">LET’S TALK FOOTBALL</p><h1>YOUR NEXT STEP.<br><em>STARTS HERE.</em></h1><p class="lead">A place in the academy. A conversation about the first team. A partnership with purpose.</p><p>Parents, guardians, adult players and organisations can contact our team below.</p><div class="contact-options"><a href="mailto:admin@shahalamcityfc.com"><small>EMAIL THE CLUB</small><strong>admin@shahalamcityfc.com </strong></a><a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer"><small>MESSAGE OUR TEAM</small><strong>+60 10-386 5366 </strong></a><a href="{CHANNEL}" target="_blank" rel="noopener noreferrer"><small>FOLLOW CLUB ANNOUNCEMENTS</small><strong>WhatsApp Channel </strong></a></div><p class="small-note"><span>Academy</span><br><a href="{escape(ACADEMY_DIRECTIONS)}" target="_blank" rel="noopener noreferrer">{ACADEMY_VENUE}</a><br>Please confirm the group, location and schedule before attending.</p></div>
<form class="enquiry-form" id="enquiry-form"><p class="eyebrow">CONTACT SHAH ALAM CITY FC</p><h2>JOIN THE<br>CONVERSATION.</h2>
<label for="contact-name"><span id="contact-name-label">Parent / guardian / adult contact name</span> <span>*</span></label><input id="contact-name" name="name" type="text" autocomplete="name" placeholder="Your name" minlength="2" maxlength="80" required>
<label for="enquiry-topic">What would you like to discuss? <span>*</span></label><select id="enquiry-topic" name="topic" required><option value="Academy">Academy / trial enquiry</option><option value="First team">First team</option><option value="Sponsorship">Sponsorship / partnerships</option><option value="General">General enquiry</option></select>
<div id="age-field"><label for="age-group">Age group or team <span class="optional">(if applicable)</span></label><select id="age-group" name="category"><option value="">Choose a category</option><option value="U8">U8 Academy</option><option value="U10">U10 Academy</option><option value="U12">U12 Academy</option><option value="U14">U14 Academy</option><option value="U16">U16 Development</option><option value="U18">U18 Youth</option><option value="Help me choose">Help me choose</option></select></div>
<fieldset id="sponsorship-fields" hidden disabled>
  <legend>Partnership details</legend>
  <label for="sponsor-organisation">Organisation <span class="optional">(if applicable)</span></label>
  <input id="sponsor-organisation" name="organisation" type="text" autocomplete="organization" maxlength="120">
  <label for="partnership-type">Type of partnership</label>
  <select id="partnership-type" name="partnership"><option value="">Open to suggestions</option>
    <option value="club-kit">Club &amp; kit</option><option value="academy">Academy, elite squads &amp; community</option><option value="in-kind">Products &amp; services</option><option value="other">Other collaboration</option>
  </select></fieldset>
<label for="enquiry-message">Your message <span class="optional">(optional)</span></label><textarea id="enquiry-message" name="message" rows="4" maxlength="800" placeholder="Tell us a little about your enquiry"></textarea>
<button class="button button-maroon" type="submit">Continue to WhatsApp </button><p class="form-note">This form prepares a WhatsApp message for you to review and send. Your details are not submitted or stored on this website.</p><p id="form-status" role="status" aria-live="polite"></p></form></div></section>'''
shell('contact.html','Contact Us','Contact Shah Alam City FC for academy and trial enquiries, first-team information, sponsorship and partnerships.',contact)
assert_complete()
print('Built SACFC pages in English and Bahasa Malaysia.')
