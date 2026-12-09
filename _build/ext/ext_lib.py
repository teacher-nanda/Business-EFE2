# -*- coding: utf-8 -*-
"""Helpers to build the extra EFE2 lessons (Business Topics / Meetings) from the finished U06 page shell."""
import re, json, html as H, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SHELL = open(os.path.join(ROOT, 'U06-Money-and-finance', 'index.html'), encoding='utf-8').read()
A = SHELL.find('<div id="deck">'); B = SHELL.find('</div><!-- END #deck -->')
HEAD, TAIL = SHELL[:A], SHELL[B:]
esc = lambda s: H.escape(s, quote=True)

BANNER = {'leadin': '🎯 Warm-Up', 'vocab': '📚 Vocabulary', 'speaking': '💬 Speaking', 'reading': '📖 Reading',
          'grammar': '📐 Language', 'review': '⭐ Lesson Review', 'hw': '📝 Homework'}

EXTRA_CSS = r'''
  /* ===== extra components for Business Topics / Meetings lessons ===== */
  .split-read { display:grid; grid-template-columns:1fr 1fr; gap:20px; align-items:start; margin-top:6px; }
  .split-read > .sr-col { max-height:calc(100vh - 380px); overflow-y:auto; padding-right:6px; }
  .split-read .article-box { margin-bottom:0; padding:18px 22px; }
  .split-read .article-box p { line-height:1.65; margin-bottom:10px; }
  .split-read .article-box h3 { font-size:1.45rem; }
  .src-line { font-size:1.05rem; color:var(--muted); margin:10px 0 0; line-height:1.65; }
  .src-line a { color:var(--teal); font-weight:700; text-decoration:none; border-bottom:1px solid var(--teal); }

  /* classify column header colors (c-a..c-c come from the shell) */
  .classify-col.c-d{border-color:#2F6F8A !important;background:#EAF3F7 !important;} .classify-col.c-d h4{background:#2F6F8A;}
  .classify-col.c-e{border-color:#8A5A2B !important;background:#F8F0E6 !important;} .classify-col.c-e h4{background:#8A5A2B;}
  .classify-col.c-f{border-color:#B23A6B !important;background:#FBEDF3 !important;} .classify-col.c-f h4{background:#B23A6B;}
  .classify-bank.grid{gap:8px !important;} .classify-bank.grid .classify-chip{padding:8px 14px !important;}
  .classify-col{min-height:84px !important;}
  .split-read{grid-template-columns:1.2fr 1fr !important;}
  .split-read .ex-row{margin-bottom:2px; line-height:1.35;} .split-read .circ-opt{padding-top:1px !important; padding-bottom:1px !important;}
  .ex-solo { max-width:calc(50% - 10px); margin-bottom:14px; }
  .strat-grid { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:16px; margin-top:6px; }
  .strat-card { background:#fff; border:1.5px solid var(--line); border-top:5px solid var(--teal); border-radius:14px; padding:16px 18px; cursor:pointer; line-height:1.65; }
  .strat-card .st-top { display:flex; align-items:center; gap:12px; }
  .strat-card .st-n { font-family:'DM Serif Display',Georgia,serif; font-size:1.9rem; color:var(--teal); line-height:1; }
  .strat-card .st-t { font-weight:700; font-size:1.1rem; color:var(--ink); }
  .strat-card .st-body { display:none; margin-top:10px; font-size:1.05rem; }
  .strat-card.open .st-body { display:block; }
  .strat-card .st-q { font-weight:700; color:var(--ink); margin-top:8px; }
  .strat-card .st-hint { margin-top:6px; font-size:1.05rem; color:var(--muted); }
  .strat-card.open .st-hint { display:none; }
  .rank-list { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:12px 18px; margin-top:6px; }
  .rank-item { display:flex; align-items:center; gap:14px; text-align:left; background:#fff; border:1.5px solid var(--line); border-radius:12px; padding:12px 16px; font-family:inherit; font-size:1.05rem; line-height:1.5; color:var(--text); cursor:pointer; }
  .rank-item .rk-n { flex:0 0 auto; width:34px; height:34px; border-radius:50%; border:2px dashed var(--line); display:inline-flex; align-items:center; justify-content:center; font-weight:800; color:#fff; }
  .rank-item.ranked { border-color:var(--teal); background:var(--teal-l); }
  .rank-item.ranked .rk-n { background:var(--teal); border:2px solid var(--teal); }
  .sp-row { background:#fff; border:1.5px solid var(--line); border-radius:12px; padding:14px 18px; margin-bottom:14px; line-height:1.65; font-size:1.08rem; }
  .sp-row .sp-q { font-weight:700; color:var(--ink); margin-bottom:8px; }
  .idea-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:12px 18px; }
  .idea-grid .sp-row { margin-bottom:0; }
  .cn { cursor:pointer; border-bottom:2px dotted transparent; border-radius:4px; padding:0 2px; }
  .cn:hover { background:var(--brass-l); }
  .cn.picked { background:var(--brass-l); border-bottom:2px solid var(--brass); }
  .cn.correct { background:var(--ok-l); border-bottom:2px solid var(--ok); color:var(--ok); }
  .cn.wrong { background:var(--bad-l); border-bottom:2px solid var(--bad); color:var(--bad); }
  .classify-col .given { display:inline-block; background:#F1EFE9; border:1px dashed var(--line); color:var(--muted); border-radius:14px; padding:3px 10px; margin:3px; font-size:1.05rem; font-weight:600; }
  .opt-hl { font-weight:700; color:var(--ink); }
  .write-box { width:100%; min-height:130px; border:1.5px solid var(--line); border-radius:12px; padding:14px 16px; font-family:inherit; font-size:1.05rem; line-height:1.65; resize:vertical; background:#fff; }
  .task-card { background:#fff; border:1.5px solid var(--line); border-left:6px solid var(--teal); border-radius:12px; padding:16px 20px; margin-bottom:14px; line-height:1.7; font-size:1.05rem; }
  .task-card h4 { margin:0 0 6px; font-family:'DM Serif Display',Georgia,serif; font-weight:400; font-size:1.35rem; color:var(--ink); }
  .task-card ul { margin:6px 0 0 20px; padding:0; }
'''

def theme_css(root_vars, cover_a, cover_b, cover_grad):
    return ('\n  /* ===== lesson theme ===== */\n  :root { %s }\n  #s1, #hw-cover { background:\n      radial-gradient(1200px 600px at 85%% -10%%, %s, transparent 60%%),\n      radial-gradient(900px 500px at -10%% 110%%, %s, transparent 60%%),\n      linear-gradient(160deg,%s); }\n' % (root_vars, cover_a, cover_b, cover_grad)) + EXTRA_CSS

EXTRA_JS = r'''
/* ===================== EXTRA: ranking, connector hunt ===================== */
function rankPick(btn){
  var list = btn.closest('.rank-list');
  if (btn.classList.contains('ranked')) { btn.classList.remove('ranked'); btn.dataset.rank = ''; btn.querySelector('.rk-n').textContent = ''; }
  else { btn.classList.add('ranked'); btn.dataset.rank = 999; }
  var items = [].slice.call(list.querySelectorAll('.rank-item.ranked'));
  if (btn.classList.contains('ranked')) { btn.dataset.rank = items.length; }
  items.sort(function(a,b){ return a.dataset.rank - b.dataset.rank; });
  items.forEach(function(it,i){ it.dataset.rank = i+1; it.querySelector('.rk-n').textContent = i+1; });
}
function rankReset(id){
  document.querySelectorAll('#'+id+' .rank-item').forEach(function(b){ b.classList.remove('ranked'); b.dataset.rank=''; b.querySelector('.rk-n').textContent=''; });
}
function cnPick(el){ el.classList.toggle('picked'); el.classList.remove('correct','wrong'); }
function cnCheck(id){
  document.querySelectorAll('#'+id+' .cn').forEach(function(c){
    c.classList.remove('correct','wrong');
    if (c.classList.contains('picked')) c.classList.add(c.dataset.c === '1' ? 'correct' : 'wrong');
  });
}
function cnReset(id){ document.querySelectorAll('#'+id+' .cn').forEach(function(c){ c.classList.remove('picked','correct','wrong'); }); }
'''

# ---------------------------------------------------------------- slide helpers
def slide(sid, kind, h2, instr, body, instr_style=''):
    ins = '<p class="instruction"%s>%s</p>' % ((' style="%s"' % instr_style) if instr_style else '', instr) if instr else ''
    return '''<div class="slide" id="%s">
  <div class="banner banner-%s">%s</div>
  <div class="slide-main"><div class="content">
    <h2>%s</h2>
    %s
    %s
  </div></div>
</div>''' % (sid, kind, BANNER[kind], h2, ins, body)

def cover(title, cards):
    cs = ''.join('<div class="cv-card %s" aria-hidden="true">%s</div>' % (c, t) for c, t in zip('abcd', cards))
    return '''<div class="slide active" id="s1">
  %s
  <div class="title-inner">
    <div class="title-label">Conversational English</div>
    <div class="title-sub">with teacher Nanda</div>
    <div class="title-main">%s</div>
    <a href="../index.html" title="All units" style="position:absolute;bottom:70px;left:32px;font-size:1.7rem;line-height:1;text-decoration:none;z-index:5;">🏠</a>
    <div style="position:absolute;bottom:70px;right:32px;z-index:5;">
      <button onclick="goToId('hw-cover')" style="cursor:pointer;font-family:inherit;font-size:.95rem;">📝 Homework</button>
    </div>
  </div>
</div>''' % (cs, title)

def hw_cover(title):
    return '''<div class="slide" id="hw-cover">
  <div class="title-inner">
    <div class="hw-badge">📝 Homework</div>
    <div class="title-main" style="margin-top:22px;">%s</div>
  </div>
</div>''' % title

def lead(sid, h2, instr, fields, card_title, rows):
    f = ''.join('<label for="%s-%d">%s</label><input id="%s-%d" data-live="%s" maxlength="44" autocomplete="off">' % (sid, i, lab, sid, i, key) for i, (lab, key) in enumerate(fields, 1))
    r = ''.join('<div class="pc-row"><span class="pc-k">%s</span><span class="pc-v" data-bd="%s">&nbsp;</span></div>' % (k, key) for k, key in rows)
    body = '<div class="lead-grid"><div class="bd-form">%s</div><div class="profile-card"><div class="pc-h">%s</div>%s</div></div>' % (f, card_title, r)
    return slide(sid, 'leadin', h2, instr, body)

def vcards(items):
    out = ''
    for ic, name, d, ex in items:
        out += '<div class="vcard"><div class="vc-top"><span class="vc-ic">%s</span></div><div class="vc-name">%s</div><div class="vc-def">%s</div><div class="vc-ex">%s</div></div>' % (ic, name, d, ex)
    return '<div class="vgrid two tight">%s</div>' % out

def circ_rows(gid, items, example=None):
    """items: (text, answer, options). example: (text, answer, options)"""
    def opts(group, options, ans):
        return ''.join('<button class="circ-opt" data-correct="%s" data-group="%s" onclick="circPick(this)">%s</button>' % (esc(ans), group, o) for o in options)
    rows = []
    for i, (t, a, o) in enumerate(items, 1):
        rows.append('<div class="ex-row"><span class="circ-num">%d</span>%s<br/><span style="margin-left:34px;display:inline-block;">%s</span></div>' % (i, t, opts('%s-%d' % (gid, i), o, a)))
    ex = None
    if example:
        t, a, o = example
        ex = '<div class="ex-row ex-given"><span class="example-badge">✓</span>%s<br/><span style="margin-left:34px;display:inline-block;">%s</span></div>' % (
            t, ''.join('<span class="circ-opt %s">%s</span>' % ('is-example' if x == a else 'struck', x) for x in o))
    return rows, ex

def two_col(rows, ex=None, gid=''):
    n = len(rows)
    if ex is None:
        k = (n + 1) // 2; L, R = rows[:k], rows[k:]; solo = ''
    elif n % 2 == 0:
        k = n // 2; L, R = rows[:k], rows[k:]; solo = '<div class="ex-solo">%s</div>' % ex
    else:
        k = (n + 1) // 2 - 1; L, R = [ex] + rows[:k], rows[k:]; solo = ''
    return '%s<div class="fixed-two-col"%s><div>%s</div><div>%s</div></div>' % (solo, (' id="%s"' % gid) if gid else '', ''.join(L), ''.join(R))

def tfng_slide(sid, h2, instr, items, example, art_html, src_html):
    """split-read: questions left, article right. instruction full width on top"""
    rows, ex = circ_rows(sid, items, example)
    left = ''.join(([ex] if ex else []) + rows)
    body = '''<div class="split-read">
      <div class="sr-col" style="max-height:none;overflow:visible;"><div id="%s-ex">%s</div>
        <div class="btn-row"><button class="btn-check" onclick="checkCircSlide('%s-ex')">Check Answers</button><button class="btn-reset" onclick="resetCircSlide('%s-ex')">Reset</button></div></div>
      <div class="sr-col">%s%s</div></div>''' % (sid, left, sid, sid, art_html, src_html)
    return slide(sid, 'reading', h2, instr, body)

def wb_slide(sid, kind, h2, instr, rows, bank, gid, example=None):
    """rows: list of (pre, answer, post[, hint]); bank: list of tiles in display order"""
    rr = []
    for i, r in enumerate(rows, 1):
        pre, a, post = r[0], r[1], r[2]
        hint = (' <span class="opt-hint" style="display:block;margin-left:34px;color:var(--muted);font-size:1.02rem;">%s</span>' % r[3]) if len(r) > 3 else ''
        rr.append('<div class="ex-row"><span class="circ-num">%d</span>%s <span class="wb-blank" data-ans="%s" onclick="wbPlace(this)">______</span> %s%s</div>' % (i, pre, esc(a), post, hint))
    tiles = ''.join('<button class="wb-tile" data-val="%s" onclick="wbPick(this)">%s</button>' % (esc(t), t) for t in bank)
    body = '<div class="wb-bank book-style">%s</div>%s<div class="btn-row"><button class="btn-check" onclick="checkWbSlide(\'%s\')">Check Answers</button><button class="btn-reset" onclick="resetWbSlide(\'%s\')">Reset</button></div>' % (tiles, two_col(rr, example, gid), gid, gid)
    return slide(sid, kind, h2, instr, body)

def classify_slide(sid, kind, h2, instr, chips, cols, ncols_bank=4, ncols_cols=2, given=None, post=''):
    """chips: [(text, target)]; cols: [(key, label_html)]; given: {key:[texts]} pre-placed non-interactive"""
    given = given or {}
    ch = ''.join('<button class="classify-chip" data-ans="%s" onclick="classifyPick(this)">%s</button>' % (t, x) for x, t in chips)
    co = ''.join('<div class="classify-col c-%s" data-target="%s" onclick="classifyTarget(this)"><h4>%s</h4>%s</div>' % ('abcdef'[i % 6], k, l, ''.join('<span class="given">%s</span>' % g for g in given.get(k, []))) for i, (k, l) in enumerate(cols))
    body = '''<div id="%s-bank" class="classify-bank grid" style="margin-bottom:16px;grid-template-columns:repeat(%d,minmax(0,1fr));">%s</div>
    <div id="%s-cols" style="display:grid;grid-template-columns:repeat(%d,minmax(0,1fr));gap:14px;">%s</div>
    <div class="btn-row"><button class="btn-check" onclick="checkClassifySlide('%s')">Check Answers</button><button class="btn-reset" onclick="resetClassifySlide('%s')">Reset</button></div>%s''' % (sid, ncols_bank, ch, sid, ncols_cols, co, sid, sid, post)
    return slide(sid, kind, h2, instr, body, 'margin-bottom:12px;')

def ccq(*pairs):
    li = ''.join('<li>%s <button class="ccq-reveal-btn" onclick="this.nextElementSibling.classList.toggle(\'show\')">Show answer</button><span class="ccq-answer">%s</span></li>' % p for p in pairs)
    return '<div class="ccq-box"><p class="ccq-label">💭 Check your understanding</p><ul class="ccq-list">%s</ul></div>' % li

def dice_slide(sid, h2, instr, items):
    assert len(items) == 6
    data = esc(json.dumps([{'p': p, 'e': e} for p, e in items], ensure_ascii=False))
    body = '''<div class="dice-game" id="%s-dg" data-items="%s">
  <div class="dice-left"><div class="die" id="%s-die">&#127922;</div>
    <button class="btn-deal" onclick="diceRoll('%s')">Roll the dice</button>
    <div class="dchips">%s</div></div>
  <div class="dice-card" id="%s-card"><div class="wc-idle">Roll the dice to get your question.</div></div>
</div>''' % (sid, data, sid, sid, ''.join('<span class="dchip" data-n="%d">%d</span>' % (i, i) for i in range(1, 7)), sid)
    return slide(sid, 'speaking', h2, instr, body)

def say(e):
    return '<button class="say-btn" onclick="this.nextElementSibling.classList.toggle(\'show\')">💬 Example sentence</button><div class="ccq-answer ex-sent">%s</div>' % e

def speak_rows(sid, h2, instr, items, kind='speaking', grid=False):
    rows = ''.join('<div class="sp-row"><div class="sp-q">%s</div>%s</div>' % (q, say(e)) for q, e in items)
    return slide(sid, kind, h2, instr, '<div class="%s">%s</div>' % ('idea-grid' if grid else '', rows))

def summary(h2, cards, turn):
    cs = ''
    for ic, t, lines in cards:
        cs += '<div class="sum-card"><div class="sum-ic">%s</div><h3>%s</h3>%s</div>' % (ic, t, ''.join('<p class="%s">%s</p>' % ('sum-ex' if l.startswith('~') else 'sum-p', l.lstrip('~')) for l in lines))
    return slide('s-review', 'review', h2, '', '<div class="sum-grid">%s</div><div class="sum-turn"><span class="sum-turn-l">Your turn</span>%s</div>' % (cs, turn))

def ai_slide(topic, target, first):
    p = ("You are my friendly business English tutor. I am an upper-intermediate (B2) learner and I use American English. Challenge me with some B2+ vocabulary and structures.\n"
         "Today we are practicing: %s.\nRules:\n"
         "1. Ask me ONE question at a time about my real work life. Use this language in your questions: %s.\n"
         "2. Wait for my answer. Never answer for me.\n"
         "3. After each answer, show my sentence and a corrected version, explain the mistake in one short sentence, and give me one more natural, more advanced (B2+) way to say it.\n"
         "4. Keep the conversation going with a follow-up question.\n"
         "5. After 6 questions, give me feedback: 3 things I did well, 3 things to improve, and a mini-quiz of 3 sentences to correct.\n"
         "Start now. Your first question: %s") % (topic, target, first)
    steps = [("1", "Open an AI chat", "Use any AI assistant you like, on your phone or computer."), ("2", "Copy the prompt", "Press the button below, paste it into the chat, and send it."),
             ("3", "Answer in English", "Type your answers, or use voice. Write full sentences."), ("4", "Collect your corrections", "Save your best corrected sentences. Bring them to the next class.")]
    st = ''.join('<div class="ai-step"><span class="ai-n">%s</span><b>%s</b><span>%s</span></div>' % s for s in steps)
    return '''<div class="slide" id="hw-ai">
  <div class="banner banner-hw">📝 Homework</div>
  <div class="slide-main"><div class="content">
    <h2>Practice with AI</h2>
    <p class="instruction">Copy the prompt, paste it into an AI chat, and practice.<br>The AI will correct you and give feedback.</p>
    <div class="ai-steps">%s</div>
    <div class="ai-prompt-wrap">
      <div class="ai-prompt-head"><span>Prompt for your AI tutor</span><button class="btn-deal ai-copy" onclick="copyPrompt('hw-ai')">Copy prompt</button></div>
      <pre class="ai-prompt" id="hw-ai-text">%s</pre>
    </div>
  </div></div>
</div>''' % (st, H.escape(p))

def assemble(folder, title, lesson_name, slides, root_vars, cover_a, cover_b, cover_grad):
    """slides: list of (id, label, html)"""
    ids = [s[0] for s in slides]; labels = [s[1] for s in slides]
    head = HEAD.replace('<title>Unit 6 — Money and finance</title>', '<title>%s</title>' % title)
    head = head.replace('</style>', theme_css(root_vars, cover_a, cover_b, cover_grad) + '</style>', 1)
    tail = TAIL
    tail = re.sub(r'var slideIds = \[.*?\];\nvar slideLabels = \[.*?\];', lambda m: 'var slideIds = ' + json.dumps(ids) + ';\nvar slideLabels = ' + json.dumps(labels, ensure_ascii=False) + ';', tail, count=1, flags=re.S)
    tail = tail.replace('U06-Money-and-finance', folder).replace('Business English · Unit 6 · Money and finance', lesson_name)
    tail = re.sub(r"var DEAL_LABEL = .*?\n\];", "var DEAL_LABEL = '';\nvar DEAL = [];", tail, count=1, flags=re.S)
    k = tail.rfind('</script>')
    tail = tail[:k] + EXTRA_JS + tail[k:]
    out = head + '<div id="deck">\n\n' + '\n\n'.join(s[2] for s in slides) + '\n\n' + tail
    d = os.path.join(ROOT, folder); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)
    print(folder, len(slides), 'slides', len(out), 'bytes')
