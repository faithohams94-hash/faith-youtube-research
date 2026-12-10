from pathlib import Path
HERE=Path(__file__).resolve().parent
o=[];w=o.append
def box(l,t,c=""): w(f'<div class="box {c}"><b class="l">{l}</b>{t}</div>')
def ul(i,c=""): w(f'<ul class="{c}">'+"".join(f"<li>{x}</li>" for x in i)+"</ul>")
def tbl(h,rows):
    w("<table><tr>"+"".join(f"<th>{x}</th>" for x in h)+"</tr>")
    for r in rows: w("<tr>"+"".join(f"<td>{x}</td>" for x in r)+"</tr>")
    w("</table>")
w('<div class="cover"><div class="k">Corrections to reach 10/10</div><div class="t">Dollar vs Gold<br>The First 33 Seconds</div><div class="s">Every change to make, in the order to make them: hook, order, motion, numbers and sound.</div><div class="m">Based on the 33-second, 1920x1080 clip you sent.<br>I reviewed the picture only. I could not hear the audio.</div></div>')
w("<h1>The verdict in one page</h1>")
w("<p>Current score: <b>7/10</b>. The charts are clean and the story climbs well. Three things hold it back: the best line arrives at 30 seconds, the first 4 seconds are generic, and most of the middle sits still. Fix those, verify the numbers, and add the audio changes below, and this becomes a strong 9 to 10 opening.</p>")
tbl(["Problem","Where","Fix","Impact"],[
["Hook arrives too late","74% stat at 0:30","Open on it (or on 62%/gold) in the first 3 seconds","Highest"],
["Generic open","Washington close-up 0:00, globe 0:02","Replace with the stat plus a moving chart","High"],
["Static grey slides","0:04 to 0:30","Add constant motion and one new element every 1.5 to 2s","High"],
["Slow middle cards","Coin card 0:12, empty axes 0:16, survey title 0:26","Cut or merge","Medium"],
["Unchecked numbers","27% vs 18%, 56.7%, 62.1%, 64/100, 74%","Verify against the cited sources, fix labels","Medium (trust)"],
["Audio unknown","Whole clip","Follow the sound checklist","High"]])
w('<h2 class="pb">1. The hook: first 3 seconds</h2>')
w("<p>The strongest fact in the clip is that 74% of central banks expect to hold fewer dollars within five years. It is currently the last frame. It should be the first.</p>")
box("Option A (recommended): stat first","Frame 1 (0:00): the big red <b>74%</b> slams in on black or dark navy, with <b>EXPECT TO HOLD FEWER DOLLARS</b> under it. Narrator, one breath: &ldquo;Almost three in four central banks say they will hold fewer dollars within five years.&rdquo; Then cut to the chart and ask: &ldquo;So where is the money going?&rdquo;","hook")
box("Option B: the question","Open on the gold bars with the word <b>GOLD.</b> already on screen and the bar chart (gold 27% over Treasuries 18%) sliding in. Narrator: &ldquo;For the first time in decades, central banks hold more gold than US government bonds.&rdquo; (Check this claim against the ECB source first.)","hook")
box("Option C: the drop","Start the dollar-share line already falling from 72% with the counter spinning down to 56.7%. Narrator: &ldquo;In 25 years the dollar has lost about a fifth of its place in the world&rsquo;s reserves.&rdquo; (72 to 56.7 is 15.3 points, a 21% relative fall. Confirm with exact COFER figures.)","hook")
w("<h3>Remove from the opening</h3>")
ul(["The red Washington banknote close-up (0:00 to 0:02). It reads as every finance video ever made. Keep it as a 1-second texture behind the stat if you love the colour.","The spinning globe with the US DOLLAR badge (0:02 to 0:04). It adds no information."])
w('<h2 class="pb">2. Re-order the 33 seconds</h2>')
w("<p>Same material, new order. Every beat has a job, and nothing sits still for more than 2 seconds.</p>")
tbl(["New time","Beat","Source frame","Change"],[
["0:00 to 0:04","HOOK: 74% expect fewer dollars","Old 0:30 to 0:33","Move to the front, slam in, no fade"],
["0:04 to 0:09","Where is it going? GOLD.","Old 0:10 gold bars","Keep the full-bleed gold, add slow push, word pops"],
["0:09 to 0:14","Gold 27% passes Treasuries 18%","Old 0:08 bar chart","Animate the bars growing; flash the crossover"],
["0:14 to 0:19","Treasuries drop to No. 2","Old 0:14 ranking","Animate the two rows swapping places"],
["0:19 to 0:27","The dollar&rsquo;s slide, 72% to 56.7%","Old 0:16 to 0:26","Chart already running at 0:19 (no empty axes), counter ticking"],
["0:27 to 0:33","64 of 100 central banks, then the survey","Old 0:26 to 0:30","Merge the survey title card into the 64/100 grid"],
["0:33 on","Open loop into the explanation","New","End on a question, not a statistic"]])
w("<p>Drop the world-map pins slide (old 0:04 to 0:08) from the opening, or cut it to under 1.5 seconds. It is a context slide, not a hook slide. Save it for the explanation after the opening. Drop the Iron Age coin card entirely unless the narration needs it.</p>")
w('<h2 class="pb">3. Slide by slide fixes</h2>')
tbl(["Old time","What is there","Fix"],[
["0:00","Washington on red","Remove or reduce to a 1-second background"],
["0:02","Globe, US DOLLAR","Remove"],
["0:04 to 0:08","Map, title fades in, then pins","Title should be fully visible when the slide appears; pins pop in one by one every 0.15s. Keep under 3s or move later"],
["0:08","Bars: US Treasuries 18%, Gold 27%","Make bars grow with a sound hit; the 27% label should land on the beat of the word &ldquo;gold&rdquo;"],
["0:10","Gold bars, GOLD.","Strongest image in the clip: keep it. Add a slow 105% push-in and a light flash on the word"],
["0:12","Buried, Iron Age coins","Cut. It is a tangent that costs 2 to 3 seconds of attention. If you need it, move it later in the video"],
["0:14","Gold No.1 up, US Treasuries No.2 down","Animate the swap. Use a green up arrow and a red down arrow that move"],
["0:16 to 0:18","Chart: title fades in over an empty grid","Start with the axes already drawn and the line already moving. No empty frames"],
["0:20 to 0:24","Line chart draws, label 62.1% drifts","Pin the 62.1% label to the line end so it follows. Remove it if it does not track the exact point"],
["0:26","Central Bank Survey title card","Merge with the next slide. It is a pause between two facts"],
["0:28","64 of 100 icon grid","Great. Fill the 64 icons quickly, one wave in under 1.5 seconds"],
["0:30 to 0:33","74% / Expect to hold fewer dollars within 5 years","Move to the front. Same slide works as the hook"]])
w('<h2 class="pb">4. Motion rules for the whole video</h2>')
ul(["<b>Something new on screen every 1.5 to 2 seconds</b>: a bar, a label, a pin, an arrow, a zoom. The current grey slides hold the same picture for 3 to 5 seconds.",
"<b>Add a slow camera move to every slide</b>: 100% to 106% push-in, or a small horizontal drift. Static slides feel like PowerPoint.",
"<b>Texture the background</b>: the flat grey with a vignette is clean but sleepy. Add a very subtle moving grain or a faint animated grid, or alternate light and dark slides to break the monotony.",
"<b>Use colour for meaning</b>: red for the dollar, gold for gold, navy for everything else. You already do this on the best slides; make it strict.",
"<b>Fade-ins on titles are slow.</b> Replace with a 4-frame snap or slide-in so the viewer can read the slide from the first frame.",
"<b>Keep text big.</b> Chart axis labels and source lines are unreadable on a phone. Make axis labels at least 32 px on a 1080p frame, and keep sources small but present."])
w('<h2 class="pb">5. Verify the numbers before you publish</h2>')
w("<p>I can only see the figures on screen, not check them. For a finance audience a single wrong number ends your credibility, so confirm every one below against the source printed on the slide.</p>")
tbl(["On-screen claim","Source on slide","What to check"],[
["Gold 27% vs US Treasuries 18% of global reserves, 2026","European Central Bank, 2026","Are these shares of official reserves at market value? Is the date the same year? State the basis"],
["Gold passes Treasuries as the top safe asset","European Central Bank","Say &ldquo;by value of holdings&rdquo; if that is what it is. Do not say &ldquo;more than ever&rdquo; unless the source says so"],
["Dollar share 72% in 2001, 56.7% in 2026","IMF COFER (Q2 2026), values approximate","Replace &ldquo;approximate&rdquo; with exact COFER figures. Use the same quarter for the first and last point"],
["62.1% label on the chart","IMF COFER","Make sure it sits on the exact year of that value, and that the year is visible"],
["64 out of 100 central banks","World Gold Council survey, June 2026","Check what the 64 refers to (e.g. expect gold reserves to rise?). Make the label say exactly that"],
["74% expect to hold fewer dollars within 5 years","World Gold Council Central Bank Gold Reserves Survey","Check it is 74% of respondents, how many respondents there were, and the exact wording of the question"]])
box("Show your sources","Keep the source line on every chart, and put the full list in the description with links. Add a pinned comment with the same list. It protects you and it builds trust.")
w('<h2 class="pb">6. Sound and voiceover</h2>')
w("<p>I could not hear the audio, so this is a checklist for you to test against, not a review of it.</p>")
ul(["<b>First word within 0.5 seconds.</b> No intro music swell, no breath, no &ldquo;hey guys&rdquo;.",
"<b>One idea per sentence.</b> Short lines on the numbers: &ldquo;Seventy-four percent.&rdquo; Pause. &ldquo;Of central banks.&rdquo;",
"<b>Hit sounds on every number reveal</b> (a low thud for 74%, a soft tick for the counter). Keep them quiet; they should be felt, not noticed.",
"<b>Music under the narration at 10 to 15%.</b> If the music is louder than that during a number, you lose the number.",
"<b>Duck the music for 0.3s on the hook line</b> so the line lands clean.",
"<b>Cut every breath and gap</b> over 0.25 seconds in the first 30 seconds.",
"<b>Check the loudness.</b> Aim for about -14 LUFS integrated, true peak under -1 dB. Play it on a phone speaker."])
w('<h2 class="pb">7. The first-30-seconds script (use or adapt)</h2>')
w("<p>This is a suggested script. Change the wording to your voice, and keep every number tied to a verified source.</p>")
box("0:00","<b>On screen:</b> 74% slams in. <b>Say:</b> &ldquo;Seventy-four percent of central banks expect to hold fewer dollars within five years.&rdquo;","hook")
box("0:04","<b>On screen:</b> gold bars, GOLD. <b>Say:</b> &ldquo;And there is one asset they are buying instead.&rdquo;")
box("0:09","<b>On screen:</b> bars grow, gold 27% passes Treasuries 18%. <b>Say:</b> &ldquo;Gold now makes up more of the world&rsquo;s reserves than US Treasuries.&rdquo; (Verify.)")
box("0:19","<b>On screen:</b> the line falls from 72% to 56.7%. <b>Say:</b> &ldquo;The dollar&rsquo;s share has dropped from 72% in 2001 to about 57% today.&rdquo; (Use the exact COFER value.)")
box("0:27","<b>On screen:</b> 64 icons fill. <b>Say:</b> &ldquo;Sixty-four out of a hundred central banks say&hellip;&rdquo; (finish with the survey&rsquo;s exact wording.)")
box("0:31","<b>Say:</b> &ldquo;So is the dollar finished? That is the wrong question. Here is what is really happening.&rdquo; This is the open loop that carries them into the next section.")
w("<h2>8. Final 10/10 checklist</h2>")
ul(["A number or a question on screen in the first frame.","The first spoken word is in the first 0.5 seconds.","No slide holds still for more than 2 seconds.","No title fades in over an empty chart.","Every number matches its source exactly, and the source is on the slide.","The first 30 seconds end on an open question.","Music is under the voice at every number.","It plays well muted: captions or large on-screen text carry every key line.","The thumbnail uses the 74% frame or the gold frame, with 3 to 4 big words.","You watched it on a phone, at arm&rsquo;s length, and nothing was hard to read."])
(HERE/"index.html").write_text('<!doctype html><html><head><meta charset="utf-8"><title>Corrections</title><link rel="stylesheet" href="style.css"></head><body>'+"".join(o)+"</body></html>",encoding="utf-8")
