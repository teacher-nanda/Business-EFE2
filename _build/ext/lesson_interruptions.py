# -*- coding: utf-8 -*-
"""Business Topics - Interruptions (source: Drive deck B.T.B2.HBR.R; article: HBR, Feb 2022)"""
from ext_lib import *

FOLDER = 'BT01-Interruptions'
NAME = 'Business English · Business Topics · Interruptions'
HBR = 'https://hbr.org/2022/02/how-to-interrupt-someones-workday-without-annoying-them'
S = []
def add(sid, label, html_): S.append((sid, label, html_))

add('s1', 'Cover', cover('Interrupting without annoying', ["Do you have a minute?", "I'll keep this short.", "Is now a good time?", "I can come back later."]))

add('s-lead', 'Warm-Up – Interruptions Snapshot', lead('s-lead', 'Interruptions snapshot',
    'Fill in your interruptions snapshot, then tell me about it in your own words, even if you do not know all the words yet.',
    [('The biggest interruption in my day', 'big'), ('The person who interrupts me most', 'who'), ('What I do when I need to focus', 'focus'), ('How I interrupt other people', 'how')],
    'Interruptions snapshot', [('Biggest interruption', 'big'), ('Interrupts me most', 'who'), ('When I need to focus', 'focus'), ('How I interrupt', 'how')]))

add('s-v1', 'Vocabulary – Interruptions (1)', slide('s-v1', 'vocab', 'Interruptions (1 of 2)', 'Read the phrases and the example sentences.', vcards([
    ('🔔', 'an interruption', 'something that stops you while you are working', 'A phone call in the middle of a report is a big <b>interruption</b>.'),
    ('🧩', 'a distraction', 'something that takes your attention away from your task', 'Constant notifications are a <b>distraction</b>.'),
    ('🎯', 'to stay focused', 'to keep your attention on one task', 'I close my email so that I can <b>stay focused</b>.'),
    ('🚨', 'urgent', 'needing action immediately', 'Only call me if it is <b>urgent</b>.'),
    ('📅', 'a deadline', 'the time by which a task must be finished', 'The <b>deadline</b> is tomorrow at noon.')])))

add('s-cl1', 'Practice – Complete the Sentences (1)', wb_slide('s-cl1', 'vocab', 'Complete the sentences (1 of 2)',
    'Fill in the gaps using the words in the panel.<br>Click a word, then click a gap.',
    [('I turn off my notifications so that I can', 'stay focused', 'for two hours.'), ('Please call me only if it is', 'urgent', '. Otherwise, send an email.'),
     ('The', 'deadline', 'is Friday, so I cannot attend any extra meetings this week.'), ('A call in the middle of a presentation is a serious', 'interruption', '.'),
     ('Social media is my biggest', 'distraction', 'when I work from home.')],
    ['deadline', 'distraction', 'urgent', 'interruption', 'stay focused'], 'cl1'))

add('s-sp1', 'Speaking Game – Roll the Dice', dice_slide('s-sp1', 'Roll the dice', 'Roll the dice.<br>Answer the question you get.', [
    ("What is your biggest distraction when you work? What do you do about it?", "My biggest distraction is my phone, so I leave it in another room."),
    ("Describe a day when you could not stay focused. What happened?", "Last Monday, I could not stay focused because of a noisy meeting next door."),
    ("What was the last urgent request you received at work?", "My manager needed a report within an hour because a client was waiting."),
    ("How do you feel when a deadline is close and people keep interrupting you?", "I feel stressed, so I put a sign on my desk."),
    ("When is an interruption actually a good thing for you?", "It is good when a teammate has information that saves me hours of work."),
    ("Which meetings or messages in your week could be avoided?", "Some weekly meetings could be an email.")]))

add('s-v2', 'Vocabulary – Interruptions (2)', slide('s-v2', 'vocab', 'Interruptions (2 of 2)', 'Read the phrases and the example sentences.', vcards([
    ('📞', 'to be tied up', 'to be busy and unable to talk', 'I am <b>tied up</b> in a meeting until noon.'),
    ('🌊', 'to be swamped', 'to have far too much work to do', 'We are <b>swamped</b> this week because of the product launch.'),
    ('🎧', 'a busyness cue', 'a sign that someone is busy, such as headphones or a closed door', 'Headphones are a clear <b>busyness cue</b>.'),
    ('⏱️', 'to keep it brief', 'to say only what is necessary, quickly', 'I only have two minutes, so please <b>keep it brief</b>.'),
    ('📣', 'a heads-up', 'a warning that something is going to happen', 'I wanted to give you a <b>heads-up</b>: the client may call today.')])))

add('s-cl2', 'Practice – Complete the Sentences (2)', wb_slide('s-cl2', 'vocab', 'Complete the sentences (2 of 2)',
    'Fill in the gaps using the words in the panel.<br>Click a word, then click a gap.',
    [('I cannot talk right now. I am', 'tied up', 'in a meeting.'), ('Closed doors are a clear', 'busyness cue', 'for everybody in the office.'),
     ('We are completely', 'swamped', 'this week because two teammates are on vacation.'), ('Please', 'keep it brief', '. I only have two minutes.'),
     ('I am giving you a', 'heads-up', 'now: the client may call this afternoon.')],
    ['swamped', 'heads-up', 'busyness cue', 'tied up', 'keep it brief'], 'cl2'))

add('s-sp2', 'Speaking – Busy at Work', speak_rows('s-sp2', 'Busy at work', 'Answer the questions.<br>Click for an example sentence.', [
    ("How do you let people know that you are tied up?", "I put on my headphones and set my status to busy."),
    ("What is the clearest busyness cue in your office?", "A closed door is the clearest cue in my office."),
    ("When did you last feel swamped? What helped you?", "Last month I was swamped, so I asked my manager to move one deadline."),
    ("How do you give someone a heads-up about a change?", "I send a short message the day before, so nobody is surprised.")]))

ART = ('<div class="article-box"><span class="kicker">Harvard Business Review</span>'
       '<h3>How to interrupt someone\'s workday without annoying them</h3><p class="deck">Summary of the article by Elana Feldman, February 2022</p>'
       '<p>Interruptions are a normal part of working with other people. They bring information and let teams solve problems together. Tools like chat and video calls make it easier to reach people, so interruptions are becoming more frequent. In one study, about a third of workplace interruptions were experienced as positive.</p>'
       '<p>The article says that we can learn to interrupt better. It describes six strategies.</p>'
       '<p><b>1. Identify the right person to interrupt.</b> Choose the person whose responsibilities best fit the task, and do this work up front.</p>'
       '<p><b>2. Assess how critical the task is.</b> People accept an interruption more easily when the task seems important to them.</p>'
       '<p><b>3. Don\'t pile on.</b> Think about how much work the person already has before you add more.</p>'
       '<p><b>4. Pay attention to busyness cues.</b> A closed door, an "away" status or a blocked calendar tells you how an interruption may be experienced.</p>'
       '<p><b>5. Decrease the time commitment.</b> Do your homework first, so the task is short and easy for the other person.</p>'
       '<p><b>6. Give advance warning.</b> Let people know that you will need them soon, so they can plan their time.</p>'
       '<p>With long-term hybrid work, the author suggests that we think about how we communicate and notice the new rules of being a good interrupter.</p></div>')
SRC = '<p class="src-line">Source: <a href="%s" target="_blank" rel="noopener">Harvard Business Review</a></p>' % HBR

gist_opts = ['People should never interrupt their coworkers.', 'Technology is the only reason for interruptions at work.', 'Interruptions can be useful, and you can learn to make them less annoying.']
gist = ('<div class="ex-row"><span class="circ-num">1</span><b>What is the main message of the article?</b><br/>' +
        ''.join('<button class="circ-opt block" style="display:block;margin:8px 0 0 34px;" data-correct="%s" data-group="gist-1" onclick="circPick(this)">%s</button>' % (esc(gist_opts[2]), o) for o in gist_opts) + '</div>' +
        '<div class="btn-row"><button class="btn-check" onclick="checkCircSlide(\'s-rd1-ex\')">Check Answers</button><button class="btn-reset" onclick="resetCircSlide(\'s-rd1-ex\')">Reset</button></div>')
add('s-rd1', 'Reading – The Article', slide('s-rd1', 'reading', 'How to interrupt without annoying',
    'Read the article.<br>What is the main message?',
    '<div class="split-read"><div class="sr-col">%s%s</div><div class="sr-col" style="max-height:none;overflow:visible;"><div id="s-rd1-ex">%s</div></div></div>' % (ART, SRC, gist)))

TFN = ['True', 'False', 'Not given']
items = [("The article says that some interruptions are experienced as positive.", 'True', TFN),
         ("The author says that tools like video calls have made interruptions less frequent.", 'False', TFN),
         ("The author asked 500 managers about interruptions for this article.", 'Not given', TFN),
         ("You should interrupt whoever is closest to you, whatever the task is.", 'False', TFN),
         ("You should think about how important your request is before you interrupt.", 'True', TFN),
         ("The author thinks advance warning is impossible when people work remotely.", 'Not given', TFN)]
add('s-rd2', 'Reading – True, False or Not Given', tfng_slide('s-rd2', 'What does the article say?', 'Read the article again and answer the questions.', items,
    ("The article is about interrupting people politely.", 'True', TFN), ART, SRC))

strats = [('Identify the right person', 'Choose the person whose responsibilities best fit the task, and do that thinking up front.', 'Who do you go to first at work? Why?'),
          ('Assess how critical it is', 'People accept an interruption more easily when the task seems important to them.', 'Would you do it differently?'),
          ("Don't pile on", 'Think about how much work the person already has before you add more.', 'How many requests is too many for you?'),
          ('Notice busyness cues', 'A closed door, an "away" status or a blocked calendar tell you how busy someone is.', 'Which cues do you notice in your office?'),
          ('Decrease the time commitment', 'Do your homework first, so that the task is short and easy for the other person.', 'What do you prepare before you ask something?'),
          ('Give advance warning', 'Tell people that you will need them soon, so they can plan their time.', 'How could you warn people earlier?')]
sc = ''.join('<div class="strat-card" onclick="this.classList.toggle(\'open\')"><div class="st-top"><span class="st-n">%d</span><span class="st-t">%s</span></div><div class="st-body"><p style="margin:0;">%s</p><p class="st-q">%s</p></div></div>' % (i, t, d, q) for i, (t, d, q) in enumerate(strats, 1))
add('s-rd3', 'Reading – Six Strategies', slide('s-rd3', 'reading', 'Six strategies', 'Share your opinion about each strategy.<br>Would you do it differently?', '<div class="strat-grid">%s</div>' % sc))

P, A_ = 'polite', 'annoying'
add('s-m1', 'Meaning – Polite or Annoying?', classify_slide('s-m1', 'vocab', 'Polite or annoying?', 'Click a sentence, then click the box where it belongs.', [
    ("Hey! Stop what you are doing. I need you now.", A_), ("Do you have two minutes? It is about the client report.", P),
    ("Where is my report? You said you would send it already!", A_), ("I know you are busy, so I will keep this short.", P),
    ("Quick question... and another... and one more...", A_), ("Is now a good time, or should I come back after lunch?", P),
    ("I know you are on a call, but I will just talk anyway.", A_), ("I will send you the details, so you can read them when you have time.", P)],
    [(P, '<b>Polite interruption</b><br>respects the other person\'s time'), (A_, '<b>Annoying interruption</b><br>ignores the other person\'s time')],
    post=ccq(('If someone is wearing headphones, what could it mean?', 'They are busy and probably do not want to be interrupted.'),
             ('Why is it polite to say how long you need?', 'The other person can decide if they have the time.'))))

items_r = ['Phone calls', 'Email notifications', 'Messages', 'Chat apps', 'App notifications', 'Coworkers stopping by', 'Managers asking for something', 'Meetings and virtual meetings', 'Social media', 'Daily news sites']
rk = ''.join('<button class="rank-item" onclick="rankPick(this)"><span class="rk-n"></span><span>%s</span></button>' % x for x in items_r)
add('s-rank', 'What about You – Rank the Interruptions', slide('s-rank', 'speaking', 'Which one is the worst?',
    'Which interruptions cause you the most trouble? Click them in order, starting with the worst.<br>Then tell me why.',
    '<div id="rk1"><div class="rank-list">%s</div><div class="btn-row"><button class="btn-reset" onclick="rankReset(\'rk1\')">Reset</button></div></div>' % rk))

ideas = [('Phone calls', 'I switch my phone to silent and check voicemail twice a day.'), ('Email notifications', 'I turn off the pop-ups and read my email at set times.'),
         ('Messages', 'I mute the chat groups while I do deep work.'), ('Chat apps', 'I set my status to busy and close the app for two hours.'),
         ('App notifications', 'I keep only the essential notifications on.'), ('Coworkers stopping by', 'I use headphones, and I tell people when I am free.'),
         ('Managers asking for something', 'I agree on a daily time to update my manager.'), ('Meetings', 'I ask for an agenda and skip meetings that are not relevant.'),
         ('Social media', 'I use a blocker app during working hours.'), ('Daily news sites', 'I read the news during my lunch break only.')]
add('s-avoid', 'What about You – Avoiding Interruptions', speak_rows('s-avoid', 'How could you avoid them?',
    'What could you do to avoid each of these interruptions?<br>Say your idea, then click for an example.', ideas, grid=True))

add('s-sp3', 'Speaking – Your Turn', speak_rows('s-sp3', 'Your turn to talk', 'Answer the questions.<br>Click for an example sentence.', [
    ("Would you change the way you interrupt other people after today's tips? How?", "Yes. From now on I will ask if it is a good time before I start."),
    ("Can interruptions at work cause bigger problems? Which ones?", "Yes. Many mistakes happen when people are interrupted in the middle of a task."),
    ("How could your company reduce interruptions for everyone?", "We could agree on quiet hours every morning, with no meetings and no chat.")]))

add('s-review', 'Lesson Review', summary('Lesson summary', [
    ('🔔', 'Interruptions', ['<mark>an interruption</mark> = something that stops your work.', '<mark>a distraction</mark> = something that takes your attention.', 'to <mark>stay focused</mark> = to keep your attention on one task.', '<mark>urgent</mark> = needing action immediately.']),
    ('📞', 'Being busy', ['to be <mark>tied up</mark> = busy and unable to talk.', 'to be <mark>swamped</mark> = to have too much work.', '<mark>a busyness cue</mark> = a sign that someone is busy.', 'to <mark>keep it brief</mark> = to be quick and clear.']),
    ('🧭', 'Six strategies', ['Identify the <mark>right person</mark>.', '<mark>Assess</mark> how critical it is.', 'Do not <mark>pile on</mark>.', 'Notice <mark>busyness cues</mark>.', '<mark>Decrease</mark> the time commitment.', 'Give <mark>advance warning</mark>.'])],
    'Tell me which two strategies you will try at work this week, and why.'))

add('hw-cover', 'Homework', hw_cover('Interrupting without annoying'))

add('hw-1', 'HW1 – Definitions', wb_slide('hw-1', 'hw', 'HW1 — Which word?', 'Write the word or phrase from the panel next to its definition.<br>Click a word, then click a gap.', [
    ('A sign that someone is busy:', 'busyness cue', ''), ('Needing action immediately:', 'urgent', ''), ('To have far too much work:', 'swamped', ''),
    ('Something that stops you while you are working:', 'interruption', ''), ('To be quick and clear:', 'keep it brief', ''), ('A warning that something will happen:', 'heads-up', ''),
    ('To be busy and unable to talk:', 'tied up', ''), ('Something that takes your attention away:', 'distraction', '')],
    ['tied up', 'interruption', 'heads-up', 'urgent', 'distraction', 'swamped', 'keep it brief', 'busyness cue'], 'hw1'))

pairs = [("Which message is more polite?", "Is this a good moment? It will only take two minutes.", "I need to talk to you right now."),
         ("Which is the better way to start?", "Hi! Quick heads-up: I will need the figures by Thursday.", "You never send the figures on time!"),
         ("Which is better when someone is wearing headphones?", "I will send you a message and wait for a reply.", "I will tap their shoulder until they answer."),
         ("Which shows that you did your homework?", "I checked the report and have one specific question.", "I have not looked, but can you explain everything?"),
         ("Which is better for a non-urgent request?", "I sent you an email. Reply when you have time.", "I will keep calling until you answer."),
         ("Which respects the other person's time?", "I have three points, and I will be brief.", "This will take a while, but I need all of it.")]
pr = []
for i, ((q, good, bad), gp) in enumerate(zip(pairs, [0, 1, 1, 0, 0, 1]), 1):
    o = [good, bad] if gp == 0 else [bad, good]
    pr.append('<div class="ex-row"><span class="circ-num">%d</span><b>%s</b><br/>%s</div>' % (i, q, ''.join('<button class="circ-opt block" style="display:block;margin:6px 0 0 34px;" data-correct="%s" data-group="hw2-%d" onclick="circPick(this)">%s</button>' % (esc(good), i, x) for x in o)))
ex_pick = '<div class="ex-row ex-given"><span class="example-badge">✓</span><b>Which is more polite?</b><br/><span class="circ-opt block is-example" style="display:block;margin:6px 0 0 34px;">Do you have a minute, please?</span><span class="circ-opt block struck" style="display:block;margin:6px 0 0 34px;">Listen to me.</span></div>'
add('hw-2', 'HW2 – Choose the Better One', slide('hw-2', 'hw', 'HW2 — Which is better?', 'Choose the better way to interrupt.', two_col(pr, ex_pick, 'hw2') +
    '<div class="btn-row"><button class="btn-check" onclick="checkCircSlide(\'hw2\')">Check Answers</button><button class="btn-reset" onclick="resetCircSlide(\'hw2\')">Reset</button></div>'))

add('hw-3', 'HW3 – Write a Message', slide('hw-3', 'hw', 'HW3 — Write a message', 'Think of a busy person at your work.<br>Write a short message to interrupt them politely, using at least two of the six strategies.',
    '<textarea class="write-box" aria-label="Your message"></textarea>' + say('Hi Sam, I know you are swamped this week, so I will keep this short. Is it OK if I send you two questions about the contract by email? A reply by Friday is fine.')))

add('hw-ai', 'Practice with AI', ai_slide('interrupting people politely and protecting your focus at work',
    'distraction, urgent, deadline, tied up, swamped, busyness cue, heads-up, and polite phrases for interrupting',
    'How often are you interrupted during your workday, and what are the main reasons?'))

assemble(FOLDER, 'Business Topics — Interruptions', NAME, S,
    '--ink:#2B1B2E; --ink2:#47294B; --teal:#B8481C; --teal-l:#FBEADF; --brass:#C9962B; --brass-l:#F8EBCB; --plum:#7A2E5C; --olive:#B23A6B; --blue:#7A4A1C; --clay:#B8481C;',
    'rgba(184,72,28,.5)', 'rgba(201,150,43,.3)', '#1E1220 0%, #3B1F33 100%')
