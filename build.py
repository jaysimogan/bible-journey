#!/usr/bin/env python3
"""Builds index.html from src/. Run from anywhere: python3 build.py"""
from pathlib import Path
root=Path(__file__).resolve().parent; src=root/'src'
read=lambda f:(src/f).read_text(encoding='utf-8')
css=read('base.css.part')+read('new.css.part')
js='\n'.join(read(f) for f in ['data.js.part','extra.js.part','content2.js.part','family.js.part','lib.js.part','main.js.part'])
html=read('shell.html').replace('/*__CSS__*/',css).replace('/*__JS__*/',js)
(root/'index.html').write_text(html,encoding='utf-8')
print('built',len(html))
