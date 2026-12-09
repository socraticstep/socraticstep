"""Write shorts/index.html from data/shorts.json. usage: python3 build.py
Each entry: n, title, format, topic, hook, lesson, sources[], publish_at (UTC ISO), youtube_id."""
import html, json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent
ET = ZoneInfo('America/New_York')
CLS = {'OUTAGE FILE': 'f-outage', 'BY THE NUMBERS': 'f-numbers', 'INTERVIEW QUESTION': 'f-interview', 'MYTH': 'f-myth',
       'HOW IT WORKS': 'f-how', 'THIS OR THAT': 'vs', 'WHAT HAPPENS WHEN': 'f-trace'}
e = html.escape


def item(s):
    at = datetime.fromisoformat(s['publish_at'].replace('Z', '+00:00'))
    day = at.astimezone(ET).strftime('%a %-d %b %Y')
    srcs = ''.join(f'<a href="{e(u)}">{e(u.split("//")[1].split("/")[0].removeprefix("www."))}</a> ' for u in s['sources'])
    return f'''  <li id="{e(s['id'])}"><span class="n">{s['n']:02d}</span><div>
    <span class="chip {CLS[s['format']]}">{e(s['format'])}</span> <span class="when">{e(s['topic'])}</span>
    <h3>{e(s['title'])}</h3>
    <p class="hook">“{e(s['hook'].strip('“”"'))}”</p>
    <p class="les">{e(s['lesson'])}</p>
    <p class="meta"><a class="watch" href="https://youtube.com/shorts/{e(s['youtube_id'])}" data-at="{e(s['publish_at'])}">Watch the Short</a> <span class="when">{day}</span></p>
    {f'<p class="srcs">Sources: {srcs}</p>' if srcs else ''}
  </div></li>'''


S = json.loads((HERE / 'data/shorts.json').read_text())
page = (HERE / 'shorts/template.html').read_text().replace('<!--LIST-->', '\n'.join(item(s) for s in S)).replace('<!--COUNT-->', str(len(S)))
(HERE / 'shorts/index.html').write_text(page)
print(f'shorts/index.html: {len(S)} shorts')
