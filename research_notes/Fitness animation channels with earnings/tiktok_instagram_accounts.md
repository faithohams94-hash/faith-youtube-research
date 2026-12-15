# TikTok and Instagram accounts posting animated fitness content (data pulled 2026-12-15)

Method note: all TikTok follower, like and video counts come from curl requests to each public profile page (`https://www.tiktok.com/@handle`), read from the embedded `__UNIVERSAL_DATA_FOR_REHYDRATION__` JSON (`webapp.user-detail` -> `followerCount`, `heartCount`, `videoCount`), on 2026-12-15. Each linked profile URL returned a real user record. Social links for the YouTube channels come from each channel's public `youtube.com/@handle/about` page, fetched the same day. Instagram pages returned only a login wall with no og:description, Social Blade returned a Cloudflare "Just a moment..." page, and tokportal/gethandler/muscleandmotion.com could not be reached from this session. So **no Instagram numbers were verified**. Instagram URLs below are listed only because the brand's own YouTube "About" links point to them. They are marked "IG URL from YouTube About; counts unverified".

## Q1. Which TikTok/Instagram accounts post animated fitness content, and how big are they?

### Takeaway
I verified 17 TikTok accounts with live counts and 10 Instagram handles linked from official YouTube channels. The biggest animated-fitness TikToks are SciePro (2.57M followers, anatomy), BlueGym Animation (971K, Spanish 2D cartoon gym bro), Muscle & Motion (911K, 3D muscle anatomy) and fan.ricoanimtion.uk (863K, cartoon gym comedy). Among the named YouTube brands, Workout 4D's TikTok is mid-size (99.9K followers, 815K likes) and Workout Guru's is small (35.9K). I found no official TikTok for P4P or Yellow Dude. Both only link Instagram (Yellow Dude) or nothing (P4P).

### Cited Findings

**Verified TikTok accounts (sorted by followers; source for every row is the profile page itself, fetched 2026-12-15)**

| # | Account (nickname) | URL | Followers | Total likes | Videos | Style | Monetisation signals (from bio/links) |
|---|---|---|---|---|---|---|---|
| 1 | SciePro | [tiktok.com/@sciepro](https://www.tiktok.com/@sciepro) | 2,571,120 | 5,403,572 | 274 | 3D medical/anatomy animation, including exercise muscle breakdowns (e.g. deadlift anatomy) | Bio: "We create and sell the most accurate digital 3D models of human anatomy"; link coloring.sciepro.com, so it sells 3D models and products |
| 2 | BlueGym Animation | [tiktok.com/@bluegym.animation](https://www.tiktok.com/@bluegym.animation) | 971,210 | 14,997,191 | 233 | Spanish-language 2D cartoon "gymbro" explainer animations | Bio: "10% Código BLUEGYM en Myprotein" (affiliate/sponsor code), "Rutinas" (routines) plus bluegymanimation.com |
| 3 | Muscle & Motion | [tiktok.com/@muscleandmotion](https://www.tiktok.com/@muscleandmotion) | 911,360 | 3,975,574 | 744 | 3D anatomical muscle model performing exercises, with target muscles highlighted | Videos push its paid "Strength Training App - link in bio" ([video caption](https://www.tiktok.com/@muscleandmotion/video/7452294670777912583)) |
| 4 | fan.ricoanimtion.uk (user91427688587) | [tiktok.com/@fan.ricoanimtion.uk](https://www.tiktok.com/@fan.ricoanimtion.uk) | 863,467 | 10,284,843 | 849 | 3D cartoon gym-comedy and leg-day memes (repost/fan-style account, no bio) | No bio or link, so only possible TikTok creator payouts |
| 5 | BetterMe (verified) | [tiktok.com/@betterme.app](https://www.tiktok.com/@betterme.app) | 806,153 | 7,959,730 | 577 | Fitness-app brand account (Pilates). Mostly live-action. Borderline, include only as an app-marketing benchmark | Link bttrm.co/Workout_Plan (paid app funnel) |
| 6 | Blue Gym Animation (second account) | [tiktok.com/@bluegymanimation](https://www.tiktok.com/@bluegymanimation) | 525,322 | 10,523,481 | 290 | Same Spanish 2D gymbro cartoon style | Bio says "YT⤵️ cuenta no oficial" and links BlueGym.oia.bio/canal. It may be a fan/unofficial mirror, which I could not confirm |
| 7 | Workout 4D Official | [tiktok.com/@workout_4d](https://www.tiktok.com/@workout_4d) | 99,934 | 815,168 | 1,944 | 3D animated female model doing low-impact home workouts (belly fat, arms, sofa/bed workouts) | Bio "Official Workout 4D from YouTube", link youtube.com/@WORKOUT4D. It funnels to YouTube AdSense |
| 8 | RossyFit Animation | [tiktok.com/@rossyfit.animation](https://www.tiktok.com/@rossyfit.animation) | 56,285 | 639,932 | 28 | Spanish 2D animated female character "Reina empieza a ir al GYM" (gym story) | Links Instagram. High likes per video (about 22.9K) |
| 9 | fitonomy | [tiktok.com/@fitonomyapp](https://www.tiktok.com/@fitonomyapp) | 43,654 | 376,489 | 283 | 3D animated exercise demos (the "Fitonomy style" that Fiverr sellers copy, see [Fiverr](https://fiverr.com/wizzyoung/do-workout-animation-in-fitonomy-or-demic-style)) | Bio: "FitonomyApp... Available for iOS and Android" (app subscriptions) |
| 10 | 3DMEdico | [tiktok.com/@3dmedico](https://www.tiktok.com/@3dmedico) | 41,139 | 200,404 | 882 | 3D medical/muscle anatomy animations (e.g. upper arm muscles) | WhatsApp channel link and number |
| 11 | Workout Guru | [tiktok.com/@workoutguru.uk](https://www.tiktok.com/@workoutguru.uk) | 35,898 | 114,288 | 1,110 | 3D animated model doing follow-along workouts for men and seniors | Bio: "Watch Free Workouts" linking youtube.com/@workout-guru; site workoutguru.fit |
| 12 | Follow animations | [tiktok.com/@animations6262](https://www.tiktok.com/@animations6262) | 3,796 | 10,357 | 441 | 3D animated gym workout series (12-part journey) | None visible |
| 13 | stickman_gym | [tiktok.com/@stickman_gym](https://www.tiktok.com/@stickman_gym) | 590 | 1,595 | 71 | Stickman gym/sport motivation | Links sportstickman.com (merch/brand site) |
| 14 | Captain Workout | [tiktok.com/@captainworkout.com](https://www.tiktok.com/@captainworkout.com) | 469 | 7,758 | 57 | Fitness brand whose YouTube has 619K subs and 62.4M views; I did not confirm the animation style | Bio "Start your transformation" plus captainworkout.com paid programmes ("Hero Project", "Shred Camp" per [YouTube About](https://www.youtube.com/@captainworkoutYT/about)) |
| 15 | 3D_workaut | [tiktok.com/@3dworkout](https://www.tiktok.com/@3dworkout) | 229 | 1,764 | 25 | Russian "Воркаут" (street workout). I did not confirm it is animated | None |
| 16 | Animated Muscle | [tiktok.com/@animatedmuscle](https://www.tiktok.com/@animatedmuscle) | 33 | 182 | 18 | "Animated gym exercises - See the muscles work - New video every day" | None (new account) |
| 17 | AI Gym | [tiktok.com/@animatedfitness](https://www.tiktok.com/@animatedfitness) | 19 | 653 | 29 | "Everything to know health and fitness related (Ai Version)": AI-animated fitness | None (tiny) |

Other tiny accounts that exist but are not meaningful (all under 60 followers on 2026-12-15): [@fitnessanimation](https://www.tiktok.com/@fitnessanimation) (11 followers), [@workout3d](https://www.tiktok.com/@workout3d) (55), [@anatomyfit3d](https://www.tiktok.com/@anatomyfit3d) (3), [@musclemap3d](https://www.tiktok.com/@musclemap3d) (1, links an App Store workout app), [@gym.animation](https://www.tiktok.com/@gym.animation) (12), [@visual.fitness.app](https://www.tiktok.com/@visual.fitness.app) (19, 3D body-visualizer app).

**Handles checked that do NOT belong to the named brands.** These are placeholder or unrelated accounts, so don't cite them: @workout4d (15 followers, "Sid Ra"), @p4p (2,114 followers, 0 videos), @passion4profession (142 followers, bio "profile for fitness exersise", likely unofficial), @workoutguru ("EXPO GUY", 3 followers), @yellowdude (7), @yellow.dude (11, "Yellow Yellow"), @yellowdude_official (1). The handles @workoutanimation, @animatedworkout, @gymanimation, @muscleanimation, @p4pfitness, @anabolicstick and @healthcartoons returned "user not found" (statusCode 10221).

**Top posts with verified views (from the video pages' embedded `webapp.video-detail` JSON, 2026-12-15)**
- Muscle & Motion, "Watch all muscles in 3d animation" (23 s, posted 2020-02-14): **578,500 views, 7,760 likes**. [Video](https://www.tiktok.com/@muscleandmotion/video/6793319059078368518)
- Muscle & Motion, "Watch all muscles in 3D animation" (53 s, 2020-02-08): 25,600 views, 311 likes. [Video](https://www.tiktok.com/@muscleandmotion/video/6791063332112715014)
- fan.ricoanimtion.uk, "During my leg workout.." (13 s, 2023-09-24): **144,800 views, 1,050 likes**. [Video](https://www.tiktok.com/@fan.ricoanimtion.uk/video/7282393446638292256)
- A third-party analysis reports a TikTok from "WORKOUTS FOR HOME AND GYM" (3D figure, five exercises, muscles lighting red) at 3.5M+ views. Not verified, because I could not find the handle (@workoutsforhomeandgym does not exist) and could not reach the source (gethandler.ai) from this session. Search snippet only.

**Instagram accounts (URLs taken from each brand's official YouTube About page on 2026-12-15; IG counts unverified because Instagram served a login wall)**
- Workout 4D: [instagram.com/workout_4d](https://www.instagram.com/workout_4d/) (also Pinterest, Facebook and a WhatsApp channel). Source: [YouTube About](https://www.youtube.com/@WORKOUT4D/about), YouTube 4.88M subscribers
- Workout Guru: [instagram.com/workoutguru.fitness](https://www.instagram.com/workoutguru.fitness/) (plus X @workout_guru_uk, Pinterest, Facebook, WhatsApp, workoutguru.fit). Source: [YouTube About](https://www.youtube.com/@workout-guru/about), YouTube 907K subs, 639 videos. Channel says "All exercises are demonstrated by a 3D animated model, not a real person"
- Yellow Dude: [instagram.com/yellow.dude](https://www.instagram.com/yellow.dude/) (plus an Amazon affiliate link amzn.to and Bilibili space 368004045, with a Chinese business email). Source: [YouTube About](https://www.youtube.com/@YellowDude/about), 247K subs, 424 videos. No TikTok link given
- RossyFit Animation: [instagram.com/rossyfitanimation](https://www.instagram.com/rossyfitanimation/). Source: [YouTube About](https://www.youtube.com/@RossyFitAnimation/about), 163K subs
- Anabolic Stick (stickman bodybuilding explainer): [instagram.com/anabolicstick](https://www.instagram.com/anabolicstick/). Source: [YouTube About](https://www.youtube.com/@AnabolicStick/about), 111K subs. Links anabolicinsights.ai referral, has a business email, no TikTok found
- Best Exercises: [instagram.com/bestexercises_](https://www.instagram.com/bestexercises_/). Source: [YouTube About](https://www.youtube.com/@BESTEXERCISESCHANNEL/about), 510K subs
- Health Cartoons (2D health animation): [instagram.com/healthcartoonschannel](https://www.instagram.com/healthcartoonschannel/). Source: [YouTube About](https://www.youtube.com/@HealthCartoons/about), 213K subs, 54.1M views
- Captain Workout: [instagram.com/captainworkout.official](https://www.instagram.com/captainworkout.official/). Source: [YouTube About](https://www.youtube.com/@captainworkoutYT/about)
- Muscle & Motion (IG): the company's own site claims "4,200,000 Instagram Followers" and "4000 3D Videos" (search snippet of [muscleandmotion.com](https://www.muscleandmotion.com/?p=1037); the page was unreachable for me, and I did not confirm the IG handle URL)
- Blue Gym Animation: TokPortal (third-party estimate) reported @bluegym.animation at about 977K followers and 222 videos on 2026-11-05 ([TokPortal](https://www.tokportal.com/tool/tiktok-profile-analytics-checker/bluegym.animation)), which agrees with my 971K/233 reading. TokPortal reported @bluegymanimation at about 538.7K with an 11.61% engagement rate on 2026-07-31 ([TokPortal](https://www.tokportal.com/tool/tiktok-profile-analytics-checker/bluegymanimation)). I found no Instagram data.

**P4P (Passion4Profession)**: the YouTube About page (2.52M subs, 471 videos) links only passion4profession.net, Facebook, X @P4P_Inc and an abs app (onelink.to/p4p_abs_app). It links no TikTok or Instagram ([YouTube About](https://www.youtube.com/@Passion4Profession/about)). The channel says it has been "The Original Home of 3D Fitness!... since 2008".

**Related YouTube channels in the niche with no TikTok found**: 5 Minute Fitness (@5-minutefitness1, 2.29M subs, 231.8M views, links 5minutefitness.com); Zumba-3D-Workouts (309K subs, TikTok [@zumba3dworkouts](https://www.tiktok.com/@zumba3dworkouts) has only 28 followers). Source: YouTube About pages fetched 2026-12-15.

### Inferences
- Large animated-fitness YouTube brands have weak TikTok footprints. Workout 4D has 4.88M YouTube subs but under 100K TikTok followers, and Workout Guru has 907K subs vs 35.9K. They seem to use TikTok mainly to send viewers back to YouTube.
- On TikTok the winners are humour or persona-driven 2D cartoon accounts (BlueGym, RossyFit, the Rico-style comedy reposts), plus anatomy/3D-model companies (SciePro, Muscle & Motion) that use TikTok as a funnel for product sales.
- Likes per video: BlueGym about 64K, RossyFit about 22.9K, fan.ricoanimtion about 12.1K, Muscle & Motion about 5.3K, Workout 4D about 420, Workout Guru about 103. Workout 4D posts a lot (1,944 videos) but each post earns little engagement.

### Gaps
- Instagram follower and post counts for every account: Instagram required login, and Social Blade was behind Cloudflare. They need manual checking.
- Top-post views for most accounts: the profile HTML holds no video list. I measured views only for three videos whose URLs I found in search.
- I found no official TikTok for P4P or Yellow Dude. Yellow Dude's Bilibili presence suggests a China-based creator, which would explain the absence.
- TikTok hashtag pages (/tag/...) and /discover/ pages did not render creator data via curl, so hashtag-based discovery was limited. I found accounts through guessed handles, search snippets and YouTube About links.

## Q2. How do these accounts make money, and what might they earn?

### Takeaway
The accounts mostly don't earn from TikTok views directly. They sell apps (Muscle & Motion, Fitonomy, P4P abs app, BetterMe), take sponsor or affiliate codes (BlueGym's Myprotein 10% code, Yellow Dude's Amazon link, Anabolic Stick's referral link), sell 3D models (SciePro), sell programmes (Captain Workout) or send traffic to YouTube AdSense (Workout 4D, Workout Guru). TikTok Creator Rewards income is probably small because most clips are under the 1-minute minimum.

### Cited Findings
- TikTok Creator Rewards pays roughly $0.40–$1.00 per 1,000 qualified views. It requires being 18+, 10K followers, 100K views in the last 30 days, and original videos of at least 1 minute ([monetizednow / fluxnote summaries via search](https://monetizednow.com/monetize-faceless-tiktok); [fluxnote](https://fluxnote.io/guides/how-to-make-money-faceless-tiktok-account)). One article says fully synthetic AI content often earns close to nothing and cites a $34 first monthly payout ([lilachbullock.com](https://www.lilachbullock.com/ai-generated-videos-monetised-tiktok/)). These are blog sources, so treat them as rough.
- Health/fitness RPM is claimed at $0.60–$1.20 per 1,000 views ([inreels.ai](https://www.inreels.ai/blog/faceless-tiktok-ideas)). This is a blog claim and unverified.
- BlueGym: Myprotein code "BLUEGYM" for 10% off, plus bluegymanimation.com (TikTok bio, 2026-12-15).
- Muscle & Motion: TikTok captions say "Check out the Muscle and Motion Strength Training App - link in bio!" ([video](https://www.tiktok.com/@muscleandmotion/video/7452294670777912583)). The app is on the App Store ([Apple](https://apps.apple.com/us/app/-/id1302056349)).
- SciePro: "We create and sell the most accurate digital 3D models of human anatomy" (TikTok bio).
- Fitonomy: "Available for iOS and Android" (TikTok bio).
- Workout 4D and Workout Guru: TikTok bios link to their YouTube channels. Workout Guru also runs workoutguru.fit ([YouTube About](https://www.youtube.com/@workout-guru/about)).
- P4P: abs app link onelink.to/p4p_abs_app ([YouTube About](https://www.youtube.com/@Passion4Profession/about)).
- Yellow Dude: Amazon affiliate link amzn.to/3UzPJeg plus a business email ([YouTube About](https://www.youtube.com/@YellowDude/about)).
- Captain Workout: paid programmes "Hero Project" and "Shred Camp" on captainworkout.com ([YouTube About](https://www.youtube.com/@captainworkoutYT/about)).
- Freelancers on Fiverr and Upwork sell 3D workout animations for these formats, so a cheap production supply exists ([Fiverr example](https://fiverr.com/devodee/do-3d-workout-animation-video-fitness-animation-anatomy-animation)).

**Earnings estimates (our estimate, not reported figures).** Method: lifetime views are unknown. On the three measured videos, views ran about 75–140x likes (578.5K/7,760 = 75x; 25.6K/311 = 82x; 144.8K/1,050 = 138x). I apply 75–140x to total likes to approximate lifetime views. I then apply $0.40–$1.00 per 1,000 views **only if all views qualified**, which they don't, because most clips are under 60 s. These numbers are **lifetime upper bounds on Creator Rewards**, not annual income.

| Account | Total likes | Implied lifetime views (75–140x) | Creator Rewards upper bound, lifetime (our estimate) | Main real revenue (from bio/links) |
|---|---|---|---|---|
| @bluegym.animation | 15.0M | about 1.1B–2.1B | about $450K–$2.1M if 100% qualified; realistically a small fraction | Myprotein affiliate code, own site, YouTube (561K subs) |
| @bluegymanimation | 10.5M | about 0.8B–1.5B | about $320K–$1.5M (same caveat) | Unclear (bio says unofficial) |
| @fan.ricoanimtion.uk | 10.3M | about 0.77B–1.44B | about $310K–$1.4M (same caveat; 13-s clips don't qualify) | None visible; likely little income |
| @sciepro | 5.4M | about 0.4B–0.76B | about $160K–$760K (same caveat) | 3D model and product sales |
| @muscleandmotion | 4.0M | about 0.3B–0.56B | about $120K–$560K (same caveat) | App subscriptions |
| @workout_4d | 815K | about 61M–114M | about $24K–$114K (same caveat) | YouTube AdSense funnel |
| @rossyfit.animation | 640K | about 48M–90M | about $19K–$90K | YouTube/IG funnel |
| @fitonomyapp | 376K | about 28M–53M | about $11K–$53K | App |
| @workoutguru.uk | 114K | about 8.6M–16M | about $3K–$16K | YouTube funnel, site |

### Inferences
- The view multipliers come from only three videos, two of them from one account, so the ranges are very uncertain. Treat them as order-of-magnitude only. Because of the 60-second rule, real Creator Rewards revenue is likely 0–20% of these bounds. That 0–20% is our judgement, not a sourced figure.
- For brand accounts (Muscle & Motion, SciePro, Fitonomy, BetterMe), TikTok is a customer-acquisition channel, and app/product revenue probably dwarfs any creator payouts.

### Gaps
- None of these creators has published TikTok or Instagram earnings that I could find.
- Instagram has no general ad revenue share, so IG income would come from sponsors, affiliates and app links. I could not size it without follower data.
- I could not see sponsorship rates (e.g. BlueGym x Myprotein).
