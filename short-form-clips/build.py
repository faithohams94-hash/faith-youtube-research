#!/usr/bin/env python3
"""Builds index.html for the short-form clip plans PDF."""
from html import escape as e
from pathlib import Path

HERE = Path(__file__).resolve().parent
out = []
w = out.append


def box(label, text, cls=""):
    w(f'<div class="box {cls}"><b class="l">{e(label)}</b>{text}</div>')


def table(rows, total):
    w("<table><tr><th>#</th><th>Source</th><th>Cut from / to</th><th>What the viewer sees</th><th>Len</th></tr>")
    for i, (src, cut, what, ln) in enumerate(rows, 1):
        w(f'<tr><td class="n">{i}</td><td>{src}</td><td>{cut}</td><td>{what}</td><td class="len">{ln}</td></tr>')
    w(f'<tr class="total"><td></td><td colspan="3">Total running time</td><td class="len">{total}</td></tr></table>')


def ul(items, cls=""):
    w(f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>")


def cards(items):
    for c in items:
        w(f'<div class="card">{c}</div>')


def clip(code, name, source, runtime, promise, why, rows, total, hook, joins, text_cards, cap, end, post):
    w(f'<h2 class="pb">{code} &nbsp;{name}</h2>')
    w(f'<p><span class="tag">SOURCE</span>{source} &nbsp; <span class="tag">TARGET</span>{runtime}</p>')
    box("The promise to the viewer", promise)
    box("Why these scenes, and why they connect", why)
    w("<h3>Cut sheet (cut in this order)</h3>")
    table(rows, total)
    w("<h3>The first 3 seconds</h3>")
    box("Hook", hook, "hook")
    w("<h3>How the pieces are joined</h3>")
    ul(joins)
    w("<h3>On-screen text cards</h3>")
    cards(text_cards)
    w("<h3>CapCut steps for this clip</h3>")
    ul(cap, "cc")
    w("<h3>The ending</h3>")
    box("Last 10 seconds", end)
    w("<h3>Post copy</h3>")
    for lab, txt in post:
        box(lab, txt)


# ------------------------------------------------------------------ COVER
w('<div class="cover"><div class="k">Short-form clip plans</div>'
  '<div class="t">Three Scripts.<br>Six Clips.<br>One Goal.</div>'
  '<div class="s">Connected 4 to 5 minute story clips for TikTok and Facebook, cut from your own videos in CapCut, '
  'each one built to send viewers to the full film on YouTube.</div>'
  '<div class="m">VIDEO ONE: The Secret of Durose (Sworn Bachelors Part Three)<br>'
  'VIDEO TWO: The Wrong Number<br>VIDEO THREE: Sworn Bachelors</div></div>')

# ------------------------------------------------------------------ RULES
w("<h1>Read this first</h1>")
w("<p>Each of your three videos gets a <b>main clip</b> (the one to post first) and a <b>bonus clip</b> (post it a day or two later as Part 2, "
  "or on its own). Every clip runs between about 4:00 and 4:50. Every clip is built from scenes that sit right next to each other in the story, "
  "or that link directly through a line of dialogue, so it plays like a short film, not a recap. There is no narrator and no &ldquo;previously on&rdquo;. "
  "Only your own scenes, with a few short text cards where a jump needs a one-line bridge.</p>")
w("<h3>How I picked the scenes</h3>")
ul([
    "<b>Open on the shock, not the setup.</b> Each clip starts on a scene where something is already wrong: an accusation, a gun, a lie, a vow broken.",
    "<b>One unbroken chain.</b> Where the best moments were far apart in the script, I either found the stretch where they already run into each other, "
    "or I opened on a single shocking moment and let it run on. I never stitch a jump you would notice.",
    "<b>A question open at every cut.</b> The viewer should always be waiting for the answer to something. The clip ends with the question still open and your YouTube video holding the answer.",
    "<b>Fits the clock.</b> Scene start and end times come straight from the timecodes printed in your three PDFs, so you can scrub straight to them in the finished YouTube videos. Trims inside a scene are cued by the line of dialogue to cut on, with an approximate time. Treat in-scene times as +/- 3 seconds and cut on the line.",
])
w("<h3>Set-up for every clip (CapCut)</h3>")
ul([
    "<b>Canvas 9:16.</b> Put the 16:9 video in the middle, scaled to fill the width, over a blurred copy of itself stretched to fill the frame (Canvas, Background, Blur). Leave the lower 18% clear for captions.",
    "<b>Burn in captions</b> (Captions, Auto captions, then style: bold white, black outline, 2 lines max, highlighted current word). Most people watch muted. Fix names: Olivia, Geoffrey, Durose, Chloe, Emma, Kunle, Tunde, Marcus, Ross.",
    "<b>Hard cuts only.</b> No fancy transitions between scenes. Use a 2-frame dip to black only where a text card marks a time jump.",
    "<b>J-cuts.</b> Let the next scene's audio start 0.3 seconds before its picture. It hides the join better than anything.",
    "<b>Cut dead air.</b> Shave every pause longer than half a second unless the pause is the point (the silence after a reveal).",
    "<b>Music.</b> Keep your original score. If a join feels abrupt, lay one low drone under the whole clip at about 15% volume so the cuts sound continuous.",
    "<b>Export</b> 1080x1920, 30 fps, high quality. Keep the file under the platform size limits.",
    "<b>Platform length.</b> TikTok takes these runtimes. Facebook Reels has had a lower length cap than TikTok; check the current limit when you upload. If a clip is over it, post it as a normal Facebook video in 9:16 or 4:5.",
])
w("<h3>An honest note on the million views</h3>")
w("<p>Nobody can promise a view count. What this plan does is stack the things that move it: a hook in the first 3 seconds, an unbroken story, "
  "emotion that people share, a cliffhanger, a reason to comment, and a single clear next step to YouTube. "
  "Post one clip, read the retention graph, and use what you learn on the next one. If viewers drop in the first 5 seconds, change the hook line. "
  "If they drop in the middle, trim harder.</p>")

# ================================================================== VIDEO ONE
w('<div class="divider pb"><div class="n">Video one</div><div class="tt">The Secret<br>of Durose</div>'
  '<div class="ss">Geoffrey and Olivia. Enemies, then truth, then love. Two clips: the forged certificate that breaks a man, '
  'and the night in the forest that turns it into love.</div></div>')

clip(
    "CLIP 1A", "&ldquo;Your Father Is a Thief&rdquo;", "The Secret of Durose, Scenes 4, 5, 6, 7, 10, 11",
    "about 4:40 (post first)",
    "A man who believes his dead father built an empire is told, to his face, that it was stolen. He tries to prove her wrong. A purple lamp proves her right. "
    "Then the woman who won turns up at his door, and tells him why she hates his father.",
    "This is one story from start to finish. Scenes 4 to 7 are unbroken in your script (1:19 to 3:57): the accusation, the question to his mother, the certificate, the UV lamp. "
    "Scene 7 ends with Olivia watching Geoffrey leave, <i>not looking like she's won anything</i>. Scene 10 opens with Mama Grace saying, "
    "&ldquo;You won today. Why do you look like you lost?&rdquo; That line joins them with no help from a text card. "
    "Scene 10 ends with Olivia saying she is going to see him tomorrow, and Scene 11 is that visit. The payoff to the slap line from the hook comes at the end, in her own words.",
    [
        ("Scene 4 (teaser)", "about 2:17 to 2:23<br><i>In:</i> &ldquo;What will you do? Slap me?&rdquo; <i>Out:</i> Geoffrey&rsquo;s &ldquo;What?&rdquo;",
         "Olivia: &ldquo;Like your father slapped me when I was nine years old?&rdquo; Geoffrey&rsquo;s face goes blank.", "0:06"),
        ("Scene 4", "1:19 to 2:29<br>cut dead air; trim the opening seat-taking by about 4s",
         "Barrister Okonkwo: Durose Holdings belonged to Elias Hart. Olivia: &ldquo;Your father is a thief.&rdquo; He walks out.", "1:06"),
        ("Scene 5", "2:29 to 3:19<br><i>In:</i> &ldquo;Mama. A woman came to a lawyer&rsquo;s office&hellip;&rdquo; <i>Out:</i> mother stares at portrait, afraid",
         "Geoffrey asks his mother if she is hiding anything. She says &ldquo;he was not a thief,&rdquo; and looks afraid.", "0:40"),
        ("Scene 6", "3:19 to 3:30 (whole scene)", "Geoffrey finds the certificate: &ldquo;Founder: Jacob Durose.&rdquo; He does not see the smudge.", "0:11"),
        ("Scene 7", "3:30 to 3:57 (whole scene)", "The UV lamp. &ldquo;ELIAS HART&rdquo; glows under his father&rsquo;s name. &ldquo;This document is forged.&rdquo;", "0:27"),
        ("Scene 10", "5:18 to 5:58<br><i>In:</i> &ldquo;You won today. Why do you look like you lost?&rdquo; <i>Out:</i> &ldquo;Before I lose my courage.&rdquo;",
         "Olivia on the balcony: &ldquo;I watched something die in his eyes.&rdquo; She decides to go to him.", "0:36"),
        ("Scene 11", "5:58 to 7:45<br>cut Geoffrey&rsquo;s &ldquo;How do you know where I live&rdquo; exchange; <i>Out:</i> &ldquo;Then we&rsquo;ll go and see Baba Sule.&rdquo;",
         "She apologises for &ldquo;thief,&rdquo; and tells the whole slap story. Two children of liars on one sofa. They decide to find the truth together.", "1:32"),
    ],
    "about 4:38",
    "<b>Open on the teaser</b> (row 1): Olivia says the slap line, Geoffrey goes blank, hard cut to black for 2 frames, then the clip starts properly at the barrister&rsquo;s office. "
    "<b>On-screen text over the teaser:</b> &ldquo;She says his father slapped her when she was 9.&rdquo; "
    "Viewers who stay get the full line again 60 seconds later, and they love that, because now they know why it hits.",
    [
        "<b>Scene 5 to 6:</b> straight cut. Geoffrey leaves his mother angry, and Scene 6 shows him hunting for proof. The cause and effect carries it.",
        "<b>Scene 7 to 10:</b> straight cut with a J-cut. Let Mama Grace&rsquo;s line start under the last shot of Olivia watching him go.",
        "<b>Scene 10 to 11:</b> Olivia says &ldquo;Tomorrow. Before I lose my courage.&rdquo; Cut straight to the knock on Geoffrey&rsquo;s door. No card needed.",
        "<b>Skipped:</b> Scene 8 (accounts frozen) and Scene 9 (the vow toast). You do not need them to follow the story, and Scene 9 is a different mood. Do not add them back, they will slow it down.",
        "<b>Do not</b> add a narrator or a recap. The Barrister explains the stolen company in her first two lines. That is all the setup this clip needs.",
    ],
    [
        "Over teaser: <b>SHE SAYS HIS FATHER SLAPPED HER WHEN SHE WAS 9</b>",
        "Start of Scene 4: <b>HE JUST FOUND OUT HIS FATHER&rsquo;S COMPANY ISN&rsquo;T HIS</b>",
        "Start of Scene 6: <b>HE GOES LOOKING FOR PROOF</b>",
        "Just as the lamp comes on in Scene 7: <b>WATCH THE NAME UNDER HIS FATHER&rsquo;S</b>",
        "Start of Scene 10: <b>THAT NIGHT. SHE WON. WHY DOES SHE LOOK LIKE SHE LOST?</b> (you can skip this one; the line itself says it)",
        "Last shot: <b>BABA SULE SAW EVERYTHING &rarr; FULL FILM ON YOUTUBE</b>",
    ],
    [
        "New 9:16 project. Drop in the finished YouTube video. Split at each scene start and end in the table. Delete everything else.",
        "Build the teaser first and put it at the very start. Add a 2-frame dip to black after it.",
        "Trim Scene 4 so the first spoken word lands within 1.5 seconds of the clip starting.",
        "Cut dead air in Scene 5 (Geoffrey&rsquo;s walk-in) and in Scene 11 (the long silences after the sofa line: keep one, cut the rest).",
        "Auto-captions on. Style: yellow on the last word of each sentence in the slap and UV lamp moments, white everywhere else.",
        "Add a small <b>zoom-in keyframe</b> (100% to 108% over 2s) on Geoffrey&rsquo;s face when the lamp reveals ELIAS HART.",
        "Add a single low <b>boom hit</b> sound effect on the first frame the name glows. Nothing else gets a sound effect.",
        "Add the end card (see below), export 1080x1920.",
    ],
    "Cut on Geoffrey: &ldquo;Then we&rsquo;ll go and see Baba Sule.&rdquo; Hold on his face for 1 second. "
    "Then a plain black card: <b>BABA SULE CLEANED HER FATHER&rsquo;S OFFICE. HE SAW EVERYTHING.</b> Under it, smaller: <b>Full story on my YouTube: link in the comments.</b>",
    [
        ("Title (TikTok) / first line (Facebook)", "She told him his dead father was a thief. Then a purple lamp proved her right."),
        ("Caption", "He spent 22 years believing his father built it. One piece of paper under a UV lamp ended that. "
                    "But why did she say his father slapped her when she was nine? Watch to the end. Full movie on YouTube, link in comments. "
                    "Would you have walked out too? &#128071;"),
        ("Hashtags", "#nollywood #nigerianmovies #africanmovies #nollywoodmovies #lagos #lovestory #drama #movieclips #fyp"),
        ("Pinned comment", "Part 2: the night in the forest that changes everything. Full film (The Secret of Durose) here: [your YouTube link]"),
    ],
)

clip(
    "CLIP 1B", "The Lodge: the dog, the tape, the deal", "The Secret of Durose, Scenes 30, 31, 32, 33",
    "about 4:25 (post as Part 2)",
    "Olivia goes alone into an abandoned forest lodge to find the one paper that can settle everything. A starving dog is waiting. "
    "Then a dead man&rsquo;s tape tells the truth neither family wanted. Then two people who started as enemies settle a company and fall in love at dawn.",
    "Scenes 30 to 33 run back to back in your script (24:49 to 29:43), so there is nothing to join. It is four scenes of rising action: danger, rescue, confession, love. "
    "It works with no context because the first scene explains itself in three lines: she opens a cabinet and something growls.",
    [
        ("Scene 30", "24:49 to 25:01 (whole scene)",
         "Olivia opens the cabinet. A huge, starving dog rises. She runs. Geoffrey arrives, grabs his father&rsquo;s walking stick and stands over her.", "0:12"),
        ("Scene 31", "25:01 to 25:49 (whole scene)",
         "&ldquo;And since when are you a lion?&rdquo; His father&rsquo;s stick. &ldquo;A Durose must protect what is his.&rdquo; The silent hug. &ldquo;The cabinet.&rdquo;", "0:48"),
        ("Scene 32", "25:49 to 27:42<br>cut Jacob&rsquo;s first half-sentence of setup; <i>In:</i> &ldquo;Elias Hart owned this company.&rdquo; <i>Out:</i> &ldquo;Our fathers lied to us from both sides.&rdquo;",
         "The loose panel. The VHS tape: &ldquo;FOR GEOFFREY. WHEN I&rsquo;M GONE.&rdquo; Jacob confesses: the forgery, the innocent man jailed, the little girl he slapped. 60% Hart, 40% Durose.", "1:40"),
        ("Scene 33", "27:42 to 29:43<br>trim Geoffrey&rsquo;s long &ldquo;two offices and four trucks&rdquo; speech by about 15s; <i>Out:</i> they hug as the sun comes up",
         "Fifty-fifty, eighty-twenty, seventy-thirty. &ldquo;Hart goes first on the gate.&rdquo; She gives her 30% away. &ldquo;I&rsquo;d walk barefoot from here to Lagos.&rdquo;", "1:45"),
    ],
    "about 4:25",
    "Open on Scene 30 exactly as it is. The first line of the clip is Olivia whispering &ldquo;No. No, no, no&hellip;&rdquo; with the growl under it. "
    "<b>On-screen text from frame one:</b> &ldquo;She went alone. The lodge has been empty for years.&rdquo; Cut straight into the cabinet doors opening.",
    [
        "Add a <b>2-second text card before Scene 30</b> only if you want one: &ldquo;She went to find the missing paper. Alone.&rdquo; Without it the clip still works.",
        "<b>Scene 31 to 32:</b> straight cut. Her last line (&ldquo;Whatever your father hid, it&rsquo;s in that cabinet&rdquo;) is the cue for the panel.",
        "<b>Scene 32 to 33:</b> a straight cut on the tape going to static. Let the static carry 1 second over the start of Scene 33&rsquo;s dawn light.",
        "<b>Do not</b> explain who Jacob or Elias are. Jacob does it himself on the tape.",
        "If you need to lose 15 more seconds, cut the middle of the percentage haggling. Keep &ldquo;Seventy-thirty&rdquo; and &ldquo;Hart and Durose.&rdquo;",
    ],
    [
        "Frame one: <b>SHE WENT ALONE. THE LODGE WAS EMPTY. OR SO SHE THOUGHT.</b>",
        "On the VHS label: <b>&ldquo;FOR GEOFFREY. WHEN I&rsquo;M GONE.&rdquo;</b> (zoom in, hold 2 seconds)",
        "Right after Jacob says &ldquo;I slapped a little girl who saw me&rdquo;: <b>THAT LITTLE GIRL WAS HER</b>",
        "When the real certificate is lifted out: <b>60% HART &middot; 40% DUROSE</b>",
        "Last frame: <b>HE ONCE WALKED BAREFOOT FOR HER. WATCH WHY &rarr; FULL FILM ON YOUTUBE</b>",
    ],
    [
        "Build the 12-second Scene 30 first and make it perfect: this is your hook. Watch that the growl lands in the first 2 seconds.",
        "Add a small camera shake (CapCut: Effects, Shake) on the dog lunge only.",
        "Speed up nothing. The pacing is already tight.",
        "In Scene 32, add a slow zoom in on Jacob&rsquo;s face (100% to 112% over the whole tape).",
        "Cut a 0.3 second black gap between the tape ending and the two papers coming out of the box.",
        "In Scene 33, add a faint warm colour grade after &ldquo;dawn light creeps&rdquo; so the end feels like a sunrise.",
        "Auto-captions, then add the end card. Export.",
    ],
    "Hold on the hug as the sun comes up. Then black. Text, one line at a time: <b>He gave her his shoes once and walked barefoot.</b> "
    "<b>Watch what that did to her.</b> Then: <b>Full film on YouTube: link in comments.</b> "
    "(The shoes are Scene 15 at 11:31 in your video.)",
    [
        ("Title (TikTok) / first line (Facebook)", "She opened the cabinet. Something growled. What was inside was worse."),
        ("Caption", "A starving dog. A dead man&rsquo;s tape. A secret that rewrote two families. "
                    "And then they had to decide what it was all worth. Full movie on YouTube, link in comments. "
                    "Which hit harder: the tape, or the last line? &#128071;"),
        ("Hashtags", "#nollywood #nigerianmovies #africanmovies #lovestory #plottwist #movieclips #lagos #drama #fyp"),
        ("Pinned comment", "He walked barefoot for her once before. Here is when: [your YouTube link]"),
    ],
)

# ================================================================== VIDEO TWO
w('<div class="divider pb"><div class="n">Video two</div><div class="tt">The Wrong<br>Number</div>'
  '<div class="ss">One wrong digit. Ten years of Fridays. Two women who never saw each other&rsquo;s face. '
  'Two clips: the wedding where the stranger finally appears, and the notebooks that win the court case.</div></div>')

clip(
    "CLIP 2A", "She Texted the Wrong Number. Ten Years Later&hellip;", "The Wrong Number, Scenes 1, 53, 54, 55, 56",
    "about 4:30 (post first)",
    "A terrified wife sends a text to the wrong number. Ten years later she stands at her wedding and introduces the stranger who answered, a woman she has never met. "
    "Nobody stands up. Then her phone lights up.",
    "This is the story your title promises. It is built as a frame: the fear that started it (Scene 1), then the wedding payoff (Scenes 53 to 56), which run back to back (44:00 to 49:18). "
    "The bride&rsquo;s speech in Scene 54 retells the ten years in her own words, so the viewer learns the middle without a single recap shot of yours. "
    "The &ldquo;TEN YEARS LATER&rdquo; card is the only join, and it is a time jump the audience is happy to make.",
    [
        ("Scene 1 (tail)", "about 0:30 to 0:59<br><i>In:</i> Chloe picks up the new phone and types the number. <i>Out:</i> &ldquo;Daddy&rsquo;s home early.&rdquo;",
         "One wrong digit. &ldquo;Wrong receiver, but jollof rice with turkey sounds better.&rdquo; A tiny smile. Then the car outside. The smile vanishes.", "0:25"),
        ("Title card", "graphic, 2 seconds", "<b>TEN YEARS LATER</b>", "0:02"),
        ("Scene 53 (tail)", "about 44:20 to 44:52<br><i>In:</i> &ldquo;She hasn&rsquo;t texted today.&rdquo; <i>Out:</i> &ldquo;And so, I think, is your friend.&rdquo;",
         "The bride checks her phone. Ten years, every Friday, and today nothing. Ada: &ldquo;Aunty Friday taught you that.&rdquo;", "0:32"),
        ("Scene 54", "44:52 to 47:34<br><i>In:</i> &ldquo;Ten years ago, I sent a text message&hellip;&rdquo; <i>Out:</i> Halima whispering &ldquo;Where is she?&rdquo;<br>cut the opening thank-you to the groom and trim about 40s from the middle of the speech",
         "The speech. &ldquo;I have never met her.&rdquo; &ldquo;Her name is Emma. Emma Williams.&rdquo; Silence. No one stands.", "2:00"),
        ("Scene 55", "47:34 to 48:04 (whole scene)",
         "Her phone lights up: &ldquo;Still here.&rdquo; A woman in emerald green rises at the back. &ldquo;You still haven&rsquo;t learned how to cook the right rice.&rdquo; The embrace.", "0:30"),
        ("Scene 56", "48:04 to 49:18<br><i>In:</i> Ada: &ldquo;You&rsquo;re Aunty Friday?&rdquo; <i>Out:</i> &ldquo;&hellip;exactly the person I needed.&rdquo;<br>cut the Tunde exchange",
         "Ada and Tobi hug her: &ldquo;You look exactly like your texts.&rdquo; Chloe: &ldquo;One wrong digit sent my message to the wrong number. It reached exactly the person I needed.&rdquo;", "0:58"),
    ],
    "about 4:27",
    "Over the first 3 seconds of Scene 1, burn in the text: <b>SHE WAS SO AFRAID OF HER HUSBAND, SHE COULDN&rsquo;T CHOOSE WHAT TO COOK.</b> "
    "Start on Chloe typing the number with trembling fingers. The wrong digit is the whole story in one second, and the viewer will already want to know who is on the other end.",
    [
        "<b>Scene 1 to the card:</b> end Scene 1 on Ada&rsquo;s whisper, &ldquo;Daddy&rsquo;s home early,&rdquo; and cut to black. The next thing is the card. It feels like dread, then relief.",
        "<b>Card to Scene 53:</b> from black, the bright hotel suite. The visual shift from fear to joy tells the viewer it worked out, without telling them how.",
        "<b>Scene 53 to 54:</b> straight cut. Halima says &ldquo;Come. Your husband is waiting.&rdquo; Next you are at the reception.",
        "<b>Speech flash-cuts.</b> While Chloe speaks, lay quick 1 to 2 second cutaways over her voice from your own footage: the kitchen (Scene 1), the &ldquo;I think I&rsquo;m afraid of my husband&rdquo; chat (Scene 12, 7:41), "
        "&ldquo;Designed by Chloe&rdquo; (Scene 17, 12:12), and the three notebooks on Zainab&rsquo;s desk (Scene 32, 26:38). Aim for four cutaways, no more. They make the speech visual and they pay off a clip with no flashback scenes.",
        "<b>Scenes 54 to 55 to 56:</b> straight cuts. They run back to back.",
    ],
    [
        "Over Scene 1: <b>SHE SENT ONE TEXT TO THE WRONG NUMBER</b>",
        "The card: <b>TEN YEARS LATER</b>",
        "During the speech, as she says it: <b>SHE HAS NEVER MET HER</b>",
        "In the silence after Emma&rsquo;s name: <b>NO ONE STANDS UP</b>",
        "On the text bubble: <b>&ldquo;Still here.&rdquo;</b> (hold on it 1.5 seconds)",
        "Last frame: <b>FULL STORY ON YOUTUBE &rarr; THE WRONG NUMBER</b>",
    ],
    [
        "Cut Scene 1&rsquo;s tail first. Make sure the chat bubble text is readable in 9:16 (zoom on the phone screen if it is small).",
        "Make the &ldquo;TEN YEARS LATER&rdquo; card in CapCut Text, white on black, with a 1-second fade in.",
        "Lay the Scene 54 speech and mark the four cutaway spots. Drop the cutaway clips on a second track and mute them: keep Chloe&rsquo;s voice running underneath.",
        "Cut the silence after &ldquo;Emma Williams&rdquo; to 2.5 seconds. It must be long enough to hurt.",
        "Zoom (100% to 112%) on the phone screen as it lights up with &ldquo;Still here.&rdquo;",
        "Auto-captions. In Scene 55, make &ldquo;Still here&rdquo; the biggest text in the clip.",
        "Add the end card and export.",
    ],
    "End on Chloe: &ldquo;&hellip;it reached exactly the person I needed.&rdquo; Hold on Emma wiping her tears for a beat. "
    "Black card: <b>It started with one wrong digit.</b> Then: <b>Watch the whole ten years on YouTube: link in comments.</b>",
    [
        ("Title (TikTok) / first line (Facebook)", "She texted the wrong number. Ten years later, the stranger who answered walked into her wedding."),
        ("Caption", "She was too afraid to choose what to cook. One wrong digit later, a stranger became the person who helped save her life. "
                    "They had never met. Full story on YouTube, link in comments. Do you have a friend you&rsquo;ve never met in person? &#128071;"),
        ("Hashtags", "#nollywood #nigerianmovies #friendship #wrongnumber #africanmovies #emotionalstory #movieclips #drama #fyp"),
        ("Pinned comment", "Part 2: what she wrote in the notebooks that won the court case. Full film: [your YouTube link]"),
    ],
)

clip(
    "CLIP 2B", "&ldquo;Nobody Will Believe You&rdquo;: the notebooks", "The Wrong Number, Scenes 32, 33, 34, (card for 35), 36, 38",
    "about 4:40 (post as Part 2)",
    "A woman who was told for years that nobody would believe her walks into court with three blue notebooks. "
    "Her husband&rsquo;s own words, from years ago, are read aloud in front of him.",
    "Scenes 32, 33 and 34 run back to back (26:38 to 30:15): the lawyer sees the notebooks, the husband calls, his sister arrives. "
    "A text card carries you across Scene 35 (it is a chat about starting divorce). Scene 36, the hearing, is the payoff. "
    "The line Kunle says on the phone in Scene 33, &ldquo;you can&rsquo;t even choose between jollof and fried rice without calling me,&rdquo; comes back as the entry Zainab reads in court. "
    "That echo is the heart of the clip, and it holds the clip together.",
    [
        ("Scene 32", "26:38 to 28:17<br><i>In:</i> &ldquo;For years, he told me nobody would believe me.&rdquo; (about 27:20) <i>Out:</i> &ldquo;These will make them believe you.&rdquo;",
         "Chloe lays three blue notebooks and a phone on the desk: two years of records and 41 voice recordings. &ldquo;He told you nobody would believe you.&rdquo;", "0:57"),
        ("Scene 33", "28:17 to 29:04 (whole scene)",
         "Kunle calls: &ldquo;Come home.&rdquo; She says, &ldquo;I&rsquo;ve filed for divorce.&rdquo; &ldquo;You can&rsquo;t even choose between jollof and fried rice.&rdquo; &ldquo;I used to call you. I don&rsquo;t anymore.&rdquo;", "0:47"),
        ("Scene 34", "29:04 to 30:15<br><i>In:</i> Aunty Bola: &ldquo;Safe? Kunle has never laid a finger on you!&rdquo; (about 29:30) <i>Out:</i> &ldquo;I hope it serves you better than it served me.&rdquo;",
         "&ldquo;He just laid his hand on everything else. My money. My friends. My work. My voice.&rdquo; Aunty Bola goes quiet.", "0:42"),
        ("Card", "graphic, 3 seconds", "<b>THE HEARING</b>", "0:03"),
        ("Scene 36", "30:49 to 32:36<br>trim Kunle&rsquo;s lawyer&rsquo;s opening by about 10s and the pause before the judge speaks",
         "Chloe&rsquo;s speech. The house with no windows. Zainab reads the entry: &ldquo;Your mother can&rsquo;t even choose between jollof and fried rice without me. Ada cried in the car.&rdquo; Kunle is no longer confident.", "1:35"),
        ("Scene 38", "33:08 to 33:56<br><i>In:</i> the Judge: &ldquo;The marriage is dissolved.&rdquo; (about 33:20) <i>Out:</i> &ldquo;Let&rsquo;s go home.&rdquo;",
         "The judge reads the verdict. &ldquo;It&rsquo;s over?&rdquo; &ldquo;This part is over.&rdquo; Ada and Tobi run into her arms: &ldquo;Mummy, can we go home?&rdquo;", "0:36"),
    ],
    "about 4:40",
    "Open on the notebooks. Frame one: the three small blue notebooks hit the desk, one after another. "
    "<b>On-screen text:</b> &ldquo;For years, her husband told her nobody would believe her.&rdquo; "
    "Then Chloe: &ldquo;I didn&rsquo;t only tell myself. I wrote it down.&rdquo; If your in-point lets you, start on that line; it is the strongest 5 seconds in the film.",
    [
        "<b>Scenes 32 to 33 to 34:</b> straight cuts, they run back to back. The phone call leads straight into the visit from his sister.",
        "<b>Scene 34 to 36 (the only join):</b> a 3-second black card reading <b>THE HEARING</b>. The viewer knows what that means. Do not explain that Chloe wrote to Emma about it in Scene 35.",
        "<b>The echo.</b> When the Scene 36 entry mentions jollof and fried rice, flash a 1-second cutaway of Scene 33&rsquo;s phone call at that line. Viewers who watched the start of this clip will feel the click.",
        "<b>Scene 36 to 38:</b> a short dip to black, then the judge. The story logic is obvious: hearing, then verdict.",
        "<b>Skipped:</b> Scene 35 (the chat text). Scenes 37, 39 and the rest are in the YouTube video, which is a reason to click.",
    ],
    [
        "Frame one: <b>&ldquo;NOBODY WILL BELIEVE YOU.&rdquo; HER HUSBAND SAID IT FOR YEARS.</b>",
        "When she says &ldquo;forty-one voice recordings&rdquo;: <b>41 RECORDINGS. 3 NOTEBOOKS.</b>",
        "On the jollof line in the hearing: <b>HE SAID THIS IN FRONT OF THEIR CHILDREN</b>",
        "On the verdict: <b>THE MARRIAGE IS DISSOLVED</b>",
        "Last frame: <b>FULL STORY ON YOUTUBE &rarr; THE WRONG NUMBER</b>",
    ],
    [
        "Cut Scene 32 first and check that the first 3 seconds have a clear face and a clear line.",
        "Add the &ldquo;THE HEARING&rdquo; card with a 0.5 second fade.",
        "In Scene 36, zoom slowly (100% to 110%) on Kunle while Zainab reads. The moment he looks less sure is the whole clip.",
        "Boost Zainab&rsquo;s voice slightly so the quote is clear. Keep the courtroom silent after it for 1.5 seconds.",
        "Auto-captions, with the jollof/fried rice line highlighted in yellow in both scenes.",
        "End card, export.",
    ],
    "End on Ada and Tobi running into her arms: &ldquo;Mummy, can we go home?&rdquo; &mdash; &ldquo;Yes, darling. Let&rsquo;s go home.&rdquo; "
    "Black card: <b>And the woman who told her to speak up was a stranger she had never met.</b> Then: <b>Full story on YouTube: link in comments.</b>",
    [
        ("Title (TikTok) / first line (Facebook)", "&ldquo;Nobody will believe you,&rdquo; he told her. She took three notebooks to court."),
        ("Caption", "He never hit her. He just took everything else. For two years she wrote down every word he said, and then the judge heard them. "
                    "Full story on YouTube, link in comments. If you know someone who needs to hear this, share it. &#128071;"),
        ("Hashtags", "#nollywood #nigerianmovies #womenempowerment #africanwomen #movieclips #drama #court #fyp #nigeria"),
        ("Pinned comment", "If you or someone you know is living with controlling behaviour, talk to someone you trust. The full film: [your YouTube link]"),
    ],
)

# ================================================================== VIDEO THREE
w('<div class="divider pb"><div class="n">Video three</div><div class="tt">Sworn<br>Bachelors</div>'
  '<div class="ss">He controlled a billion-dollar empire, but he couldn&rsquo;t control her. '
  'Two clips: the kidnapping and the rescue, and the betrayal by the man she trusted most.</div></div>')

clip(
    "CLIP 3A", "&ldquo;Donald Irwin Doesn&rsquo;t Pay Ransoms&rdquo;", "Sworn Bachelors, Scenes 33, 34, 35, 36, 37, 38",
    "about 4:17 (post first)",
    "A billionaire who has never had anything worth paying for has to decide what the woman he loves is worth. "
    "She is tied to a chair. He is on his way. His enemy is waiting with a gun.",
    "Scene 33 is the return of your cold open, now with context, and it runs unbroken through Scene 38 (29:46 to 33:57). "
    "It is one night in one thread: the chair, the rope, the road, the capture, the villain&rsquo;s reasons, the rescue, the bullet. "
    "No jumps, no trims needed, which keeps the clip honest and the pace fast. "
    "Because it starts in the middle of the story, a two-line card does all the explaining.",
    [
        ("Title card", "graphic, 2 seconds", "<b>HE CONTROLLED A BILLION-DOLLAR EMPIRE&hellip; BUT HE COULDN&rsquo;T CONTROL HER</b>", "0:02"),
        ("Context card", "graphic, 4 seconds", "<b>Emma Reardon. Kidnapped by Marcus Vane. The man who &lsquo;never pays ransoms&rsquo; is racing to reach her.</b>", "0:04"),
        ("Scene 33", "29:46 to 30:31 (whole scene)",
         "Emma and Debby tied up. Marcus on speaker: &ldquo;Donald Irwin has never had anything worth paying for. Until you.&rdquo; Emma twists her wrists: &ldquo;Count the guards, Debby.&rdquo;", "0:45"),
        ("Scene 34", "30:31 to 31:07 (whole scene)",
         "Donald, calm, to Marcus: &ldquo;You win. I&rsquo;ll sign.&rdquo; He is stalling. Michael&rsquo;s drone finds the boatyard.", "0:36"),
        ("Scene 35", "31:07 to 31:43 (whole scene)", "Emma&rsquo;s rope snaps. Her hand is on the door. Then a gun clicks: &ldquo;Leaving so soon?&rdquo;", "0:36"),
        ("Scene 36", "31:43 to 32:27 (whole scene)",
         "Marcus explains his hate. &ldquo;That&rsquo;s what you can&rsquo;t forgive. Not him. Yourself.&rdquo; He slaps her. A drone hums overhead.", "0:44"),
        ("Scene 37", "32:27 to 33:30 (whole scene)",
         "Donald walks in with no weapon and kneels in the rain. &ldquo;Nobody would ever come for you.&rdquo; Ross charges Marcus. BANG.", "1:03"),
        ("Scene 38", "33:30 to 33:57 (whole scene)", "Ross, on the stretcher: &ldquo;Numbers don&rsquo;t lie, Emma&hellip;&rdquo; &ldquo;But people change.&rdquo; Donald holds her. &ldquo;You negotiate like a criminal.&rdquo;", "0:27"),
    ],
    "about 4:17",
    "Cut straight to the title card for 1 second, then Marcus&rsquo;s voice from the speaker, over Emma&rsquo;s face in the rain: "
    "<b>&ldquo;Donald Irwin has never had anything worth paying for. (beat) Until you.&rdquo;</b> "
    "That line, over a bloodied lip, is the hook. If the title card feels slow, drop it to 1.5 seconds and put the context card under the first shot.",
    [
        "<b>Whole clip:</b> six scenes, five straight cuts, all continuous in your script. This is the cleanest chain in all three scripts.",
        "<b>Scene 33 to 34:</b> cut from the dripping warehouse to the wiper blades on the Range Rover. It is the same night, and the match is obvious.",
        "<b>Scene 34 to 35:</b> hard cut. Donald says &ldquo;Michael. Faster.&rdquo; Next you see Emma&rsquo;s rope snapping. Two clocks running at once is why this plays so tense.",
        "<b>Scene 36 to 37:</b> cut on the drone hum to the doors bursting open.",
        "<b>Ross:</b> the context card names nobody but Emma and Marcus. Ross&rsquo;s earlier betrayal is explained in Scene 33 by one line from Debby: &ldquo;They took his phone.&rdquo; That is all a first-time viewer needs.",
    ],
    [
        "<b>HE CONTROLLED A BILLION-DOLLAR EMPIRE&hellip; BUT HE COULDN&rsquo;T CONTROL HER</b>",
        "<b>Emma Reardon. Kidnapped by Marcus Vane. The man who &lsquo;never pays ransoms&rsquo; is racing to reach her.</b>",
        "At Scene 35&rsquo;s gun click: <b>SO CLOSE</b>",
        "At the kneel: <b>ON HIS KNEES. UNARMED. ALONE.</b>",
        "Last frame: <b>WHO TOOK THE BULLET? &rarr; FULL FILM ON YOUTUBE</b>",
    ],
    [
        "Make the two cards in CapCut Text: white serif on black, 1-second fade in. Add a quiet low drone under both.",
        "Do not trim any of the scenes. If you must cut for time, take 4 seconds off the Scene 34 pre-roll.",
        "Add a heartbeat sound under Scene 36 only, rising in volume until the drone hum.",
        "Add a slow zoom in on Donald as he kneels (100% to 115% over 5 seconds).",
        "Keep the gunshot loud and let the next 1.5 seconds be almost silent. Sudden silence is more shocking than more noise.",
        "Auto-captions. Burn in the &ldquo;until you&rdquo; and &ldquo;nobody would ever come for you&rdquo; lines in yellow.",
        "End card, export.",
    ],
    "End on Donald: &ldquo;You negotiate like a criminal.&rdquo; hug, hold 1 second. Then black. "
    "<b>He controlled a billion-dollar empire. He couldn&rsquo;t control her.</b> Then: <b>Full film on YouTube: link in comments.</b>",
    [
        ("Title (TikTok) / first line (Facebook)", "&ldquo;Donald Irwin doesn&rsquo;t pay ransoms.&rdquo; Then he got down on his knees."),
        ("Caption", "The richest man in Lagos has never needed anyone. Then a man with a gun asked him to name a price. "
                    "Full movie on YouTube, link in comments. Who took the bullet? Guess below. &#128071;"),
        ("Hashtags", "#nollywood #nigerianmovies #africanmovies #lagos #billionaire #lovestory #thriller #movieclips #fyp"),
        ("Pinned comment", "Part 2: the mentor who betrayed her, and why she forgave him. Full film: [your YouTube link]"),
    ],
)

clip(
    "CLIP 3B", "&ldquo;I Am the People&rdquo;: the mentor&rsquo;s betrayal", "Sworn Bachelors, Scenes 21, 22, 23, 24, 25 (plus a teaser from Scene 24)",
    "about 4:15 (post as Part 2)",
    "Emma swears that her mentor could never have framed her. She breaks into his office to prove it. "
    "What she finds, and who finds her, takes the floor out from under her. Then she goes to his door in the rain.",
    "Scenes 21 to 25 run back to back (20:38 to 24:59). It is a single investigation: trace the login, break into the office, find the notebook, "
    "get caught by the CFO, hear the truth, confront Ross, and decide what to do. "
    "It works as a story on its own because Emma states what is at stake in her first lines: &ldquo;He gave me his pen. He taught me everything.&rdquo;",
    [
        ("Teaser (Scene 24)", "about 24:04 to 24:12<br><i>In:</i> &ldquo;Numbers don&rsquo;t lie, Emma. People do.&rdquo; <i>Out:</i> &ldquo;I am the people.&rdquo;",
         "Ross on his knees in the rain, destroyed: &ldquo;I am the people.&rdquo;", "0:08"),
        ("Scene 21", "20:38 to 21:41<br>cut Michael&rsquo;s joke at the start; <i>In:</i> Geoffrey: &ldquo;I traced the 2:14 login.&rdquo;",
         "The login came from terminal 14-01. Ross&rsquo;s office. Ross&rsquo;s key card. Emma: &ldquo;He gave me his pen. I&rsquo;ll prove it.&rdquo;", "0:51"),
        ("Scene 22", "21:41 to 22:35 (whole scene)",
         "2 AM. Emma finds a black notebook taped under Ross&rsquo;s drawer: &ldquo;CRESTLINE,&rdquo; over and over. The lights snap on. Charles Okafor: &ldquo;Put it down, Miss Reardon.&rdquo;", "0:54"),
        ("Scene 23", "22:35 to 23:11 (whole scene)",
         "Charles shows her a photo of Ross meeting Marcus. &ldquo;He told me numbers don&rsquo;t lie. He forgot to mention he was one of the people.&rdquo;", "0:36"),
        ("Scene 24", "23:11 to 24:23 (whole scene)",
         "Pouring rain. Ross: &ldquo;It was me.&rdquo; Marcus held Debby over him. &ldquo;I am the people.&rdquo; Donald steps out of the car.", "1:12"),
        ("Scene 25", "24:23 to 24:59 (whole scene)",
         "Donald: &ldquo;Give me one reason not to send you to Kirikiri tonight.&rdquo; Emma: &ldquo;Let him help. For Debby.&rdquo; &ldquo;Don&rsquo;t thank me. Thank her.&rdquo;", "0:36"),
    ],
    "about 4:17",
    "Open on the teaser, then a 2-frame dip to black and a one-line text card over the black: <b>BUT FIRST, SHE HAD TO FIND HIM OUT.</b> "
    "(If you would rather not repeat a scene, start on Scene 22: Emma, phone torch, finding the notebook, lights snapping on. It is the most tense 15 seconds in the clip.)",
    [
        "<b>Teaser to Scene 21:</b> the dip to black and a text card. This is the only join. It uses the teaser as a flash-forward, and Scene 24 later pays it off, which is a story device viewers accept.",
        "<b>Scenes 21 to 22 to 23:</b> straight cuts. In Scene 21 Emma says &ldquo;I&rsquo;ll prove it&rdquo; and in Scene 22 she is already in the dark office.",
        "<b>Scene 23 to 24:</b> straight cut on her line about the people. Scene 24 opens with her banging on Ross&rsquo;s door. It follows immediately.",
        "<b>Scene 24 to 25:</b> straight cut. They are the same moment (&ldquo;CONTINUOUS&rdquo; in the script).",
        "<b>Skip</b> Scenes 18 to 20 (the stairwell, the brother, the balcony). They are good, but they would pull you away from the betrayal.",
    ],
    [
        "Over teaser: <b>THE MAN WHO TAUGHT HER EVERYTHING</b>",
        "After the dip: <b>BUT FIRST, SHE HAD TO FIND HIM OUT</b>",
        "On the black notebook: <b>CRESTLINE. CRESTLINE. CRESTLINE.</b>",
        "On the lights snapping on: <b>SOMEONE WAS WATCHING</b>",
        "Last frame: <b>HE BETRAYED HER. SHE GAVE HIM A SECOND CHANCE. WHY? &rarr; FULL FILM ON YOUTUBE</b>",
    ],
    [
        "Start with the teaser and mark the exact frames where Ross says &ldquo;I am the people.&rdquo; Trim tight on both sides.",
        "In Scene 22, brighten the phone-torch shot slightly so the notebook is readable in a small 9:16 frame.",
        "Add a <b>whip sound</b> (very short) when the lights snap on.",
        "In Scene 24, keep the rain audio loud and drop the music so Ross&rsquo;s voice is naked.",
        "Zoom in slowly on Ross&rsquo;s face during his confession (100% to 115% over 20 seconds).",
        "Auto-captions. Emma&rsquo;s lines in white, Ross&rsquo;s in yellow in Scene 24.",
        "End card, export.",
    ],
    "End on Donald to Ross: &ldquo;Don&rsquo;t thank me. Thank her.&rdquo; Hold on Emma, wet and still standing, for 2 seconds. "
    "Black card: <b>The man she trusted most was the traitor.</b> Then: <b>Full film on YouTube: link in comments.</b>",
    [
        ("Title (TikTok) / first line (Facebook)", "The man who taught her everything framed her for theft. Then she knocked on his door."),
        ("Caption", "He gave her his pen. He called her &lsquo;good girl.&rsquo; He was also the reason she lost her job. "
                    "Full movie on YouTube, link in comments. Would you have forgiven him? Tell me below. &#128071;"),
        ("Hashtags", "#nollywood #nigerianmovies #africanmovies #betrayal #plottwist #movieclips #lagos #drama #fyp"),
        ("Pinned comment", "Part 1 (the kidnapping and the rescue) is on my page. Full film: [your YouTube link]"),
    ],
)

# ================================================================== POSTING PLAN
w('<h1 class="pb">Posting plan</h1>')
w("<p>Six clips, three videos. This is the order I would post them in. The point of the order is to keep each audience coming back and to send them to the right film.</p>")
w("<table><tr><th>Day</th><th>Post</th><th>Why in this order</th></tr>"
  "<tr><td>1</td><td>Clip 3A: Donald Irwin doesn&rsquo;t pay ransoms</td><td>The fastest hook of the six. Thriller content reaches the widest audience, so test your caption and your link first on this one.</td></tr>"
  "<tr><td>2</td><td>Clip 2A: She texted the wrong number</td><td>Your most shareable story. Emotional content spreads on Facebook through shares and comments.</td></tr>"
  "<tr><td>3</td><td>Clip 1A: &ldquo;Your father is a thief&rdquo;</td><td>Mystery plus romance. Different audience from the first two.</td></tr>"
  "<tr><td>4</td><td>Clip 3B: &ldquo;I am the people&rdquo;</td><td>Part 2 for the day-1 audience, who are now waiting for it.</td></tr>"
  "<tr><td>5</td><td>Clip 2B: &ldquo;Nobody will believe you&rdquo;</td><td>Part 2 for day 2. Women&rsquo;s empowerment content tends to attract long comment threads.</td></tr>"
  "<tr><td>6</td><td>Clip 1B: The lodge</td><td>Part 2 for day 3.</td></tr></table>")
w("<h3>After each post</h3>")
ul([
    "Reply to every comment in the first hour. It tells the platform people are talking.",
    "Look at the retention graph. If most viewers leave in the first 5 seconds, change the hook line and re-post. If they leave in the middle, trim 15 seconds.",
    "Pin a comment with the YouTube link and the Part 2 teaser. Put the link in your bio too.",
    "Ask one small question in every caption (&ldquo;Who took the bullet?&rdquo;). Comments beat likes.",
    "Keep the thumbnail frame (TikTok cover) on a face with a strong expression: Olivia with the sunglasses off, Chloe at the mic, Donald kneeling.",
])
w("<h3>If a clip does well</h3>")
w("<p>Cut a second clip from the same video the same way: look for the next unbroken run of scenes that opens on a shock. "
  "Bachelors scenes 17 to 20 (Framed, the stairwell, the brother at the door, the balcony and the brick) run back to back for 4:38. "
  "For Durose, the prison stretch (Scenes 17 to 21, from 12:34) is the next place I would look.</p>")

html = (
    '<!doctype html><html><head><meta charset="utf-8"><title>Short-Form Clip Plans</title>'
    '<link rel="stylesheet" href="style.css"></head><body>' + "".join(out) + "</body></html>"
)
(HERE / "index.html").write_text(html, encoding="utf-8")
print("wrote index.html", len(html))
