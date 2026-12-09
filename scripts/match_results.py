"""First-team results and match details for the club's 2026 season."""
from dataclasses import dataclass
from datetime import datetime
from html import escape
import re


@dataclass(frozen=True)
class MatchResult:
    opponent: str
    scored: int
    conceded: int
    kickoff: str
    venue: str
    stage: str = ''
    side: str = ''
    note: str = ''
    crest_slug: str = ''


RESULT_GROUPS = (
    ('preseason-results', 'RTP & Final Preseason', 'Preseason', (
        MatchResult('SS Putra', 1, 4, '2026-02-14T17:30', 'Arena 26 B, Shah Alam'),
        MatchResult('KK City', 3, 3, '2026-09-19T18:00', 'Arena 26 A, Shah Alam'),
        MatchResult('KL Classico FC', 6, 0, '2026-03-04T22:00', 'Arena 26 A, Shah Alam',
                    crest_slug='kl-classico'),
        MatchResult('KB Rimau Muda', 7, 1, '2026-03-11T22:00', 'Arena 26 A, Shah Alam'),
        MatchResult('Vega Star FC', 8, 0, '2026-03-29T16:00', 'Pandamaran Arena, Klang'),
    )),
    ('fas-division-2-results', 'FAS Division 2, Piala FA & Friendlies', 'FAS Division 2', (
        MatchResult('Belia Tamil PJ', 3, 0, '2026-04-05T16:00', 'Pandamaran Arena B',
                    stage='Matchweek 1', side='Home match', note='Walkover', crest_slug='belia-tamil'),
        # KSB Padang Jawa uses the Wira Ampang crest in the club's match artwork.
        MatchResult('KSB Padang Jawa', 4, 1, '2026-04-11T16:00', 'Arena 26 B, Shah Alam',
                    stage='Matchweek 2', side='Home match'),
        MatchResult('My World', 1, 1, '2026-04-15T20:00', 'Padang Sintetik Seksyen 28 B',
                    stage='Piala FA Play-Off', side='Away match', crest_slug='myworld'),
        MatchResult('Tunas Lagenda', 2, 0, '2026-04-18T16:00', 'Pandamaran Arena B',
                    stage='Matchweek 3', side='Away match'),
        MatchResult('Sharpees', 1, 2, '2026-04-25T16:00', 'Padang Sintetik Seksyen 28 B',
                    stage='Piala FA Round of 64', side='Away match'),
        MatchResult('Turi', 1, 1, '2026-05-03T16:00', 'Arena 26 B, Shah Alam',
                    stage='Matchweek 4', side='Away match'),
        MatchResult('SIA', 7, 0, '2026-05-09T17:30', 'Pandamaran Arena B',
                    stage='Matchweek 5', side='Away match'),
        MatchResult('Puchong Rovers', 3, 2, '2026-05-16T16:00', 'Arena 26 B, Shah Alam',
                    stage='Matchweek 6', side='Away match'),
        MatchResult('ISMA Shah Alam', 2, 0, '2026-05-24T17:30', 'Pandamaran Arena B',
                    stage='Matchweek 7', side='Home match', crest_slug='isma'),
        MatchResult('SKFC', 4, 1, '2026-06-05T21:30', 'Radia Arena, Bukit Jelutong',
                    stage='Friendly'),
        MatchResult('Tebuan FC', 3, 2, '2026-06-11T22:00', 'Arena 26 B, Shah Alam',
                    stage='Friendly', crest_slug='tebuan'),
        MatchResult('Port Rangers', 4, 3, '2026-06-20T16:00', 'Radia Arena, Bukit Jelutong',
                    stage='Friendly'),
        MatchResult('Sijangkang FC', 2, 2, '2026-06-28T16:00', 'Padang MBSA Seksyen 28, Shah Alam',
                    stage='FAS Division 2 Quarter-final', note='SACFC won 5–3 on penalties.',
                    crest_slug='sijangkang'),
        MatchResult('ISMA Shah Alam', 2, 3, '2026-07-04T16:00', 'Radia Arena, Bukit Jelutong, Shah Alam',
                    stage='FAS Division 2 Semi-final', crest_slug='isma'),
    )),
    ('piala-cahya-mata-results', 'Piala Cahya Mata', 'Piala Cahya Mata', (
        MatchResult('Perantau Temerloh', 1, 1, '2026-08-08T21:30', 'RRI Football Park A',
                    stage='Round of 32'),
        MatchResult('Ottigo Rangers', 1, 2, '2026-08-15T21:30', 'Padang RRI Football Park B, Sungai Buloh',
                    stage='Round of 16'),
    )),
    ('scl-play-off-results', 'SCL Play-Off 2026', 'SCL Play-Off', (
        MatchResult('SSN-SFC U17', 0, 0, '2026-09-23T22:00', 'Radia Arena, Shah Alam',
                    stage='Matchday 1'),
        MatchResult('MBSJ FC', 0, 1, '2026-09-27T16:30', 'Radia Arena, Shah Alam',
                    stage='Matchday 2', crest_slug='mbsj'),
        MatchResult('Northern Merbau', 2, 1, '2026-09-30T22:00', 'Arena 26, Shah Alam',
                    stage='Matchday 3', side='Away match'),
        MatchResult('PLUS FC', 0, 6, '2026-10-03T16:30', 'RRI Football Park, Sungai Buloh',
                    stage='Matchday 4', crest_slug='plus'),
    )),
)

RESULT_PROPER_NAMES = {
    name
    for _, _, _, matches in RESULT_GROUPS
    for match in matches
    for name in (match.opponent, match.venue)
}


def build_results(root):
    links = []
    sections = []
    for slug, title, label, matches in RESULT_GROUPS:
        links.append(f'<a href="#{slug}">{escape(label)}</a>')
        rows = []
        for match in matches:
            badge_slug = match.crest_slug or re.sub(r'[^a-z0-9]+', '-', match.opponent.lower()).strip('-')
            badge_path = f'assets/opponents/{badge_slug}.webp'
            badge = ''
            if (root / badge_path).is_file():
                badge = f'<img class="opponent-crest" src="{badge_path}" alt="" width="46" height="46" loading="lazy">'
            labels = ' · '.join(f'<span>{escape(label)}</span>' for label in (match.stage, match.side, match.note) if label)
            match_note = f'<span class="result-note">{labels}</span>' if labels else ''
            kickoff = datetime.fromisoformat(f'{match.kickoff}+08:00')
            period = 'am' if kickoff.hour < 12 else 'pm'
            clock = f'{kickoff.hour % 12 or 12}.{kickoff.minute:02d} {period}'
            rows.append(f'''<li class="result-row" id="match-{kickoff:%Y-%m-%d}-{badge_slug}">
    <div class="result-club"><span>SACFC</span><img src="assets/crest.png" alt="" width="40" height="40" loading="lazy"></div>
    <strong class="result-score">{match.scored} <span>–</span> {match.conceded}</strong>
    <div class="result-opponent">{badge}<div><span class="result-name">{escape(match.opponent)}</span>{match_note}</div></div>
    <div class="result-details">
        <time datetime="{kickoff.isoformat(timespec='minutes')}"><span>{kickoff:%A}</span>, {kickoff.day} <span>{kickoff:%B}</span> {kickoff.year} · <span>{clock}</span></time>
        <span class="result-venue">{escape(match.venue)}</span>
    </div>
</li>''')
        sections.append(f'''<section class="result-group" id="{slug}" aria-labelledby="{slug}-title">
    <h3 id="{slug}-title">{escape(title)}</h3>
    <ol class="result-list" role="list">{''.join(rows)}</ol>
</section>''')
    return f'''<div class="season-results">
    <h2>2026 Results</h2>
    <nav class="result-jump" aria-label="Results by competition">{''.join(links)}</nav>
    {''.join(sections)}
</div>'''
