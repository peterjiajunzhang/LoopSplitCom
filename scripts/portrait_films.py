"""Add optional language-matched mobile cuts alongside their existing full-width films."""
from html import escape
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
LABELS = {
    'zh-hans': '观看竖版', 'zh-hant': '觀看直式影片', 'en': 'Watch the vertical version',
    'en-us': 'Watch the vertical version', 'fr': 'Voir la version verticale',
    'es': 'Ver en vertical', 'it': 'Guarda in verticale', 'ja': '縦型動画を見る',
}
FILM = re.compile(r'<figure class="product-film"><video [^>]*poster="(?P<asset>/assets/video/guides/[a-z-]+/(?P<locale>[a-z-]+))/cover.jpg"[^>]*>.*?</video></figure>',re.S)
BLOCK = re.compile(r'<!-- portrait cut -->.*?<!-- /portrait cut -->', re.S)

def add_portrait_cuts(html, renderer):
    html = BLOCK.sub('', html)
    def add(m):
        player, asset, locale = m[0], m['asset'], m['locale']
        path = ROOT / asset.lstrip('/') / 'portrait'
        if not path.is_dir() or f'{asset}/portrait/film.mp4' in html:
            return player
        for fn in ('film.mp4', 'cover.jpg', 'captions.vtt'):
            if not (path / fn).is_file():
                raise ValueError(str(path / fn))
        def field(name):
            return re.search(r'\b'+name+r'="([^"]+)"', player)[1]
        film = dict(asset=asset, language=field('srclang'),captionLabel=field('label'))
        anchor = field('aria-labelledby')+'-portrait'
        return (player+'<!-- portrait cut --><details class="film-summary">'
                +f'<summary id="{escape(anchor)}" lang="{escape(film["language"])}">{escape(LABELS[locale])}</summary>'
                +renderer(film, anchor, portrait=True)+'</details><!-- /portrait cut -->')
    html = FILM.sub(add, html)
    script = '<script src="/assets/portrait-video.js" defer></script>'
    html = html.replace(script, '')
    if '/portrait/film.mp4' in html:
        html = html.replace('</body>', script+'</body>')
    return html
