#!/usr/bin/env python3
"""Offline self-check: no model calls, no cost, about a second. Run it after changing the engine:

  python3 tests/check.py

It copies the engine and the demo story into a temporary folder and checks how the endpoint reads each SillyTavern
action (pick, Continue, typed move, note, Private, Redo, Back), that Back restores the story, the counter, the pack
size, a plain model's sections, taste, the card's mark, and that the author's write commands stay inside the story.
tests/room.py runs the whole room against a scripted model.
"""
import base64, contextlib, io, json, os, shutil, sys, tempfile, zlib
from unittest.mock import patch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tmp = tempfile.mkdtemp()
for name in ('engine', 'briefs', 'stories'):
    shutil.copytree(os.path.join(ROOT, name), os.path.join(tmp, name), ignore=shutil.ignore_patterns('__pycache__'))
shutil.copy(os.path.join(ROOT, 'config.example.toml'), os.path.join(tmp, 'config.toml'))
sys.path.insert(0, os.path.join(tmp, 'engine'))
sys.dont_write_bytecode = True
import story, serve, run, tells, author, play
import setup

results = []


def check(name, got, want):
    good = all(got.get(k) == v for k, v in want.items())
    results.append(good)
    print(('PASS  ' if good else 'FAIL  ') + name + ('' if good else f'   got {got}'))


def png_chunk(kind, data):
    return len(data).to_bytes(4, 'big') + kind + data + zlib.crc32(kind + data).to_bytes(4, 'big')


portrait = os.path.join(tmp, 'character.png')
header = b'\x89PNG\r\n\x1a\n'
end = png_chunk(b'IEND', b'')
v2 = png_chunk(b'tEXt', b'chara\0' + base64.b64encode(b'{"name":"old"}'))
v3 = png_chunk(b'tEXt', b'ccv3\0' + base64.b64encode('{"data":{"name":"Inês"}}'.encode()))
for chunks, name in [(v2, 'old'), (v2 + v3, 'Inês'), (v3 + v2, 'Inês')]:
    with open(portrait, 'wb') as f:
        f.write(header + chunks + end)
    data = setup.read_card(portrait)
    check('PNG card reads ' + name, data.get('data', data), {'name': name})
with open(portrait, 'wb') as f:
    f.write(header + end)
try:
    setup.read_card(portrait)
    rejected = False
except ValueError as e:
    rejected = 'no character data' in str(e)
check('a plain portrait is not a character card', {'rejected': rejected}, {'rejected': True})
book = {'entries': {'0': {'content': 'The gate closes at noon.'}}}
with open(tmp + '/book.json', 'w') as f:
    json.dump(book, f)
check('JSON lorebook keeps its entries', setup.read_card(tmp + '/book.json'), book)

user = os.path.join(tmp, 'SillyTavern', 'data', 'default-user')
os.makedirs(os.path.join(user, 'characters'))
check('install, data and user paths find the same SillyTavern account',
      {'found': all(setup.user_dirs(p) == [user] for p in (user, os.path.dirname(user), tmp + '/SillyTavern'))},
      {'found': True})
original = story.read(story.CONFIG)
with patch.object(sys, 'argv', ['setup.py', '--yes', '--sillytavern', user]), \
        patch.object(setup.shutil, 'which', return_value='installed'), \
        patch.object(run.providers, 'call', return_value=('NOT READY', 'codex')), \
        contextlib.redirect_stdout(io.StringIO()):
    try:
        setup.main()
        failed = False
    except SystemExit as exc:
        failed = 'did not answer' in str(exc)
check('a failed provider check preserves the existing config and skips installation',
      {'failed': failed, 'saved': story.read(story.CONFIG) == original, 'installed': os.path.exists(user + '/extensions')},
      {'failed': True, 'saved': True, 'installed': False})

sdir = story.story_dir()
ch1 = story.read(f'{sdir}/chapters/ch01.md')
A = lambda t: {'role': 'assistant', 'text': t}
U = lambda t: {'role': 'user', 'text': t}

check('a pick becomes the option text', serve.classify([A(ch1), U('2')]),
      {'kind': 'move', 'n': 2, 'move': story.options_of(ch1)[1]})
check('an empty send is Continue', serve.classify([A(ch1)]), {'kind': 'continue', 'n': 2})
check('"c" is Continue', serve.classify([A(ch1), U('c')]), {'kind': 'continue'})
check('a typed move with a note', serve.classify([A(ch1), U('I wave at her (note: keep it short)')]),
      {'kind': 'move', 'move': 'I wave at her', 'note': 'keep it short'})
check('a message in parentheses is a note', serve.classify([A(ch1), U('(who is Ava?)')]),
      {'kind': 'note', 'note': 'who is Ava?'})
p = serve.classify([A(ch1), U('I open the gate'), A('She smiles and steps in.'), U('c')])
check('another model\'s scene never goes on as it is', {'kind': p['kind'], 'raw': 'smiles' in str(p['private']), 'n': len(p['private'])},
      {'kind': 'continue', 'raw': False, 'n': 1})
f = serve.classify([A(ch1), A(serve.FACTS + ' They made a deal at the gate.'), U('c')])
check('only the marked facts reach the author', {'private': f['private'][0]['text']}, {'private': 'They made a deal at the gate.'})
check('a chat from another story is refused', {'reply': 'reply' in serve.classify([A('# X\n\nother'), U('hi')])},
      {'reply': True})

with contextlib.redirect_stdout(io.StringIO()):
    ch2 = '# Two\n\n' + 'Evan talked to her. ' * 300 + '\n\n1. Stay\n2. Go\n3. Run'
    story.write(f'{sdir}/chapters/ch02.md', ch2)
    story.write(f'{sdir}/plans/ch02.md', '# Chapter 2\nCAST: Ava Torres\nCROSSROADS: yes\n- beat')
    story.write_json(f'{sdir}/chapters/ch02.json', {'n': 2, 'move': 'I wave at her', 'follows': 1})
    record_before = story.read(f'{sdir}/record.md')
    run.shelve(2)
    run.release(2, quiet=True)
check('regenerate is Redo', serve.classify([A(ch1), U('I wave at her')]), {'kind': 'redo', 'n': 2})
check('edit + regenerate is Redo with a note', serve.classify([A(ch1), U('I wave at her (note: colder)')]),
      {'kind': 'redo', 'note': 'colder'})
check('delete + new move is Back', serve.classify([A(ch1), U('I run inside')]),
      {'kind': 'back', 'back_to': 1, 'n': 2, 'move': 'I run inside'})
check('a pick after chapter 2', serve.classify([A(ch1), U('x'), A(ch2), U('3')]), {'kind': 'move', 'n': 3, 'move': 'Run'})
with contextlib.redirect_stdout(io.StringIO()):
    run.record_add(2, 'Evan waved.\nNOW: at the gate')
    run.back(1)
check('Back restores the record and what the player has',
      {'record': story.read(f'{sdir}/record.md') == record_before,
       'chapters': len([r for r in story.released(sdir) if r.get('nn')])}, {'record': True, 'chapters': 1})
hits = tells.find('# T\n\nIt was not fear. It was hunger.\n\nHe did not move. He did not breathe.')
check('the counter finds its habits', {'kinds': sorted({k for k, q in hits})}, {'kinds': ['DIDNOT', 'TURN']})
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    run.pack('plan')
check('the plan pack fits in one prompt', {'small': len(buf.getvalue()) < 60000}, {'small': True})
parts = author.sections('''Sure, here it is.
```
=== PLAN ===
# Chapter 4: A title
- a beat
**=== NEW PEOPLE ===**
## Mara
=== private facts ===

''')
check('a plain model\'s answer becomes sections',
      {'plan': parts.get('PLAN'), 'people': parts.get('NEW PEOPLE'), 'empty': parts.get('PRIVATE FACTS')},
      {'plan': '# Chapter 4: A title\n- a beat', 'people': '## Mara', 'empty': ''})
check('a plain model gets the world without an agent\'s commands', {'cmd': 'run.py' in author.the_world(),
                                                                     'world': '## The world' in author.the_world()},
      {'cmd': False, 'world': True})
with contextlib.redirect_stdout(io.StringIO()):
    run.taste('shorter chapters\n- more danger\n')
    run.taste('only this one')
mine = story.read(f'{story.ROOT}/player.md')
check('taste asks replace each other, in your own player.md',
      {'path': story.player_path().endswith('/player.md') and 'briefs' not in story.player_path(), 'one': mine.count(run.ASKED),
       'old': 'more danger' in mine, 'new': '- only this one' in mine, 'keeps': 'What they read for' in mine},
      {'path': True, 'one': 1, 'old': False, 'new': True, 'keeps': True})
with contextlib.redirect_stdout(io.StringIO()):
    run.card()
card = story.read_json(f'{sdir}/card.json')
check('the card is marked for the extension', {'mark': 'writers_room' in card['data']['extensions'],
                                               'first': card['data']['first_mes'] == ch1}, {'mark': True, 'first': True})
slow = [sys.executable, '-c', 'import sys, time; time.sleep(2.5); print(sys.stdin.read())']
got = play.run_child(slow, 'hello', stdout=play.subprocess.PIPE)
check('a child slower than the poll still gets its input once', {'got': got}, {'got': (0, 'hello\n')})
try:
    play.run_child([sys.executable, '-c', 'import time; time.sleep(60)'], stop=lambda: True)
    results.append(False)
except play.Interrupted:
    results.append(True)
    print('PASS  a move can stop a running child')
check('the room starts outside a sandbox', {'sandboxed': play.in_sandbox()}, {'sandboxed': False})
check('no room is running in a fresh folder', {'pid': play.running_pid()}, {'pid': None})
try:
    run.append('../../outside', 'no')
    results.append(False)
    print('FAIL  writes stay inside the story')
except SystemExit:
    results.append(True)
    print('PASS  writes stay inside the story')

shutil.rmtree(tmp)
print(f'\n{sum(results)}/{len(results)} passed')
sys.exit(0 if all(results) else 1)
