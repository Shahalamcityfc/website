"""SACFC editorial homepage: a reversible football-club design concept."""
from html import escape


def build_home(pic, button, sponsor_section, social, channel, founder_portraits, academy_photos, club_news):
    links = dict(social)
    return f'''
<div class="city-quickbar"><div class="container"><p>ONE CITY. <strong>ONE PACK.</strong></p><nav aria-label="Explore SACFC"><a href="first-team.html">First team</a><a href="academy.html">Academy</a><a href="our-people.html">Our people</a></nav></div></div>

<section class="city-front" id="utama"><div class="container">
<div class="city-masthead"><div><p class="eyebrow">THE OFFICIAL WEBSITE</p><h1>SHAH ALAM CITY FC</h1></div>{button('Register for Academy 2027','academy.html#academy-registration','button-maroon')}</div>
<div class="city-news-grid">
<a class="city-feature" href="first-team.html#season">{pic(9,priority=True,alt='Shah Alam City FC in first-team match action')}<div class="city-feature-shade"></div><div class="city-feature-copy"><span class="city-category">FIRST TEAM</span><h2>DIVISION ONE.<br>THE NEXT CHAPTER.</h2><p>Promotion earned. Our journey continues in 2027.</p><span class="city-read-link">Explore the first team </span></div></a>
<div class="city-side-stories">
<a class="city-side-story" href="academy.html"><div class="city-side-image">{academy_photos['U8'].image()}</div><div class="city-side-copy"><p class="city-category-text">THE WOLVES ACADEMY</p><h2>BIG DREAMS BEGIN<br>WITH THE FIRST TOUCH.</h2></div></a>
<a class="city-side-story" href="our-people.html"><div class="city-side-image city-founders">{founder_portraits}</div><div class="city-side-copy"><p class="city-category-text">OUR PEOPLE</p><h2>THE PEOPLE<br>BEHIND THE PACK.</h2></div></a>
</div></div></div></section>

<section class="city-match-section"><div class="container"><div class="city-section-title"><h2>FIXTURES &amp; THE SEASON</h2><a class="text-link" href="match-centre.html">Match centre </a></div>
<div class="city-match-grid"><article class="city-next-match"><div class="city-match-label"><span>NEXT FIXTURE</span><span>FIRST TEAM</span></div><div class="city-match-main"><img src="assets/crest.png" alt="Shah Alam City FC crest" width="76" height="76"><div><h3>THE NEXT CHALLENGE</h3><p class="city-match-tba">To be announced</p><p>Date, opponent and venue will be added once confirmed.</p></div></div><a class="city-match-link" href="{channel}" target="_blank" rel="noopener noreferrer">Get fixture updates </a></article>
<article class="city-season-panel"><div class="city-match-label"><span>OUR NEXT CHAPTER</span><span>2027 SEASON</span></div><div class="city-season-body"><span class="city-season-numeral" aria-hidden="true">01</span><div><p>FAS DIVISION ONE</p><h3>A STEP UP.<br>THE SAME BELIEF.</h3><span>FAS Division 2 semi-finalists in 2026.</span></div></div><a class="city-match-link" href="first-team.html#season">Follow the journey </a></article></div></div></section>

{club_news}

<section class="home-partnerships" aria-labelledby="support-sacfc"><div class="container">
  <div class="home-partnership-copy"><p class="eyebrow light">2027 sponsorship</p><h2 id="support-sacfc">Your brand. Our community.</h2>
    <p>Support our first team in FAS Division 1 or help young players take the field in Shah Alam.</p>
    {button('Explore sponsorship opportunities','partners.html')}</div>
  {pic(11)}
</div></section>

<section class="city-editorial" id="club-stories"><div class="container"><div class="city-section-title"><div><p class="eyebrow">INSIDE THE CLUB</p><h2>STORIES FROM SHAH ALAM</h2></div><a class="text-link" href="club.html">Explore the club </a></div>
<div class="city-story-grid"><a class="city-story" href="club.html#journey"><div class="city-story-image">{pic(13)}</div><p class="city-category-text">OUR STORY</p><h3>From Shah Alam.<br>For Shah Alam.</h3><p>A community club. A shared identity. A journey that began in 2018.</p></a>
<a class="city-story" href="first-team.html"><div class="city-story-image">{pic(18)}</div><p class="city-category-text">FIRST TEAM</p><h3>One badge.<br>Every challenge.</h3><p>Meet the team representing our club and our city.</p></a>
<a class="city-story" href="partners.html#sponsors"><div class="city-story-image">{pic(11)}</div><p class="city-category-text">SPONSORS &amp; PARTNERS</p><h3>A stronger club.<br>Built together.</h3><p>Meet the organisations supporting the Wolves.</p></a></div></div></section>

<section class="city-watch" id="watch"><div class="container"><div class="city-section-title"><div><p class="eyebrow light">VIDEO &amp; SOCIAL</p><h2>MORE FROM THE WOLVES</h2></div><a class="text-link" href="{escape(links['YouTube'])}" target="_blank" rel="noopener noreferrer">Visit our YouTube channel </a></div>
<div class="city-watch-grid"><a class="city-watch-feature" href="{escape(links['YouTube'])}" target="_blank" rel="noopener noreferrer">{pic(8)}<div><span class="city-category">SACFC ON YOUTUBE</span><h3>CLOSER TO<br>OUR FOOTBALL.</h3><span class="city-read-link">Watch on our official channel </span></div></a><div class="city-follow-links"><p class="city-follow-intro">Our football. Our people.<br>Follow the story on our official channels.</p><a href="{escape(links['Instagram'])}" target="_blank" rel="noopener noreferrer"><span><small>INSTAGRAM</small>Matchday &amp; beyond</span></a><a href="{escape(links['TikTok'])}" target="_blank" rel="noopener noreferrer"><span><small>TIKTOK</small>More of the Wolves</span></a><a href="{channel}" target="_blank" rel="noopener noreferrer"><span><small>WHATSAPP CHANNEL</small>Stay with the pack</span></a></div></div></div></section>

<section class="city-academy" id="akademi"><div class="container"><div class="city-section-title"><div><p class="eyebrow">THE WOLVES ACADEMY</p><h2>WHERE THE JOURNEY BEGINS</h2></div><a class="text-link" href="academy.html">Explore the academy </a></div><div class="city-academy-grid"><div class="city-academy-image">{academy_photos['U10'].image()}<span>THE NEXT GENERATION OF WOLVES.</span></div><div class="city-academy-copy"><p class="city-category-text">LEARN. PLAY. BELONG.</p><h3>THE FIRST TOUCH.<br>THEIR NEXT STEP.</h3><p>A place to enjoy football, build confidence and grow with a team. Explore our age groups and speak to us about the right start for your child.</p><ul class="city-age-groups" aria-label="Academy age groups"><li>U8</li><li>U10</li><li>U12</li><li>U14</li><li>U16</li></ul>{button('Enquire about a trial','contact.html?topic=Academy','button-maroon')}<a class="city-academy-coaches" href="our-people.html#football">Meet our coaches </a></div></div></div></section>

<section class="city-photo-section"><div class="container"><div class="city-section-title"><div><p class="eyebrow">THROUGH THE LENS</p><h2>OUR CITY. OUR MOMENTS.</h2></div><a class="text-link" href="first-team.html#matchday-photos">View matchday photos</a></div><div class="city-photo-strip"><a href="first-team.html#matchday-photos" aria-label="Explore first-team match action">{pic(4)}</a><a href="first-team.html#matchday-photos" aria-label="Explore team preparation">{pic(12)}</a><a href="first-team.html#matchday-photos" aria-label="Explore moments behind the scenes">{pic(17)}</a></div></div></section>
{sponsor_section(compact=True)}
'''
