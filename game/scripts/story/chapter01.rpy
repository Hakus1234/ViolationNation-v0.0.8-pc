label intro_choice(input_text="None", input_default="None"):
    $ content = renpy.input(input_text, default=input_default, length = 14)
    $ content = content.content if isinstance(content, Text) else content
    $ content = content.strip()
    return content

image day001 handjob 1 = Movie(play="/videos/day001 handjob 1.webm", start_image="/videos/day001 handjob 1.webp")
image day001 handjob 2 = Movie(play="/videos/day001 handjob 2.webm", start_image="/videos/day001 handjob 2.webp")
image day001 blowjob 1 = Movie(play="/videos/day001 blowjob 1.webm", start_image="/videos/day001 blowjob 1.webp")
image day001 blowjob 2 = Movie(play="/videos/day001 blowjob 2.webm", start_image="/videos/day001 blowjob 2.webp")

label chapter01:
    play music music_long_dark fadein 1.0 fadeout 1.0
    scene intro01 with dissolve
    "In the not so distant future, the United Nations is disbanded after repeated global policy failures, infrequent action, and waning influence."
    "With the resulting power vacuum, a handful of the richest, most powerful countries put their differences aside to form a new multipolar world order to govern the planet - the World Council."
    "The World Council starts passing many new controversial policies affecting all aspects of life on Earth. One of them being the highly contentious \"Hwalchag Act\"."
    "Every year, 2 citizens from every country in the world are picked at random and taken away to the infamous, aptly nicknamed {i}Violation Nation{/i} for anywhere between a few weeks to a few months."
    scene intro02 with dissolve
    "It is situated on a remote island in an undisclosed location and is supposedly the size of a capital city. Here, there are {i}no rules{/i} and the participants can do {i}whatever the fuck they want{/i}."
    "After the period is up and the experiment concluded, anyone left alive is brought back to civilization, and as a reward for their participation and suffering, a sum of USD$10 Billion is shared among the survivors."
    "They will also be pardoned and never have to face any consequences for any of their actions taken on the island."
    "How will you treat the other unwilling participants?"
    "What kind of human being are you?"
    "And most importantly... will you survive Violation Nation?"

    call title (0) from _call_title

    play music music_lovely_secrets fadein 1.0 fadeout 1.0
    scene day000 conference meeting 5 with dissolve

    label start_q0:
        call intro_choice (_("My name is "), mc_name) from _call_intro_choice
        $ mc_name = _return
        if not mc_name:
            "(I am pretty sure I have a name...)"
            jump start_q0

    "(My name is [mc_name] Goldbridge.)"
    mc "(I was a military intelligence officer and green beret in my younger days. Served 4 duties overseas. Got my discharge 10 years ago after the wars in Eastern Europe and Asia.)"
    mc "(I've recently become a Board Member for one of the largest western conglomerates on the planet. I worked my ass off to get to where I am today, and am the youngest Board Member in this company's history.)"

    label start_q1:
        call intro_choice (_("I am of age "), mc_age) from _call_intro_choice_1
        $ mc_age = _return
        if not mc_age:
            jump start_q1

    mc "(At only [mc_age] years of age.)"

    scene day000 conference meeting 3 with fast_dissolve
    mc "(Here I am presenting to the rest of the Board of Directors what I've found is the best way forward for the company in terms of divestments and future research.)"
    mc "China's economy is on a downward trend and has been for some time. All signs point to its inevitable crumbling in the very near future."
    mc "Its military now builds all its own materials and weapons, has also reached peak strength and is unlikely to show significant growth any time soon."
    scene day000 conference meeting 2 with fast_dissolve
    mc "They may be permanent World Council members, but I believe it is of the utmost importance that we turn our attention away from countries such as China, Russia, India, and start looking into resources and mines in Africa ourselves."
    scene day000 conference meeting 4 with fast_dissolve
    mc "After the recent wars, oil and gas have proven to be commodities we can live without when push comes to shove. What we need now are critical future materials like cobalt, beryllium, germanium, etc. Heavy and light rare earth elements."
    mc "I understand that they supply more than half of the world's critical raw materials at the moment, but if previous conflicts have taught us anything, we should move away from our dependence on Chinese, Russian, and Indian materials and source our own."
    scene day000 conference meeting 6 with fast_dissolve
    jim "Let me just stop you right there, [mc_name]."
    mc "(This muppet-looking fuckface is Jim Maguire. He's the new CEO of the company and has been on my ass ever since he got here.)"
    mc "(Unlike the previous incumbent CEO, this asswipe thinks he's a know-it-all and refuses to listen to sound advice. He regularly puts down the other directors and upper management. The ego of this man is through the stratosphere.)"
    mc "(I have to admit though that he's a real high-flier and has friends in powerful places. But anyone worth his salt can tell you that's not how you run a global enterprise, especially in this day and age.)"
    mc "(I usually try to respect everyone who's higher ranking than me, but for this guy I'll make an exception.) "
    scene day000 conference meeting 7 with fast_dissolve
    jim "We have a shitload of investors from China and Russia. Both also hold major influence across the world."
    jim "I refuse to upset them in any way that might jeopardize this company's standing on the global stage. This company has been one of the biggest and most prominent worldwide for many years, and I intend to keep it that way."
    scene day000 conference meeting 9 with fast_dissolve
    mc "Jim, you know I don't put forward anything that's not worth its salt. I strongly recommend you reconsi..."
    scene day000 conference meeting 10 with fast_dissolve
    jim "We can put it to a vote next week if you insist on pursuing this matter further, but I shan't hear any more of it today."
    jim "That's final. It's plain batshit crazy talk."
    scene day000 conference meeting 8 with fast_dissolve
    jim "Now let's move on to the next topic, please."

    scene black with dissolve
    pause 2
    scene day000 noahjim 1 with dissolve
    pause
    mc "Jim, you know I only want what's best for the company."
    scene day000 noahjim 2 with fast_dissolve
    mc "We shouldn't take the risk of falling behind our competitors."
    mc "It's my strong suggestion that we..."
    scene day000 noahjim 4 with fast_dissolve
    jim "[mc_name], [mc_name], [mc_name]."
    jim "I appreciate everything you've done here, and I... {i}value{/i} your contributions to our organization."
    scene day000 noahjim 3 with fast_dissolve
    jim "Look, I'll be honest. You deserve that at least, I guess."
    jim "I've no idea how you made Board Member, but I've kept you around because my predecessor was insistent on your usefulness."
    jim "Also, your military connections and intelligence background do impress me somewhat and have been handy in opening one or two doors."
    jim "Although you've been out of the service for almost a decade, I'll remind you that conducting civilian business is a whole different ball game to military business."
    scene day000 noahjim 5 with fast_dissolve
    mc "I know that, Jim. And no, you don't have to remind me."
    mc "I'm fully aware and, as you just said so yourself, I've been doing it for almost a decade now."
    scene day000 noahjim 6 with fast_dissolve
    jim "However, make no mistake, [mc_name], you're towing a fine line here."
    jim "I've told you before that in today's climate, {i}politics{/i} plays a {i}paramount role{/i} in shaping the world."
    jim "I know you abhor playing politics, but mark my words, that'll be your downfall. We can't just go around pissing off our closest economic partners."
    jim "Even if we do whittle down our resource and material trade with them slowly over time, they're not dumb, they're going to notice. The White House is going to be all over our asses, and that's a whole shitstorm I don't want to deal with."
    scene day000 noahjim 7 with fast_dissolve
    mc "(Speaking of pissing people off, asshole...)"
    jim "Alright, look, [mc_name]."
    jim "Why don't you just go back home and sleep on it? It's getting late, and I'm sure you have places to be and people to see."
    jim "Why not have a quick drink stop at the bar round the corner from your condo?"
    scene day000 noahjim 9 with fast_dissolve
    mc "I don't do that anymore, Jim. "
    mc "You know that."
    scene day000 noahjim 8 with fast_dissolve
    jim "That's good. That's good."
    jim "Wouldn't want to disappoint that pretty, little [stepdaughter_var] of yours now would we?"
    jim "Oh, I heard you're a real baller too. Seeing different women every week? Be careful, you're gonna make me jealous there, player."
    mc "With all due respect, my family and personal life are none of your business, Jim."
    jim "If you say so. [mc_name]."
    scene day000 noahjim 10 with fast_dissolve
    jim "Regardless, maybe you should try getting a good night's rest first."
    jim "Have a think about what I said, and I'm {i}positive{/i} you'll see things my way in the morning."
    scene day000 noahjim 11alternate with fast_dissolve
    mc "(The only thing I'm positive about, is that you'll still be a {i}fucking dick{/i} in the morning, Jim.)"

    scene black with dissolve
    stop music
    pause 2
    play sound sfx_ring_back
    "*ring... ring... ring...*"
    play music music_on_the_way fadein 1.0 fadeout 1.0
    scene day000 family 1 with dissolve
    pause
    unk "Hey, Daddy!"

    label start_q2:
        call intro_choice (_("My [stepdaughter_var] is "), sophie_name) from _call_intro_choice_2
        $ sophie_name = _return
        if not sophie_name:
            "(She has a name...)"
            jump start_q2

    scene day000 noahatphonefirst with fast_dissolve
    mc "How's my big girl doing?"
    scene day000 family 1 with fast_dissolve
    sophie "I'm ace. Everything's hunky-dory!"
    sophie "And Daddy, stop being cheeky!"

    label start_q3:
        call intro_choice (_("[sophie_name]'s age "), sophie_age) from _call_intro_choice_3
        $ sophie_age = _return
        if not sophie_age:
            jump start_q3

    sophie "I'm [sophie_age]."
    sophie "I'm not exactly a little girl anymore!"
    scene day000 family 2 with fast_dissolve
    mc "I know, sweetheart. But you'll always be my baby girl."
    mc "It's the end of the semester over there in England, isn't it? How'd you do? How's your Math?"
    sophie "It's \"Maths\", Daddy. Hehe."
    scene day000 home 4 with fast_dissolve
    mc "Ok, sure, sweetie. Ha."
    sophie "Made it into the top 10 for my level again. Easy-peasy. I was expecting the exams to be harder, to be honest."
    mc "That's my girl."
    mc "I'm so proud of you. I'm chuffed! "
    scene day000 family 3 with fast_dissolve
    sophie "Hehe!"
    sophie "Daddy, you sound dodgy when you use British colloquialism!"
    mc "Oi! My [stepdaughter_var] taking the piss outta me? I'm absolutely gutted!"
    sophie "Hehehe! Stop it, Daddy!"
    sophie "My lungs are aching! This is even funnier than that time I bit your hand!"
    scene day000 home 3 with fast_dissolve
    mc "Oh, I remember that. My hand hurt for weeks after!"
    mc "My dear baby girl, you're the light of my life. I miss you so much."
    mc "Any boys asked you out yet?"
    mc "What happened to that kid... what's his name... Harry that you kept talking about last time?"
    scene day000 family 4 with fast_dissolve
    sophie "Daddy, I only mentioned him once during our last conversation. I'm surprised you even remember."
    scene day000 noahatphonefirst with fast_dissolve
    mc "You'll learn in time that dads remember {i}everything{/i} when it comes to their baby girls."
    mc "{i}Especially{/i} the boys they date."
    sophie "He's just a study mate, Daddy."
    sophie "Promise you won't hurt him, Mr Army Lieutenant."
    mc "I can't guarantee anything. But for your sake, sweetie, I'll try."
    mc "By the way, it's \"lieu-tenant\". Not \"left-tenant\"."
    scene day000 family 4 with fast_dissolve
    sophie "Whatever, Yank. Hehe!"
    sophie "Anyhow, I don't need immature boys like Harry. They're daft."
    sophie "The only one I've ever fancied... is {i}you{/i} Daddy."
    mc "So you haven't smooched with a boy yet?"
    sophie "Daddy, you know my kisses are only meant for {i}you{/i}. No one else."
    scene day000 home 5 with fast_dissolve
    mc "Hey, uh... speaking of classmates, sweetheart..."
    mc "How are you getting along with the other kids? Are they still making fun of you?"
    scene day000 family 6 with fast_dissolve
    sophie "..."
    sophie "Y... yea, I suppose."
    sophie "They're still calling me a right {i}minger{/i}. Among other unflattering terms."
    mc "Sweetie."
    mc "You gotta stand up for yourself. I know it ain't easy, but you have to have the courage to save yourself. Trust me."
    scene day000 family 5 with fast_dissolve
    sophie "Daddy, you're the only one I trust to save me from everything."
    sophie "Daddy..."
    sophie "When... when can we see each other again?"
    mc "What do you mean, sweetheart?"
    mc "We're looking at each other right now, aren't we?"
    sophie "I mean..."
    sophie "We haven't seen each other proper {i}in person{/i} in {i}2 years{/i}. I only ever see and hear you on my mobile."
    sophie "I... haven't felt your arms around me in so long."
    scene day000 home 5 with fast_dissolve
    mc "..."
    mc "I'm sorry, sweetie. I know it's been a while. Work has been fucking crazy these past couple of years."
    sophie "Language, Daddy."
    mc "Oh, sorry."
    mc "But anyway, look. My company is sending me on a work trip to Europe very soon. I should be able to make a stop in London along the way."
    mc "Then I can hug you all you want, alright? "
    scene day000 family 5 with fast_dissolve
    sophie "I can't wait to be in your arms again, Daddy."
    mc "I can't wait to hold you again too, baby."
    sophie "Oh, Mum would like a word with you."
    mc "Sure, put her on."
    sophie "See you later, Daddy. I love you!"
    mc "Not if I see you first, sweetheart!I love you more!"
    scene day000 family 7 with fast_dissolve
    mc "Here, Mummy."
    unk "Thank you, dearie."
    scene day000 family 10alternate with fast_dissolve
    unk "[mc_name]?"
    mc "(It's my ex-wife.)"

    label start_q4:
        call intro_choice (_("Her name is "), piper_name) from _call_intro_choice_4
        $ piper_name = _return
        if not piper_name:
            jump start_q4

    mc "(Her name is [piper_name].)"
    mc "Hey, [piper_name]."
    piper "How've you been? You alright?"
    mc "Busy. As usual. But otherwise good."
    scene day000 family 8 with fast_dissolve
    piper "That's great."
    mc "How 'bout yourself?"
    piper "Nah, cracking. More or less."
    piper "Is it true that you'll be in Europe next month? Will you be popping by London?"
    mc "Yeah, I just told [sophie_name] actually. I'll text you the details after the call."
    piper "That'll be good. Cheers."
    scene day000 family 11alternate with fast_dissolve
    piper "[sophie_name] really misses you."
    piper "You know she didn't get to see much of you while you were still in the army touring. Then we were a normal family when you became a civilian and came home for a few years."
    piper "But things got worse again after you got your job with that company, and then the divorce..."
    mc "I know."
    piper "You know she idolises you more than anything in the world."
    scene day000 home 4 with fast_dissolve
    mc "As her [stepfather_var], I know I should be happy about that. But I'm not exactly the best role model for her. You should tell her that."
    piper "Let's not be crushing her dreams just yet, yeah?"
    mc "You still haven't told her the reason for our divorce?"
    piper "No."
    piper "And to be honest, {i}you{/i} should be the one who tells her."
    scene day000 home 6 with fast_dissolve
    mc "..."
    mc "Yeah. Maybe."
    piper "[mc_name]."
    piper "It's been a few years since we went our separate ways. I'm okay now. I've moved on. There's no point in talking about it anymore, yeah?"
    mc "Yeah."
    mc "So how's Phil? You haven't mentioned him in some time."
    mc "What's it like dating an older {i}multi-millionaire{/i}?"
    piper "He's well, but he's not important to this conversation."
    piper "How about you, [mc_name]? Are {i}you{/i} doing alright?"
    scene day000 home 4 with fast_dissolve
    mc "..."
    piper "You've always had trouble expressing your true feelings, [mc_name]. And don't blame it on your..."
    mc "Must be my military training."
    piper "Right then."
    piper "So will you be coming to Europe by yourself, or are you bringing someone?"
    piper "You seeing anyone at the moment?"
    mc "..."
    mc "You know, I always feel better after talking to you, [piper_name]."
    scene day000 family 11 with fast_dissolve
    piper "Nah, yea."
    piper "Me too, [mc_name]."
    play music music_pseudo fadein 1.0 fadeout 1.0
    mc "HHHMMMMPPHHHH...!!!"
    pause
    piper "Come again?"
    scene day000 home 8 with fast_dissolve
    piper "Uh... [mc_name]?"
    piper "You seem to have dropped your phone face down."
    scene day000 home 7 with fast_dissolve
    piper "[mc_name]? Are you there?"
    piper "What's going on??"
    play music music_dark_amd_d fadein 1.0 fadeout 1.0
    scene day001 class 1 with fade
    pause
    scene day001 class 2 with vpunch
    pause
    mc "WHAT THE FUCK?!?!"

    call title (1) from _call_title_1

    play music music_dark_amd_c fadein 1.0 fadeout 1.0
    scene day001 class 6 with dissolve
    pause
    scene day001 class 4 with fast_dissolve
    pause
    mc "(Where the fuck am I??)"
    scene day001 class 3 with fast_dissolve
    mc "(And how the hell could I let my guard down and get taken by kidnappers?! A decade of civilian life must've made me soft!)"
    scene day001 class 7 with fast_dissolve
    mc "(Hmm?)"
    scene day001 class 8 with fast_dissolve
    "\"You have been selected under this year's Hwalchag Act for the World Council's annual human experiment. Welcome to The Island.\""
    "\"Please take a moment to read the following carefully...\""
    mc "(OH MY FUCKING GOD.)"
    scene day001 class 9 with fast_dissolve
    mc "(No no no no no no...!!)"
    mc "(How can this be?! Why the fuck was I chosen?!)"
    mc "(Oh god, I'm in Violation Nation.)"
    mc "(FUCK!!)"
    scene day001 class 10 with fast_dissolve
    mc "(Alright, can't afford to panic right now. Go back to my training. Calm down and think straight.)"
    mc "(I need to survey the surroundings and determine if this is a secure location. Then decide if I should set up a temporary base here or find another fortified position.)"
    mc "(I'll need a {i}weapon{/i} or two to defend myself in case anyone I come across doesn't want to play nice. And with a $10 Billion reward pot to be split equally among any survivors at the end of this whole thing, there's bound to be many who can't be reasoned with.)"
    scene day001 class 11 with fast_dissolve
    mc "(There are about 200 countries in the world right now, and 2 random citizens from every country get drafted for this against their will. That means there must be approximately 400 other people on this abandoned island with me now.)"
    mc "(400 other souls all wanting to survive... or act out whatever repressed desires they may have without any repercussions when they return home. Anything that happens in Violation Nation stays in Violation Nation.)"
    mc "(The note didn't say how long this year's experiment will be. But historically speaking, these annual Hwalchag experiments last anywhere from several weeks to a few months.)"
    scene day001 class 12 with fast_dissolve
    mc "(No one knows the layout or anything much at all about Violation Nation. The only ones who would are past experiment survivors and the organizers themselves.) "
    mc "(But of course neither have ever been publicly forthcoming with information, and any info that's leaked is suppressed by the World Council anyway.)"
    mc "(One of my old army buddies with some inside knowledge told me that the island is the size of a capital city, and is designed more or less as such.)"
    mc "(Well, no use further speculating. It's time to survey the area and see if I can find anything that can be useful. And if I'm the only one here.)"
    scene day001 class 13 with fast_dissolve
    mc "(Huh. There's a bag here filled with water, rations, and some other items. I guess they gave every participant one of these as some sort of survival starter kit.)"
    mc "(Hmm. Looks like I'm in a run down school or college campus. I should be able to barricade this room if necessary.)"
    scene day001 class 16 with fast_dissolve
    mc "(Oh shit. Is that a person I see down there wandering around in the open? That's not a very wise move. Must be a civilian with no survival skills training at all.)"
    mc "(And it also means I'm not the only one in the area. Crap. I have to find a suitable weapon, and fast. It's not a good idea to engage anybody at the moment, better to just lay low and keep out of sight for now.)"
    mc "(They say all this is some kinda big human experiment. That means all of us participants are being watched and studied by the organizers and god knows who else.)"


    play music music_horror_game fadein 1.0 fadeout 1.0
    scene day000 control 2 with fade
    drmi "Ah, Mr Maguire."
    jim "Doctor Mi."
    drmi "Glad that the newest member of the World Council can join us for this year's Hwalchag experiment."
    scene day000 control alt2 with fast_dissolve
    jim "I wouldn't miss this for $10 Billion dollars."
    jim "I have a very {i}special{/i} interest in this year's experiment."
    drmi "I'm well aware."
    scene day000 control 3 with fast_dissolve
    drmi "The first subject you recommended to us just regained consciousness mere minutes ago."
    drmi "Although we usually prefer to select the participants at random in order to obtain more accurate data, we are more than happy to make some... {i}exceptions{/i} for some of our more generous sponsors. "
    jim "It fills my heart with warmth, pride, and childlike joy to hear that, Doctor Mi."
    scene day000 control 4 with fast_dissolve
    jim "See, [mc_name]? Told you that you'll see things my way in the morning."

    play music music_dark_amd_c fadein 1.0 fadeout 1.0
    scene day001 class 19 with fade
    pause
    scene day001 class alt20 with vpunch
    pause
    unk "Grrrnnnn...!"
    mc "Shhhh."
    unk "Mmmmphhh... hmmmpphh!!"
    mc "Stop struggling. I don't want to hurt you, but I will if you don't calm down."
    mc "Now, when I remove my hand from your mouth, don't scream, don't make a sound. Don't speak until spoken to, understand?"
    mc "Don't make any loud noises. We don't want to attract any unnecessary attention. There may be other people here who aren't going to be as nice as I am."
    scene day001 class 21 with fast_dissolve
    mc "Good."
    mc "Now, what's your name, where are you from, and how did you find me?"
    zarja "My name is Zarja. I am a teacher from Slovenia!"
    zarja "I did not know anyone was here in this school. I thought I was the only one."
    zarja "Is this... we are in Violation Nation?!"
    mc "Yeah."
    scene day001 class 22 with fast_dissolve

    zarja "{a=call:ch1_trans_1}Sranje!{/a}"
    if False:
        label ch1_trans_1:
            zarja "Shit!{fast}"
            return

    mc "Hm. You seem harmless enough."
    mc "I'm gonna let you go."
    zarja "Oh, thank you!"
    scene day001 class 23 with fast_dissolve

    zarja "{a=call:ch1_trans_2}Presneto, urezala sem se!{/a}"
    if False:
        label ch1_trans_2:
            zarja "Damn, I think I cut myself!{fast}"
            return

    mc "Now, you'd better leave quickly and quietly. And don't come back."
    scene day001 class 24 with fast_dissolve

    zarja "{a=call:ch1_trans_3}Kaj?{/a}"
    if False:
        label ch1_trans_3:
            zarja "What?{fast}"
            return

    zarja "No! I heard many bad things about this Hwalchag experiment and Violation Nation. I will not survive myself out there!"
    zarja "Please! Can I stay with you?"
    scene day001 class alt25 with fast_dissolve
    mc "No."
    zarja "But why not??"
    mc "Firstly, I function better alone."
    mc "Secondly, I don't know if I can trust you."
    zarja "But I did everything you asked, yes? I even told you my name."
    zarja "You have not told me your name. "
    mc "..."
    mc "Call me Harry."
    scene day001 class 26 with fast_dissolve
    zarja "Harry, please!"
    zarja "I need your help! You look like a nice and capable man, please do not leave me by myself to die! Or worse!"
    zarja "We can be a team! Work together!"
    zarja "What is that English saying? Two are better than one!"
    mc "..."
    mc "Where's your survival kit?"
    scene day001 class 27 with fast_dissolve
    zarja "Sur... survival kit?"
    mc "They gave a bag with food, water and other items to every participant. You should have seen yours when you woke up. Where is it?"
    zarja "I... I did not have time to notice any bag when I woke up. I was on one of the lower floors and just wanted to get out immediately after I read the note."
    mc "Hmph."
    mc "What skills do you have?"
    zarja "I... I do not understand?"
    scene day001 class 28 with fast_dissolve
    mc "I mean what survival skills do you have?"
    mc "Do you know how to fight? Do you have any experience camping in the woods? Scavenging for food? Anything like that?"
    zarja "I... I..."
    zarja "I can speak several European languages."
    mc "Sigh."
    mc "I think you'd better just leave. I can't be looking out for 2 people, and I can't be sharing my limited rations."
    scene day001 class alt29 with fast_dissolve
    zarja "No no! Please!"
    zarja "Please, let me stay with you! I will do {i}anything{/i}!"
    mc "..."
    mc "Anything?"
    scene day001 class 30 with fast_dissolve
    zarja "..."
    zarja "Y... yes."
    zarja "I will do {i}anything{/i} you want."
    zarja "As long as we stay together and you agree to protect me."
    scene day001 class decision with fast_dissolve
    mc "Hmm..."
    mc "(Anything that happens in Violation Nation stays in Violation Nation.)"

    menu:
        "Help me barricade this room"(p="[mc_name] Good +1"):
            $ day01corrupt = False
            $ noah_good += 1
            play music music_lovely_secrets fadein 1.0 fadeout 1.0
            scene day001 class choice1 1 with fast_dissolve
            mc "Alright. You may not have any useful skills in our predicament, and I may have to share my supplies with you..."
            mc "But I can't, in good conscience, leave another human being to fend for themself in what could possibly be a life and death situation."
            mc "Come help me move these tables and chairs and barricade the doors. We'll probably just stay put in this classroom until tomorrow morning."
            scene day001 class choice1 2 with fast_dissolve
            zarja "Th... thank you, Harry!"
            zarja "I do not know how to thank you enough!"
            mc "You can thank me by helping me fortify our position."
            mc "And by maybe eating and drinking a little less while we're together."
        "Give me a blowjob"(p="[mc_name] Women +1", n="[mc_name] Corrupt +1"):
            $ day01corrupt = True
            $ noah_corrupt += 1
            $ noah_women += 1
            scene day001 choice2 1 with fast_dissolve
            mc "Get down on your knees."
            zarja "..."
            zarja "A... and?"
            mc "I want you to suck my cock."
            zarja "Do... do I have a choice?"
            mc "Do you want to share my supplies, and do you want my protection or not?"
            scene day001 choice2 2 with fast_dissolve
            zarja "I have a boyfriend."
            mc "You may never see your boyfriend again without my help."
            zarja "..."
            zarja "Okay."
            play music music_close_your_eyes fadein 1.0 fadeout 1.0
            scene day001 choice2 3 with fast_dissolve
            mc "Take your top off."

            zarja "{a=call:ch1_trans_4}Preklet.{/a}"
            if False:
                label ch1_trans_4:
                    zarja "Curse you.{fast}"
                    return

            scene day001 choice2 4 with fast_dissolve

            zarja "{a=call:ch1_trans_5}O moj bog!!{/a}"
            if False:
                label ch1_trans_5:
                    zarja "Oh my god!!{fast}"
                    return

            zarja "You... you are so big! Much bigger than my boyfriend! My boyfriend's penis is the only other one I have ever seen in real life."
            scene day001 choice2 5 with fast_dissolve
            mc "You're not the first to tell me that."
            mc "Now get to work."
            scene day001 handjob 2 with fast_dissolve
            pause
            scene day001 handjob 1 with fast_dissolve
            zarja "Does this feel good for you?"
            mc "Ummmppphh..."
            mc "That's not bad."
            mc "But it's {i}not{/i} a {i}blowjob{/i}."
            scene day001 choice2 6 with fast_dissolve
            pause
            scene day001 blowjob 1 with fast_dissolve
            pause
            zarja "Grrrruuuunnnn... glurrrrrggg..."
            mc "Oh yeah. I could get used to this."
            mc "You're really beautiful, Zarja. And you're pretty good at this."
            scene day001 blowjob 2 with fast_dissolve
            zarja "Gurrgghhh..."
            zarja "You are not the first to tell me that."
            zarja "Grrrruuuunnnn... glurrrrrggg..."
            mc "Uuuunngghhh...!"
            mc "Oh fuck... I'm gonna cum in your mouth!!"
            mc "I'M CUMMING!!"
            scene day001 choice2 7 with vpunch
            mc "Take it all!! FUUUUUCCCKKK...!!"
            zarja "Gluuuurrrr... mmmppphhh..!!"
            mc "Swallow."
            scene day001 choice2 9 with fast_dissolve
            zarja "*GULP*"
            scene day001 choice2 8 with fast_dissolve
            zarja "Oh god, you are like a fountain! I could not keep all of it in my mouth. I have never eaten so much sperm before!"
            zarja "And your sperm tastes sweet, not like my boyfriend's."
            scene day001 choice2 10 with fast_dissolve
            mc "I guess I should just keep feeding you my cum then. That way you won't need so much of my rations. "
            scene day001 choice2 12 with fast_dissolve
            zarja "Mmmm."
            zarja "*gulp*"
            zarja "You know, maybe I could get used to that."

    play music music_horror_game fadein 1.0 fadeout 1.0
    if day01corrupt:
        scene day000 control 4 with fade
        jim "I knew it."
        jim "[mc_name], you perverted son of a bitch."
    else:
        scene day000 control alt1 with fade
        jim "Hmm..."
        jim "You surprise me, [mc_name]. I wasn't expecting that from you."
        jim "Fair play."

    jump chapter02
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
