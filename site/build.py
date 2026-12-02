"""Build the small static site. Run with Python 3; no dependencies required.

The article renderer supports this project's headings, paragraphs, lists,
tables and inline Markdown links. It deliberately escapes raw HTML.
"""
from pathlib import Path
import html
import re
import shutil

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dist'


def inline(text):
    text = html.escape(text)
    return re.sub(r'\[([^\]]+)\]\((https://[^\s)]+)\)', r'<a href="\2">\1</a>', text)


def article(text):
    blocks = []
    for block in text.strip().split('\n\n'):
        lines = block.splitlines()
        if block.startswith('# '):
            continue
        if block.startswith('## '):
            blocks.append('<h2>' + inline(block[3:]) + '</h2>')
        elif block.startswith('- '):
            blocks.append('<ul>' + ''.join('<li>' + inline(line[2:]) + '</li>' for line in lines) + '</ul>')
        elif block.startswith('|'):
            rows = [[inline(cell.strip()) for cell in line.strip('|').split('|')] for line in lines]
            head = '<thead><tr>' + ''.join('<th scope="col">' + c + '</th>' for c in rows[0]) + '</tr></thead>'
            body = '<tbody>' + ''.join('<tr>' + ''.join('<td>' + c + '</td>' for c in row) + '</tr>' for row in rows[2:]) + '</tbody>'
            blocks.append('<div class="table-wrap"><table>' + head + body + '</table></div>')
        else:
            blocks.append('<p>' + inline(' '.join(lines)) + '</p>')
    return '\n'.join(blocks)


def page(title, description, body, prefix=''):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · The Moss</title><meta name="description" content="{html.escape(description, quote=True)}">
<meta name="robots" content="noindex"><link rel="stylesheet" href="{prefix}style.css">
<meta name="theme-color" content="#334332"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header><a class="wordmark" href="{prefix}index.html">the moss<span class="seed" aria-hidden="true">✳</span></a>
<nav aria-label="Main navigation"><a href="{prefix}index.html#reading">The reading room</a><a href="{prefix}guide.html">The AI guide</a><a href="{prefix}index.html#about">About</a></nav></header>
<main id="main">{body}</main>
<footer><a class="wordmark" href="{prefix}index.html">the moss</a><p>A calm space for mom bosses.</p><span>Made for a little more breathing room.</span></footer>
</body></html>'''


def build():
    OUT.mkdir(exist_ok=True)
    shutil.copyfile(ROOT / 'style.css', OUT / 'style.css')
    posts = [
        ('hiring-household-help', 'Making room', 'How to hire household help when it feels deeply uncomfortable', 'A practical approach to hiring, building trust, and reclaiming quality time with your family.'),
        ('host-a-mom-hackathon', 'Figuring it out together', 'How to host a mom hackathon', 'An afternoon with friends. One household headache. Something useful you made yourselves.'),
    ]
    cards = ''
    for slug, category, title, description in posts:
        source = (ROOT.parent / 'content' / 'posts' / (slug + '.md')).read_text()
        content = f'<div class="article-head"><p class="eyebrow">{category}</p><h1>{title}</h1><p class="dek">{description}</p><p class="byline">By Natalya Bailey</p></div><article class="prose">{article(source)}<aside><h2>A little more breathing room</h2><p>Explore the next practical project in <a href="index.html#reading">the reading room</a>.</p></aside></article>'
        (OUT / (slug + '.html')).write_text(page(title, description, content))
        cards += f'<a class="story" href="{slug}.html"><span class="eyebrow">{category}</span><h3>{title}</h3><p>{description}</p><span class="text-link">Read the story</span></a>'
    home = f'''<section class="hero"><p class="eyebrow">A calm space for mom bosses</p><h1>A little more room<br>for <em>your life.</em></h1><p class="intro">Thoughtful ways to run the busy parts of family life.<br class="desktop"> So you can be there for the good parts.</p><a class="button" href="#reading">Settle into the reading room</a><div class="hero-flower" aria-hidden="true">✳</div></section>
<section id="reading" class="reading"><div class="section-heading"><p class="eyebrow">The reading room</p><h2>Good ideas.<br>Room to try them.</h2><p>A few practical places to begin.</p></div><div class="stories">{cards}</div></section>
<section class="guide-feature"><div><p class="eyebrow">The first Moss guide · In development</p><h2>Make yourself<br>at home with AI.</h2></div><div><p>You already know how to figure things out. This guide will help you get comfortable with the tools—from your first terminal command to an assistant that can help with recurring tasks.</p><p>Written for smart, busy moms. No software background assumed.</p><a class="button light" href="guide.html">Take a look at what's coming</a></div></section>
<section id="about" class="about"><p class="eyebrow">A note from Natalya</p><h2>More time for the life<br>you're building.</h2><div><p>I'm Natalya Bailey, a rocket scientist and entrepreneur. The Moss brings practical thinking about hiring, systems, and technology into the everyday work of family life.</p><p>The idea is simple: a little structure and the right help can make room for more quality time together.</p><a class="text-link" href="https://natalyabailey.substack.com/">Read my writing at Deep Strategy</a></div></section>'''
    (OUT / 'index.html').write_text(page('A calm space for mom bosses', 'Practical ideas for household help, family systems, and getting comfortable with AI.', home))
    guide = '''<div class="article-head"><p class="eyebrow">The first Moss guide · In development</p><h1>Make yourself<br>at home with AI.</h1><p class="dek">A practical starting point for capable moms who are new to the technical stuff.</p></div><article class="prose"><p>You can run a business, manage a family, and still have no idea what someone means by “open your terminal.” This guide will start there.</p><h2>What we're working toward</h2><p>A step-by-step introduction to the command line, Git, and an AI assistant that can run recurring tasks, with a scheduled inbox summary as one possible project. The tools and walkthrough are still being developed.</p><h2>An early-reader offer</h2><p>An initial group of readers will be able to claim the guide free by email before it becomes a paid download. The number of free copies and the later price will be announced when the guide is ready.</p><p>Signups aren't open yet. In the meantime, start with a small project you can do with friends.</p><a class="button" href="host-a-mom-hackathon.html">Plan a mom hackathon</a></article>'''
    (OUT / 'guide.html').write_text(page('The AI guide', 'An approachable AI guide for smart moms without a software background. In development.', guide))
    (OUT / '404.html').write_text(page('Page not found', 'Find your way back to The Moss.', '<section class="hero"><p class="eyebrow">Page not found</p><h1>Let’s find your<br>way back.</h1><a class="button" href="/">Back to The Moss</a></section>'))
    print(f'Built {len(list(OUT.glob("*.html")))} pages in {OUT}')


if __name__ == '__main__':
    build()
