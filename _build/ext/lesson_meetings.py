# -*- coding: utf-8 -*-
"""Meetings - Participating in meetings (source: Drive deck B.M.C1.LH)"""
from ext_lib import *

FOLDER = 'MT01-Participating-in-meetings'
NAME = 'Business English · Meetings · Participating in meetings'
S = []
def add(sid, label, html_): S.append((sid, label, html_))
def cn(t, c=1): return '<span class="cn" data-c="%d" onclick="cnPick(this)">%s</span>' % (c, t)
def box(title, inner): return '<div class="article-box"><span class="kicker">Meeting extract</span><h3>%s</h3>%s</div>' % (title, inner)

SPEECH_PLAIN = ("Regarding our cash flow situation, we are having problems with slow payers. Therefore, I think we need to deal with this situation urgently. First, we should consider imposing penalties for late payments. For example, if a client pays 10 days late, they would have to pay a fixed amount of interest on the overdue payment. What's more, we should call our clients more often to insist on prompt payment. In fact, I think we should hire a credit controller who will be responsible for collecting late payments rather than leaving this task up to the accountant. I realize that our clients may find these measures rather strict, but if we carefully and tactfully explain to them that these steps are very necessary, they should understand. After all, we do have very good relationships with them and we have given most of them generous discounts this year.")
def sentences(t): return ''.join('<p>%s</p>' % s.strip() for s in re.split(r'(?<=[.])\s+', t) if s.strip())
SP_ART = box("A company's financial problems", sentences(SPEECH_PLAIN))

add('s1', 'Cover', cover('Participating in meetings', ["Regarding the budget...", "As far as I'm concerned...", "In fact, I disagree.", "Therefore, we should..."]))

add('s-lead', 'Warm-Up – Meetings Snapshot', lead('s-lead', 'Meetings snapshot',
    'Fill in your meetings snapshot, then tell me about it in your own words.',
    [('The most common topic of my meetings', 'topic'), ('The meeting I enjoy most', 'best'), ('A meeting I would cancel', 'cancel'), ('When I give my opinion', 'opinion')],
    'Meetings snapshot', [('Common topic', 'topic'), ('Favorite meeting', 'best'), ('Would cancel', 'cancel'), ('Opinion', 'opinion')]))

gopt = ['The speaker wants to hire more accountants.', 'The speaker explains a problem with late payments and suggests solutions.', 'The speaker says that clients should receive bigger discounts.']
gist = ('<div class="ex-row"><span class="circ-num">1</span><b>What is the main topic of the discussion?</b><br/>' +
        ''.join('<button class="circ-opt block" style="display:block;margin:8px 0 0 34px;" data-correct="%s" data-group="gist-1" onclick="circPick(this)">%s</button>' % (esc(gopt[1]), o) for o in gopt) + '</div>' +
        '<div class="btn-row"><button class="btn-check" onclick="checkCircSlide(\'s-rd1-ex\')">Check Answers</button><button class="btn-reset" onclick="resetCircSlide(\'s-rd1-ex\')">Reset</button></div>')
def aud(n): return '<div class="audio-box top"><audio controls preload="none" src="audio/meeting-%s.mp3"></audio></div>' % n
LS = ('<div id="s-ls1-ex">' + gist + '</div>')
add('s-ls1', 'Listening – The Main Topic', slide('s-ls1', 'reading', 'Listen to a meeting', 'Listen to an extract of a meeting.<br>What is the main topic of the discussion?', aud('a') + '<div style="margin-top:14px;">%s</div>' % LS.replace("s-rd1-ex", "s-ls1-ex")))

q_opts = [('What is the first measure the speaker suggests?', 'Penalties for late payments', ['Hiring more accountants', 'Penalties for late payments', 'Bigger discounts for clients']),
          ('Who should collect the late payments?', 'A credit controller', ['The accountant', 'The sales team', 'A credit controller']),
          ('How does the speaker think clients will react if the company explains the measures well?', 'They should understand', ['They should understand', 'They will leave', 'They will ask for discounts'])]
qrows = ''.join('<div class="ex-row"><span class="circ-num">%d</span><b>%s</b><br/>%s</div>' % (i, q, ''.join('<button class="circ-opt block" style="display:block;margin:8px 0 0 34px;" data-correct="%s" data-group="rd1-%d" onclick="circPick(this)">%s</button>' % (esc(a_), i, o) for o in opts)) for i, (q, a_, opts) in enumerate(q_opts, 1))
qrows += '<div class="btn-row"><button class="btn-check" onclick="checkCircSlide(\'s-rd1-ex\')">Check Answers</button><button class="btn-reset" onclick="resetCircSlide(\'s-rd1-ex\')">Reset</button></div>'
add('s-rd1', 'Listening – Listen Again and Read', slide('s-rd1', 'reading', 'Listen again and read', 'Listen to the extract one more time while you read.<br>Then answer the questions.',
    aud('a') + '<div class="split-read" style="margin-top:12px;"><div class="sr-col" style="max-height:none;overflow:visible;"><div id="s-rd1-ex">%s</div></div><div class="sr-col">%s</div></div>' % (qrows, SP_ART)))

add('s-v1', 'Vocabulary – Late Payments', slide('s-v1', 'vocab', 'Talking about late payments', 'Read the phrases and the example sentences.', vcards([
    ('🐢', 'a slow payer', 'a client who pays later than the agreed date', 'Two <b>slow payers</b> owe us more than $20,000.'),
    ('⚖️', 'to impose a penalty', 'to make someone pay extra because they broke a rule', 'We should <b>impose a penalty</b> on invoices paid after 30 days.'),
    ('📆', 'overdue', 'not paid by the date it was due', 'The invoice is ten days <b>overdue</b>.'),
    ('⚡', 'prompt', 'quick and on time', 'We expect <b>prompt</b> payment within two weeks.'),
    ('🧮', 'a credit controller', 'a person who makes sure customers pay what they owe', 'A <b>credit controller</b> will call every client with an overdue invoice.'),
    ('📏', 'strict', 'following rules firmly, with no flexibility', 'Our payment rules are <b>strict</b>, but they are fair.')])))

add('s-cl1', 'Practice – Complete the Sentences', wb_slide('s-cl1', 'vocab', 'Complete the sentences',
    'Fill in the gaps using the words in the panel.<br>Click a word, then click a gap.',
    [('We need a', 'credit controller', 'to follow up on unpaid invoices.'), ('The payment is two weeks', 'overdue', 'and the client has not replied.'),
     ('The contract is', 'strict', ': there are no exceptions to the deadline.'), ('If you pay late, we will', 'impose a penalty', 'of 2 percent.'),
     ('Our biggest', 'slow payer', 'always sends the money a month late.')],
    ['strict', 'slow payer', 'credit controller', 'impose a penalty', 'overdue'], 'cl1'))

add('s-sp1', 'Speaking Game – Roll the Dice', dice_slide('s-sp1', 'Roll the dice', 'Roll the dice.<br>Answer the question you get.', [
    ("Which clients or suppliers are late in your business? What happens?", "A supplier is always late, so we plan an extra week."),
    ("Is your company strict about payments? Give an example.", "Yes. We charge interest after 30 days."),
    ("What penalty would be fair for a client who pays late?", "A small fixed fee seems fair to me."),
    ("Would you hire a credit controller in your company? Why or why not?", "Yes, because someone has to follow up every overdue invoice."),
    ("Have you ever paid something late? What happened?", "I paid a bill late once, and I had to pay extra."),
    ("How should a company talk to a slow payer in a polite way?", "I would send a friendly reminder first, then call.")]))

add('s-rd2', 'Reading – True, False or Not Given', tfng_slide('s-rd2', 'What does the speaker say?', 'Read the extract again and answer the questions.', [
    ("The speaker wants to start charging interest on late payments.", 'True', ['True', 'False', 'Not given']),
    ("The speaker thinks the accountant should keep collecting late payments.", 'False', ['True', 'False', 'Not given']),
    ("Two clients have already refused to pay.", 'Not given', ['True', 'False', 'Not given']),
    ("The speaker thinks clients will accept the measures if the company explains them well.", 'True', ['True', 'False', 'Not given']),
    ("The company gave discounts to most clients this year.", 'True', ['True', 'False', 'Not given']),
    ("The speaker wants to increase the prices next year.", 'Not given', ['True', 'False', 'Not given'])],
    ("The speaker says the problem is urgent.", 'True', ['True', 'False', 'Not given']), SP_ART, ''))

# --- connector hunt in the speech
def hunt(sid, kind, h2, title, parts, gid):
    """parts: list of (text, is_connector or None for plain)"""
    html_ = ''
    for t, c in parts:
        html_ += t if c is None else cn(t, c)
    inner = '<div id="%s">%s<div class="btn-row"><button class="btn-check" onclick="cnCheck(\'%s\')">Check Answers</button><button class="btn-reset" onclick="cnReset(\'%s\')">Reset</button></div></div>' % (gid, box(title, '<p style="line-height:2.1;">%s</p>' % html_), gid, gid)
    return inner

P = lambda t: (t, None)
C = lambda t: (t, 1)
D = lambda t: (t, 0)
parts1 = [C('Regarding'), P(' our cash flow situation, we are having problems with slow payers. '), C('Therefore,'), P(' '), D('I think'), P(' we need to deal with this situation urgently. '),
          C('First,'), P(' we should consider imposing penalties for late payments. '), C('For example,'), P(' '), D('if a client pays 10 days late'), P(', they would have to pay a fixed amount of interest on the overdue payment. '),
          C("What's more,"), P(' we should call our clients more often to insist on prompt payment. '), C('In fact,'), P(' I think we should hire a credit controller who will be responsible for collecting late payments '), D('rather than'),
          P(' leaving this task up to the accountant. I realize that our clients may find these measures rather strict, '), C('but'), P(' '), D('if we carefully and tactfully explain'), P(' to them that these steps are very necessary, they should understand. '),
          C('After all,'), P(' we do have very good relationships with them and we have given most of them generous discounts this year.')]
add('s-cn1', 'Connectors – Find Them', slide('s-cn1', 'grammar', 'Find the connectors', 'Click the words and phrases that connect the speaker\'s ideas.<br>Some highlighted parts are not connectors.',
    hunt('s-cn1', 'grammar', '', "A company's financial problems", parts1, 'cn1')))

cards = [('Introducing a new topic', 'Regarding / As far as … is concerned,', 'Regarding the budget, we need a decision today.'),
         ('Adding a new point', 'First, / Firstly, / What\'s more, / Additionally,', 'What\'s more, we should call our clients more often.'),
         ('Describing a general situation', 'Overall, / In general,', 'In general, our clients pay on time.'),
         ('Giving an example', 'For example, / For instance,', 'For example, a client who pays 10 days late pays interest.'),
         ('Introducing a contrasting idea', 'but / despite this,', 'The plan is strict, but our clients should understand.'),
         ('Modifying a previous statement', 'In fact, / Actually,', 'In fact, we should hire a credit controller.'),
         ('Simplifying a previous point', 'In short, / In other words,', 'In short, we need to act now.'),
         ('Supporting a previous point', 'After all,', 'After all, we gave them generous discounts.'),
         ('Introducing the logical result', 'Therefore, / As a result,', 'As a result, the cash flow will improve.')]
cc = ''.join('<div class="strat-card" onclick="this.classList.toggle(\'open\')"><div class="st-top"><span class="st-t">%s</span></div><div class="st-body"><p style="margin:0;"><b>%s</b></p><p class="st-q">%s</p></div></div>' % (t, c, e) for t, c, e in cards)
add('s-map', 'Connectors – The Map', slide('s-map', 'grammar', 'What connectors do', 'Each connector sends a different message.<br>Open a card to see the connectors and an example.', '<div class="strat-grid">%s</div>' % cc))

add('s-cl2', 'Connectors – Sort Them (1)', classify_slide('s-cl2', 'grammar', 'What is the message? (1)', 'Click a connector, then click the box where it belongs.', [
    ('Additionally,', 'add'), ('For instance,', 'ex'), ('As far as … is concerned,', 'topic'), ('As a result,', 'res'),
    ('Regarding', 'topic'), ('Firstly,', 'add'), ('Therefore,', 'res'), ('For example,', 'ex')],
    [('topic', '<b>Introducing a new topic</b>'), ('add', '<b>Adding a new point</b>'), ('ex', '<b>Giving an example</b>'), ('res', '<b>Introducing the result</b>')],
    ncols_bank=4, ncols_cols=4))

add('s-cl3', 'Connectors – Sort Them (2)', classify_slide('s-cl3', 'grammar', 'What is the message? (2)', 'Click a connector, then click the box where it belongs.', [
    ('Overall,', 'gen'), ('Actually,', 'mod'), ('despite this,', 'con'), ('In other words,', 'sim'),
    ('In general,', 'gen'), ('In short,', 'sim'), ('but', 'con'), ('In fact,', 'mod')],
    [('con', '<b>Contrasting idea</b>'), ('mod', '<b>Modifying a statement</b>'), ('sim', '<b>Simplifying a point</b>'), ('gen', '<b>General situation</b>')],
    ncols_bank=4, ncols_cols=4))

add('s-cl4', 'Connectors – Complete the Sentences', wb_slide('s-cl4', 'grammar', 'Choose the connector',
    'Complete the statements from a meeting.<br>Click a word, then click a gap.',
    [('Our sales are growing.', 'However,', 'we still have problems with payments.'), ('The new software is cheaper.', 'In addition,', 'it is much easier to use.'),
     ('We lost two clients this quarter.', 'As a result,', 'we need a new sales plan.'), ('Some departments are over budget.', 'For instance,', 'marketing spent 20 percent more than planned.'),
     ('The project is late, the budget is too high and the team is tired.', 'In short,', 'we need to change the plan.'), ('', 'Regarding', 'the new office, I would like to hear your ideas.')],
    ['In short,', 'For instance,', 'Regarding', 'However,', 'As a result,', 'In addition,'], 'cl4',
    example=None))

add('s-v2', 'Language – Agreeing and Disagreeing', slide('s-v2', 'vocab', 'Agreeing and disagreeing', 'Read the phrases and the example sentences.', vcards([
    ('✅', 'I completely agree.', 'a strong way to agree', 'I <b>completely agree</b>. We should act this week.'),
    ('🤝', 'That is a fair point.', 'a polite way to accept an idea', '<b>That is a fair point</b>, and I had not thought about it.'),
    ('🤔', 'I see your point, but...', 'a polite way to disagree', '<b>I see your point, but</b> the cost worries me.'),
    ('🙅', "I'm afraid I disagree.", 'a formal way to disagree', "<b>I'm afraid I disagree</b>. A penalty is too strict."),
    ('💡', 'As I see it,', 'a way to give your opinion', '<b>As I see it,</b> we have an effective plan.'),
    ('🧭', 'It seems to me that', 'a softer way to give your opinion', '<b>It seems to me that</b> a phone call works better.')])))

add('s-cl5', 'Language – Agree or Disagree?', classify_slide('s-cl5', 'vocab', 'Agree or disagree?', 'Click a sentence, then click the box where it belongs.', [
    ("I'm afraid I can't agree with that.", 'dis'), ("I couldn't agree more.", 'ag'), ('That is exactly my view.', 'ag'), ("I'm not convinced that is a good idea.", 'dis'),
    ('I really do not think that will work.', 'dis'), ('You have a fair point there.', 'ag'), ('I see your point, but I would do it differently.', 'dis'), ("That's what I was thinking, too.", 'ag')],
    [('ag', '<b>Agreeing</b>'), ('dis', '<b>Disagreeing</b>')], ncols_bank=4, ncols_cols=2))

CONN = '<div class="task-card"><h4>Connectors to use</h4><p style="margin:0;">Regarding… · As far as … is concerned, · Firstly, · Additionally, · Overall, · In general, · For example, · but · despite this, · In fact, · In short, · Therefore,</p></div>'
def opinion_slide(sid, h2, instr, art, example):
    left = CONN + '<div class="task-card"><h4>Your opinion</h4><p style="margin:0;">Give your opinion on the topic.<br>Create facts or ideas that support it.</p></div>' + say(example)
    return slide(sid, 'speaking', h2, instr, '<div class="split-read"><div class="sr-col" style="max-height:none;overflow:visible;">%s</div><div class="sr-col">%s</div></div>' % (left, art))

add('s-sp2', 'Speaking – Give Your Opinion (1)', opinion_slide('s-sp2', 'Your opinion in the meeting', 'Imagine that you are in this meeting.<br>How would you answer the speaker?', SP_ART,
    "Regarding the penalties, I partly agree. In fact, a friendly reminder works better first. Therefore, I would charge interest only after two reminders."))

TECH = box('Technology', sentences("The pace of technological improvement is running at an exponentially increasing rate. While this has been true for several decades, the pace today makes capital investment in technology as much an asset as a handicap because a competitor may wait for the next-generation technology, which may only be a year away, and then use it to achieve an advantage. Of course, waiting to be that competitor can be equally risky. What's a CEO to do? Similarly, the ability for even the best of technologists to stay informed about emerging technology is in conflict with the need to master a company's current technology. The problem to be solved is to develop a long-term technology strategy while remaining flexible enough to take advantage of unforeseen technology developments."))
add('s-sp3', 'Speaking – Give Your Opinion (2)', opinion_slide('s-sp3', 'Another problem', 'Your boss asks for your input in a meeting about this problem.<br>How can you give your opinion in a logical way?', TECH,
    "As far as technology is concerned, I would invest in small steps. For example, we could test one new tool each quarter. In short, we stay flexible."))

add('s-sp4', 'Speaking – In Your Meetings', speak_rows('s-sp4', 'In your meetings', 'Answer the questions.<br>Click for an example sentence.', [
    ("How do you usually give your opinion when you disagree with someone in a meeting?", "I see your point, but I would approach it differently."),
    ("Which connectors do you already use at work? Which ones are new for you?", "I often use but and therefore. Now I want to use in fact."),
    ("What makes a contribution in a meeting sound organized and logical?", "A clear order: first the topic, then my points, and finally the result."),
    ("When is it better to stay quiet in a meeting?", "When I do not have the facts yet, I prefer to listen first.")]))

add('s-review', 'Lesson Review', summary('Lesson summary', [
    ('🧭', 'Starting and adding', ['<mark>Regarding / As far as … is concerned,</mark> = a new topic.', '<mark>First, / Additionally, / What\'s more,</mark> = a new point.', '<mark>For example, / For instance,</mark> = an example.']),
    ('🔀', 'Changing the message', ['<mark>but / despite this,</mark> = a contrast.', '<mark>In fact, / Actually,</mark> = a stronger statement.', '<mark>In short, / In other words,</mark> = a simpler version.']),
    ('✅', 'Closing the idea', ['<mark>After all,</mark> = it supports my point.', '<mark>Therefore, / As a result,</mark> = the result.', '<mark>Overall, / In general,</mark> = the general picture.'])],
    'Give me your opinion about a meeting topic, using at least four connectors.'))

add('hw-cover', 'Homework', hw_cover('Participating in meetings'))

PRISON = box('The prison system', sentences("I believe that too many people who break the law are sent to prison these days. For the most part, the system doesn't work. Although studies show that most ex-prisoners continue to commit crimes after they are released, more and more people are also being imprisoned. The system can be improved in many ways. Teenagers, for instance, should be given lighter punishments, at least for less serious offences. In addition, education and training should be improved. In other words, we should prepare prisoners for life after they are released. However, regarding very serious crimes, I think that we have no choice but to keep such criminals in prison for the maximum amount of time."))
parts2 = [P('I believe that too many people who break the law are sent to prison these days. '), C('For the most part,'), P(" the system doesn't work. "), C('Although'),
          P(' studies show that most ex-prisoners continue to commit crimes after they are released, '), D('more and more people'), P(' are also being imprisoned. The system can be improved in many ways. Teenagers, '), C('for instance,'),
          P(' should be given lighter punishments, '), D('at least for less serious offences'), P('. '), C('In addition,'), P(' education and training should be improved. '), C('In other words,'),
          P(' we should prepare prisoners for life after they are released. '), C('However,'), P(' '), C('regarding'), P(' very serious crimes, '), D('I think'), P(' that we have no choice but to keep such criminals in prison for the maximum amount of time.')]
add('hw-1', 'HW1 – Find the Connectors', slide('hw-1', 'hw', 'HW1 — Find the connectors', 'Listen to the extract and read the speech.<br>Click the connectors.<br>Some highlighted parts are not connectors.', aud('b') + hunt('hw-1', 'hw', '', 'The prison system', parts2, 'hw1cn')))

add('hw-2', 'HW2 – What Is the Message?', classify_slide('hw-2', 'hw', 'HW2 — What is the message?', 'Click a connector from the speech, then click the box where it belongs.', [
    ('In addition,', 'add'), ('However,', 'con'), ('For the most part,', 'gen'), ('for instance,', 'ex'), ('In other words,', 'sim'), ('Regarding', 'topic')],
    [('topic', '<b>New topic</b>'), ('add', '<b>New point</b>'), ('gen', '<b>General situation</b>'), ('ex', '<b>Example</b>'), ('con', '<b>Contrast</b>'), ('sim', '<b>Simplifying</b>')],
    ncols_bank=3, ncols_cols=3))

add('hw-3', 'HW3 – Complete the Statements', wb_slide('hw-3', 'hw', 'HW3 — Complete the statements', 'Complete the statements from meetings.<br>Click a word, then click a gap.', [
    ('As I see it, we have an effective plan.', 'Overall,', 'we need to keep working on how we will put it into practice.'),
    ('There are some strategies we can apply here,', 'for example,', 'expanding our influence in the Chinese market.'),
    ('We do have a great business plan.', 'In fact,', 'the CEO sent us an email congratulating us for it.'),
    ('Our customer wants to hear more about our products.', 'Therefore,', 'I believe we should increase advertising investments.'),
    ('Our sales are increasing,', 'but', 'we have some problems with payments.'),
    ('', 'As far as', 'our marketing strategy is concerned, this should be decided by the Strategic Marketing Department.')],
    ['Therefore,', 'but', 'In fact,', 'As far as', 'Overall,', 'for example,', 'After all,'], 'hw3'))

add('hw-4', 'HW4 – Write the Minutes', slide('hw-4', 'hw', 'HW4 — Write the minutes', 'Think of a meeting you attended recently.<br>Write the minutes: what each person said, what was decided, and the next steps with who is responsible.<br>Use at least five connectors.',
    '<textarea class="write-box" style="min-height:220px;" aria-label="Your minutes"></textarea>' + say('Regarding the budget, Maria said that costs are too high. In fact, she wants to cut 10 percent. Therefore, we decided to review all suppliers. Next step: Carlos will send a list by Friday.')))

add('hw-ai', 'Practice with AI', ai_slide('taking part in business meetings and giving opinions in a logical way',
    'connectors (regarding, as far as … is concerned, firstly, additionally, in fact, despite this, in short, therefore, as a result), and phrases for agreeing and disagreeing',
    'In which meetings at your work do you have to give your opinion, and how do you usually do it?'))

assemble(FOLDER, 'Meetings — Participating in meetings', NAME, S,
    '--ink:#161B3A; --ink2:#2A3266; --teal:#3B4A9C; --teal-l:#E8EBF8; --brass:#C9962B; --brass-l:#F8EBCB; --plum:#6B3F8C; --olive:#2E7D8C; --blue:#3B4A9C; --clay:#B8481C;',
    'rgba(59,74,156,.5)', 'rgba(201,150,43,.28)', '#10152E 0%, #232C63 100%')
