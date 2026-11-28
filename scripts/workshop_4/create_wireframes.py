"""Render labeled design wireframes, not application screenshots or fake data.

Requires Pillow. Run: python scripts/workshop_4/create_wireframes.py
"""
from pathlib import Path
from textwrap import wrap

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'workshop_4/design'
FONT_DIR = Path('C:/Windows/Fonts')


def font(size, bold=False):
    path = FONT_DIR / ('arialbd.ttf' if bold else 'arial.ttf')
    return ImageFont.truetype(str(path), size) if path.exists() else ImageFont.load_default(size=size)


def panel(draw, box, title, lines, fill='white'):
    draw.rounded_rectangle(box, radius=12, fill=fill, outline='#c9d3de', width=2)
    x, y, right, bottom = box
    draw.text((x + 20, y + 16), title, font=font(23, True), fill='#17324d')
    cursor = y + 45
    width = max(15, (right - x - 40) // 10)
    for line in lines:
        for part in wrap(line, width=width):
            if cursor + 21 > bottom - 10:
                raise ValueError(f'wireframe_text_overflow: {title}')
            draw.text((x + 20, cursor), part, font=font(18), fill='#33465b')
            cursor += 24


def render(kind):
    image = Image.new('RGB', (1920, 1080), '#f3f6fa')
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1920, 94), fill='#17324d')
    title = 'Data governance | technical review' if kind == 'governance' else 'Oklahoma weather | historical context'
    draw.text((30, 16), title, font=font(32, True), fill='white')
    draw.text((30, 59), 'TEAM 9  |  DESIGN WIREFRAME - NOT A RUNNING DASHBOARD OR RUNTIME EVIDENCE',
              font=font(21), fill='#d4e3f1')
    controls = ['Verified batch + generated time | historical coverage | manual Refresh',
                'Source | month range | variable/unit and population (quality controls)']
    if kind == 'storytelling':
        controls[1] = 'Month range | event type | separate NOAA event / station measurement views'
    panel(draw, (28, 112, 1892, 222), 'Context and filters', controls)
    if kind == 'governance':
        cards = [('Unique source records', 'G01 | sum unique_records'),
                 ('Missingness', 'G02 | select field; show n / N'),
                 ('Duplicate keys', 'G03 | weighted fraction'),
                 ('Structural compliance', 'G04 | checked rows only')]
        for i, (title, value) in enumerate(cards):
            panel(draw, (28 + i * 470, 242, 480 + i * 470, 365), title,
                  [value, 'Actual values pending application'])
        panel(draw, (28, 387, 950, 610), 'G05 | Missingness by field and source',
              ['Horizontal bars, descending rate; semantic missingness labeled.',
               'Hover: field, numerator/denominator, method, availability.',
               'No universal all-field null card; no silent percent averaging.'])
        panel(draw, (970, 387, 1892, 610), 'G06 | Historical record volume by month',
              ['Line or bar per source using monthly_records.',
               'Observation/event month, not ingestion frequency.',
               'Chart period controls apply here; global cards stay labeled full-batch.'])
        panel(draw, (28, 632, 950, 823), 'G07 | Numeric review flags',
              ['Select station, variable/unit, population and method.',
               'IQR / Z-score flags are review signals, not invalid records.',
               'Undefined scale displays unavailable, never 0%.'])
        panel(draw, (970, 632, 1892, 823), 'G08 | Replay and coverage context',
              ['Repeated exports versus unique records; distinct from duplicates.',
               'Current NWS freshness is not in this historical Gold.',
               'Run time must not be presented as current weather freshness.'])
        panel(draw, (28, 845, 1892, 1030), 'G09 | Quality ledger and provenance',
              ['Table: source | metric | period/population | value | n / N | method | status | threshold provenance.',
               'Show verified batch, output hashes and links to recorded evidence; thresholds unconfigured unless justified.',
               'Technical filters affect applicable panels only. Empty/error/stale states have explicit explanations.'])
    else:
        cards = [('NOAA reported records', 'S01 | historical event records'),
                 ('Station coverage', 'S02 | station-only measurements'),
                 ('Narratives available', 'S03 | text_record_count > 0'),
                 ('Monitoring readiness', 'S04 | CHI/current map pending')]
        for i, (title, value) in enumerate(cards):
            panel(draw, (28 + i * 470, 242, 480 + i * 470, 365), title,
                  [value, 'Scope and date context always visible'])
        panel(draw, (28, 387, 950, 588), 'S05 / S06 | Historical events and station context',
              ['Event counts by month/type; NOAA reported records, not unique storms.',
               'Separate station chart: temperature means or precipitation totals.',
               'Compatible units and source scopes; no dual-axis severity mixture.'])
        panel(draw, (970, 387, 1892, 588), 'S07 | Source comparison',
              ['Side-by-side record-volume small multiples, clearly different populations.',
               'No API-versus-scraper sentiment comparison is supported.',
               'County map and current/history anomalies await validated new Gold.'])
        panel(draw, (28, 610, 638, 832), 'S08 / S09 | NOAA narrative tone',
              ['Three-category donut + weighted monthly score.',
               'Only 2021 registered NOAA narratives.',
               'Green / gray / red with labels; lexical tone is not hazard severity.'])
        panel(draw, (658, 610, 1268, 832), 'S10 | Keywords in selected group',
              ['Choose one month + event type + unit group.',
               'Top-five frequencies and associated lexical score.',
               'No exact global ranking from truncated group lists.'])
        panel(draw, (1288, 610, 1892, 832), 'S11 | Evidence-based summary',
              ['Short statement from visible counts and scope.',
               'State missing coverage and unavailable comparisons.',
               'Never convert absence of data into absence of hazard.'])
        panel(draw, (28, 854, 1892, 1030), 'S12 | Predictive perspective and limitations',
              ['Historical seasonal patterns provide context for interpreting observations; they are not predictions.',
               'This system does not forecast weather hazards. Predictive modeling is future work requiring a target, suitable data and temporal validation.',
               'CHI explains monitored components and review priorities; it is not a forecast or emergency recommendation.'])
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f'{kind}_wireframe.png'
    image.save(path)
    print(path.relative_to(ROOT))


if __name__ == '__main__':
    for name in ('governance', 'storytelling'):
        render(name)
