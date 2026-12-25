#!/usr/bin/env python3
"""Parse the CS146S schedule array (a JS object-literal) into Markdown. No eval."""
import sys, re

def tokenize(s):
    """Yield (kind, value, pos) for structural chars and strings."""
    i, n = 0, len(s)
    while i < n:
        c = s[i]
        if c in '"\'`':
            q = c; i += 1; buf = []
            while i < n:
                if s[i] == '\\':
                    buf.append(s[i:i+2]); i += 2; continue
                if s[i] == q:
                    i += 1; break
                buf.append(s[i]); i += 1
            yield ('str', ''.join(buf))
        elif c in '{}[],:':
            yield ('punc', c); i += 1
        elif s.startswith('!0', i):
            yield ('bool', True); i += 2
        elif s.startswith('!1', i):
            yield ('bool', False); i += 2
        else:
            m = re.match(r'[A-Za-z_$][\w$]*', s[i:])
            if m:
                yield ('ident', m.group()); i += len(m.group())
            else:
                i += 1

def unesc(t):
    return (t.replace('\\n', '\n').replace('\\"', '"')
             .replace("\\'", "'").replace('\\\\', '\\'))

def parse(toks, i=0):
    """Recursive-descent over the token list. Returns (value, next_index)."""
    kind, val = toks[i]
    if kind == 'punc' and val == '[':
        arr = []; i += 1
        while not (toks[i] == ('punc', ']')):
            if toks[i] == ('punc', ','):
                i += 1; continue
            v, i = parse(toks, i); arr.append(v)
        return arr, i + 1
    if kind == 'punc' and val == '{':
        obj = {}; i += 1
        while not (toks[i] == ('punc', '}')):
            if toks[i] == ('punc', ','):
                i += 1; continue
            k = toks[i][1]; i += 1
            if toks[i] == ('punc', ':'):
                i += 1
            v, i = parse(toks, i); obj[k] = v
        return obj, i + 1
    if kind == 'str':
        return unesc(val), i + 1
    return val, i + 1

def fmt(items):
    out = []
    for it in items:
        if isinstance(it, dict):
            lab, href = it.get('label', '?'), it.get('href')
            out.append(f'[{lab}]({href})' if href else lab)
        else:
            out.append(str(it))
    return out

src = open(sys.argv[1], encoding='utf-8', errors='replace').read()
title = sys.argv[2]
weeks, _ = parse(list(tokenize(src)))

print(f'# {title}\n')
for w in weeks:
    print(f'## {w.get("title", "?")}\n')
    if w.get('topics'):
        print('**Topics**')
        for t in w['topics']:
            print(f'- {t}')
        print()
    for key, head in (('reading', 'Reading'),
                      ('additionalMaterials', 'Additional Materials'),
                      ('assignment', 'Assignment')):
        if w.get(key):
            print(f'**{head}**')
            for x in fmt(w[key]):
                print(f'- {x}')
            print()
    if w.get('sessions'):
        print('**Sessions**')
        for s in w['sessions']:
            lead = s.get('lead', '')
            if s.get('profile'):
                lead = f'[{lead}]({s["profile"]})'
            line = f'- **{s.get("date","")}** {lead}'
            for l in s.get('links') or []:
                mark = ' 🔒' if l.get('gated') else ''
                href = l.get('href', '')
                if href.startswith('/'):
                    href = 'https://themodernsoftware.dev' + href
                line += f' · [{l.get("label")}]({href}){mark}'
            print(line)
        print()
