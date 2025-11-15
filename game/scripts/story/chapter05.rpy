image ep05_anim_1_edit = Movie(play="/images/chapter_5/ep05_anim_1_edit.webm", start_image="/images/chapter_5/ep05_anim_1_edit.webp")

image ep05_anim_2_edit = Movie(play="/images/chapter_5/ep05_anim_2_edit.webm", start_image="/images/chapter_5/ep05_anim_2_edit.webp")

label chapter05:
    call title (5) from _call_title_5

    play music music_piano_75_min_b fadein 1.0 fadeout 1.0

    scene 1-min with fade

    pause

    mc "Morning."

    sophie "Morning, Daddy."

    zarja "Good morning, Harry. All quiet last night?"

    mc "Nothing to report."

    sophie "That's good, yeah?"

    mc "Yes, it's good."

    mc "I'll spend this morning setting up a perimeter in the woods. Hopefully, we'll be secure here for a few days."

    zarja "Yes, I hope so too. I would like to stay still if even for just a moment."

    sophie "It would be bloody great to stay off my feet for a few hours."

    mc "I promise you, as soon as we're able we'll get you some better shoes."

    sophie "I know, Daddy."

    zarja "I wish we could just sleep in bed all day. It feels like forever since I did that."

    scene 2-min with fast_dissolve

    sophie "What're you cracking on with, Zarja? I’m absolutely famished, I could go for a good brekky right about now!"

    zarja "You are not wrong either, Effy."

    mc "Uh, didn't we already talk yesterday about sleeping with your pants on?"

    sophie "Oh, it's fine, Daddy. We've got this whole house to ourselves!"

    if ep04underwear == True:

        sophie "And I know you like it, so I figured it'd be okay."

    mc "Zarja, can you give us a moment?"

    zarja "{a=call:ch5_trans_0}Naravno.{/a} I will prepare breakfast then."
    if False:
        label ch5_trans_0:
            zarja "Of course.{fast} I will prepare breakfast then."
            return

    zarja "Remember about what I said last night, yes?"

    play music music_sad_piano fadein 1.0 fadeout 1.0

    scene 4-min with fast_dissolve

    sophie "Am I in trouble for some reason?"

    mc "I wouldn't exactly call it {i}trouble{/i}, but we do need to have a {i}talk{/i}."

    sophie "What about?"

    mc "Honey, we're in a dangerous place…"

    sophie "I know, it's been mental! Like, completely insane!"

    if ep04kill == True:

        sophie "You… you killed a guy."

    if ep04NoahEkaterina == True:

        sophie "You shagged that crazy bird."

    sophie "And I was kidnapped by some mad pirate!"

    mc "Sweetie…"

    sophie "We've been sneaking around, and eating terrible food, and it's been terrifying yet kind of cool and exciting and…"

    mc "This isn't cool, or exciting. You're not reading about this on a news app, or hearing some asshole talk about it on a reality show. This is happening {i}to you{/i}."

    sophie "Daddy…"

    scene 5-min with fast_dissolve

    mc "No, no “Daddy” this time. If you don't want to be treated like a “muppet”, this is what it is."

    mc "You need to take this seriously! You have to follow my directions, you need to only eat your portions, and if I tell you to sleep with some goddamn pants on… then you sleep with your goddamn pants on!"

    mc "Because now, {i}now, it's your life on the line!{/i} If you don't shape up, you might just die here!"

    if noah_corrupt >=6:

        mc "Or something even worse might happen to you that’ll make you wish you were dead!"

    scene 6-min with fast_dissolve

    mc "Look, if… if you want to pull your weight around here, go help Zarja set up breakfast. She's good with rationing."

    mc "I'm… I’m going to sweep the perimeter."

    scene 7-min with fast_dissolve

    pause

    jump chapter05_abandoned_house_main_room

label chapter05_abandoned_house_main_room:

    play music music_horror_90_c_maj fadein 1.0 fadeout 1.0

    scene 8-min with fade

    zarja "Harry…"

    zarja "That is not what I meant about treating her like a woman."

    if noah_corrupt >=6:

        mc "How would you know? You only ever get treated like a bitch."

        mc "Now be a good bitch, and make me my breakfast."

        mc "And make sure Effy helps as well."
    else:


        mc "Fuck. I didn’t… I didn’t mean to yell at her."

        scene 9-min with fast_dissolve

        mc "…"

        zarja "It is not easy being a [stepfather_var], especially in this place."

        mc "I'm… going to sweep the perimeter. Why don't you and Effy get started on breakfast."

    scene 8 alternate-min with fast_dissolve

    mc "I'll be back in an hour. If I’m not… then assume the worst. Leave quickly and carry on without me."

    zarja "We will not leave you, Harry."

    mc "You won't be. I'll already be gone."

    jump chapter05_woods_morning

label chapter05_woods_morning:

    play music music_p_piano_75_min_abb fadein 1.0 fadeout 1.0

    scene 10-min with fade

    mc "(God dammit.)"

    mc "(What’s wrong with me?!)"

    scene 11-min with fast_dissolve

    with vpunch

    pause

    mc "(I should have handled that better!)"

    scene 12-min with fast_dissolve

    pause

    if noah_violent >=3:

        mc "Or maybe that was exactly what [sophie_name] needed to hear."

        mc "I can’t spoil her. Not {i}here{/i}."

        scene 12 alternate-min with fast_dissolve

        mc "Toughening her up is the best chance we’ll have of surviving this place."

        mc "Even if it means… turning into {i}that kind of guy again. The guy who pulls no punches, who wouldn’t hesitate to do whatever is necessary to stay alive."
    else:


        mc "I can't lose myself and become {i}that{/i} kind of guy again."

        mc "I {i}promised{/i} her, and myself."

    scene 13-min with fast_dissolve

    pause

    jump chapter05_abandoned_house_bedroom_late_morning

label chapter05_abandoned_house_bedroom_late_morning:

    play music music_heroes_instrumental fadein 1.0 fadeout 1.0

    scene 14-min with fast_dissolve

    pause

    zarja "{a=call:ch5_trans_1}Oh, moje slatko dijete.{/a}"
    if False:
        label ch5_trans_1:
            zarja "Oh, my sweet child.{fast}"
            return

    sophie "Can I have, like, a moment to myself, please?"

    zarja "Effy…"

    sophie "I know what Daddy told me. I'll come help in a second."

    zarja "That is not why I am here."

    if sophie_corrupt >=7:

        scene 15-min with fast_dissolve

        sophie "Didn't you hear me, you stupid twat!? I said I'll be there in a second!"

        zarja "I… I am sorry."
    else:


        sophie "Zarja. Please."

        sophie "I promise I'll come help. Just… please."

        sophie "Give me a minute. Go away."

    scene 16-min with fast_dissolve

    zarja "Please take however much time you need."

    scene 17-min with fast_dissolve

    sophie "(Fuckin’ hell. Who would’ve thought even in this shithole it’d be difficult to get some alone time.)"

    sophie "(Maybe it would’ve been better if I were still stuck in that gym storage room by myself.)"

    sophie "(No, that’s looney. I'm with Daddy now. There’s no other person in this entire world I’d rather have by my side than him."

    scene 18-min with fast_dissolve

    sophie "(Even if he {i}is{/i} being a gigantic arsehole!)" with vpunch

    scene 19-min with fast_dissolve

    pause

    sophie "OOOWW!"

    sophie "Stupid bed! Stupid Daddy! Stupid fucking island! ARGH!!"

    sophie "(What I wouldn't give to be back home with my phone, with my clean clothes, with my proper shoes…)"

    sophie "(And with Mum’s little {i}nightstand friend{/i} she keeps in her drawer.)"

    sophie "(Why me? Why did they choose me of all people to be in Violation Nation??)"

    scene 20-min with fast_dissolve

    sophie "(Did I do something to deserve this? Am I a bad person? Is that why?)"

    sophie "(But my school marks are good. I’m not rude to anyone, at least I don’t think so. I’ve even done some volunteering every so often. Okay, maybe just twice before, but that’s still better than most people.)"

    sophie "(Sigh. Whatever it is, I’m here now. Daddy always says to live in the present and make the best of any situation you’re given, no matter how mental it is.)"

    sophie "(About all the things Daddy has been saying… about this place… about what we must do…)"

    if sophie_violent >=2:

        sophie "(I think I might be okay with the idea of hurting someone… if they're trying to hurt me.)"
    else:


        sophie "(I don't like the idea of hurting people.)"

    if sophie_good >=5:

        sophie "(I just want to try to not get killed here, or worse. And maybe help out where I can.)"
    else:


        sophie "(But maybe I could be doing more? Is it possible to do more here without getting taken advantage of or hurt? Or worse?)"

    if sophie_corrupt >=6:

        sophie "(Daddy said I must not be afraid to do whatever is necessary in order to survive. And I think he may be right, when there’s people like that bastard Cawil here.)"
    else:


        sophie "(Daddy said I had to do whatever is necessary in order to survive. But even with people like that bastard Cawil here… I don’t think I can't do the things Daddy does.)"

    sophie "(That gross wanker! I can’t believe I let that disgusting creep and his male crony touch me! I mean, I couldn’t really do anything about it or he probably would’ve offed me on the spot.)"

    sophie "(But still… fucking hell. I’ve always wanted the first man to feel me up and touch my boobs and behind to be… to be…)"

    sophie "(Argh! Jesus, I just want off this fucking island already!)"

    sophie "(Or at least have my phone here with me.)"

    scene 22-min with fast_dissolve

    sophie "(And maybe Mum’s {i}toy{/i}. She has no clue I’ve used it a bunch of times since I found it a few months ago.)"

    sophie "(I haven’t even been able to pleasure myself since I got here. The last time I rubbed myself was probably a week ago. God knows I could use some relief right about now!)"

    scene 22alternate-min with fast_dissolve

    sophie "(Mmmm, maybe all I need is a {i}melt{/i} to help me destress from this whole bloody mess.)"

    scene ep05_anim_1_edit with fast_dissolve

    pause

    sophie "Yes… oh god, that feels soooo good…"

    scene 23-min with fast_dissolve

    sophie "Mmmm… aaaahhh…"

    scene ep05_anim_2_edit with fast_dissolve

    pause

    sophie "Oh fuck! I’m cumming! I’m cumming!"

    scene 24-min with fast_dissolve

    sophie "Uuuuuggghhh!! Ooohh, DADDY!!"

    sophie "DADDY…!!"

    scene 25-min with fast_dissolve

    pause

    sophie "(Wha… what the fuck was that?!)"

    sophie "(Did I just shout that out loud?! And was I just thinking of…?!)"

    sophie "(OH MY GOD!!)"

    if ep04NoahEkaterina == True:

        scene 25alternate-min with fast_dissolve

        sophie "(Maybe watching Daddy with that mangy bird yesterday made me feel…)"

        sophie "(It’s the first time I’ve seen anyone have sex in real life. I mean, I’ve seen videos on the internet of course, but seeing that with my own two eyes was…)"

        if sophie_corrupt >=5:

            sophie "(And it's… I suppose it’s totally normal to think what they did was kind of hot.)"

        sophie "(That really got my noggin all twisted. Why did I feel so… {i}conflicted{/i}?)"

    if day0303good == False:

        scene 25alternate-min with fast_dissolve

        sophie "(And Daddy’s cum on Zarja shirt… I don't know why but it tasted so good. I didn’t know sperm tasted like that.)"

    scene 26-min with fast_dissolve

    sophie "Bollocks. I’m probably just overthinking everything."

    sophie "I need to clear my head."

    sophie "I guess helping Zarja with brekky might help distract me from all these mad thoughts."

    scene 27-min with fast_dissolve

    pause

    zarja "..."

    jump chapter05_abandoned_house_main_room_late_morning

label chapter05_abandoned_house_main_room_late_morning:

    play music music_lake_70_maj_c fadein 1.0 fadeout 1.0

    scene 28-min with fade

    sophie "Sorry for the wait, Zarja."

    zarja "No need for apology. Come, help me with the food."

    sophie "So what’re we having for breakfast? Can we make it English?"

    zarja "English? I do not understand."

    sophie "You know. Pork, beans, toast."

    scene 29-min with fast_dissolve

    zarja "{a=call:ch5_trans_2}O Bože! Odvratno!{/a}"
    if False:
        label ch5_trans_2:
            zarja "Oh, God! Disgusting!{fast}"
            return

    sophie "Huh?"

    zarja "You would think an empire that spanned the world once and stole spices would have better food."

    sophie "Fair point, I guess. But don’t knock it till you’ve tried it! Lemme show you!"

    zarja "I’m not sure about this, Effy."

    sophie "Come on, Zarja! Trust me. Let me see what we've got…"

    zarja "Okay. I will trust you."

    scene 30-min with fast_dissolve

    zarja "Effy. There was something I wanted to ask you."

    sophie "Sure. What is it?"

    zarja "About your [stepfather_var]."

    zarja "..."

    zarja "After what just happened… how do you feel about him?"

    scene 31-min with fast_dissolve

    sophie "Wha… what do you mean “after what just happened”??"

    zarja "The way he spoke to you before he left. It was very strict."

    sophie "Oh, you mean that! Ha!"

    sophie "Uh, I mean… yeah he can be a hard arse sometimes."

    scene 32-min with fast_dissolve

    zarja "He loves you, you know."

    zarja "He has told me many times since you joined us."

    scene 33-min with fast_dissolve

    sophie "..."

    sophie "I… I know."

    zarja "And how do you feel about him?"

    zarja "At this moment, right now… I’m pissed off with that prick!"

    scene 32-min with fast_dissolve

    zarja "I understand."

    zarja "But normally?"

    scene 33-min with fast_dissolve

    sophie "He… I…"

    sophie "I love him."

    scene 32-min with fast_dissolve

    zarja "How much do you love him?"

    zarja "Honestly?"

    scene 33-min with fast_dissolve

    sophie "Honestly?"

    scene 34-min with fast_dissolve

    sophie "I love Daddy more than anything else in the whole world."

    scene black with dissolve

    pause 1.0

    jump chapter05_abandoned_house_main_room_noon

label chapter05_abandoned_house_main_room_noon:

    play music music_piano_75_min_b fadein 1.0 fadeout 1.0

    scene 35-min with fade

    pause

    zarja "Your share is here, Harry."

    zarja "It may be a little cold, but still not so bad."

    mc "Thanks, Zarja."

    mc "Did Effy help with breakfast?"

    zarja "She tried to make something called an “English Brekky”. It sounded absolutely disgusting."

    mc "It is."

    scene 36-min with fast_dissolve

    zarja "Are you now better?"

    mc "I guess. Just needed a chance to clear my head."

    mc "How is Effy?"

    zarja "You and her are very alike, you know. I can tell she is your [stepdaughter_var]."

    mc "Huh."

    zarja "And I believe she needs to speak to you."

    mc "Alright."

    mc "I just don't want a repeat of this morning."

    zarja "I think this time will not be so bad."

    mc "Maybe it’ll go better this time after I’ve had something to eat first."

    jump chapter05_abandoned_house_bedroom_noon

label chapter05_abandoned_house_bedroom_noon:

    play music music_enlia_nevermind fadein 1.0 fadeout 1.0

    scene 37-min with fade

    mc "Hey."

    sophie "Hey."

    mc "I want you to know that I… uh…"

    mc "… I didn't mean to yell at you this morning."

    sophie "You weren't wrong though."

    scene 38-min with fast_dissolve

    sophie "I know I haven't been doing this right."

    mc "It's not an easy thing to do."

    sophie "But it comes easy to you, Daddy."

    mc "I had many years of practice."

    sophie "I know. You’ve only mentioned your army career and tours of duty like a bajillion times, haha."

    mc "Yeah, but that was a long time ago."

    scene 40-min with fast_dissolve

    sophie "I know you were forced to {i}hurt{/i} a lot of people back then. {i}Kill{/i} a lot of people."

    mc "Yeah."

    mc "It was a different life."

    mc "But all that changed after {i}you{/i} came along."

    sophie "Really?"

    mc "Oh yeah."

    scene 39-min with fast_dissolve

    mc "After you were born, I requested the military to give me a desk job. That’s how I got into the intelligence division and worked a lot more behind the scenes instead of on the frontlines."

    sophie "I bet Mum was happy with that decision."

    mc "Hell yeah, she was."

    mc "But in the end, I guess it didn’t matter either way. I still buried myself in my work and didn’t have much time for you or your mother."

    sophie "So that’s why you and Mum got divorced?"

    scene 41-min with fast_dissolve

    mc "Yeah. But that was just a part of it."

    mc "My temper back then was kinda out of control too. Whether it was cause of my military background and mindset, I don’t know. But your mother and I, we had some bad fights."

    mc "But as you grew up, something changed in me. I knew I had to do better. I knew I couldn’t set a bad example for you."

    mc "Apparently, you’re the {i}only one{/i} in this whole world who’s capable of changing me or telling me what to do. Ha."

    sophie "I am?"

    mc "Yep."

    mc "When you made me promise you to never go back to being the person I was in the military, that became my biggest goal in life. To {i}never disappoint you{/i}."

    scene 42-min with fast_dissolve

    sophie "You can never disappoint me, Daddy!"

    mc "Well, almost never. Heh."

    sophie "Ha."

    scene 39-min with fast_dissolve

    mc "But the problem is, Sweetie…"

    if sophie_violent >=2:

        mc "This place is turning me into that man again."
    else:


        mc "I'm afraid this place might eventually force me to turn into that man again."

    sophie "..."

    scene 43-min with fast_dissolve

    sophie "Daddy."

    sophie "No matter what happens, whatever you do, whatever decisions you make here… I know it’ll always be in our best interests."

    sophie "No matter how good or how bad your actions are… I want you to know…"

    scene 44-min with fast_dissolve

    sophie "{i}I love you{/i}."

    sophie "And that is one thing that will {i}never, ever change{/i}."

    mc "Sweetheart..."

    scene 44alternate-min with fast_dissolve

    mc "I love you too. More than anything else in existence."

    sophie "I know this can’t be easy for you. Talking to me like this. I know you don’t like to talk about your feelings or what’s on your mind."

    mc "See? You’re the only one on this planet who can make me do such things."

    sophie "I guess so, huh? I must be special to you, haha."

    mc "You are the most special girl to me in all the whole world."

    scene 45-min with fast_dissolve

    pause

    scene 46-min with fast_dissolve

    sophie "Ahem, I… uhh…"

    mc "(Wha… what just happened? That kiss didn’t feel like one of our regular pecks!)"

    menu:
        "Ask her about it":

            $ ep05kissquestion = True

            scene 47-min with fast_dissolve

            mc "Honey…"

            sophie "Oh, uh… how was the perimeter check?"

            mc "..."

            mc "It's secure. I believe this is should be a good place for us to stay. At least for now."

            sophie "That's good! Erm…"
        "Forget about it":

            $ ep05kissquestion = False

            scene 48 alternate-min with fast_dissolve

            mc "..."

            sophie "..."

    scene 48-min with fast_dissolve

    mc "I… uh…"

    mc "I found a spot while doing the sweep. Do you want to learn how to defend yourself now?"

    sophie "Sounds smashing, Daddy. Let’s go."

    scene 49-min with fast_dissolve

    mc "Oh, I think we'll have a {i}stabbing{/i} good time."

    jump chapter05_woods_noon

label chapter05_woods_noon:

    play music music_heroes_instrumental fadein 1.0 fadeout 1.0

    scene 50-min with fade

    pause

    mc "Okay, Baby Girl. First thing we need to go over is holding the blade."

    mc "So you wanna wrap your fingers firmly around the handle of the blade while holding it. Firm, but not too firm. A little bit of flex is okay."

    mc "Makes sense so far?"

    sophie "Sir, yes, sir!"

    mc "When you stab, make sure you extend your arm all the way. And rotate at the hips, you generate more power through your hips and waist. The next part is the easy part…"

    scene 51-min with fast_dissolve

    with vpunch

    pause

    mc "Just stick 'em with the pointy end."

    sophie "Right-o, Daddy! Is it my turn?"

    mc "It is. Are you ready?"

    scene 52-min with fast_dissolve

    sophie "Deffo!"

    scene 53-min with fast_dissolve

    mc "Now remember, firm but not too tight!"

    sophie "Uh huh!"

    mc "And spin at the hips."

    sophie "I’ve got this!"

    scene 54-min with fast_dissolve

    with vpunch

    pause

    sophie "Ow!"

    mc "Sweetie, you’re not listening."

    mc "Here."

    scene 55alternate-min with fast_dissolve

    mc "First, your grip. Your strike hurt because you were gripping it too hard. So loosen your hand."

    mc "That's better. Can you feel the difference."

    sophie "I do, that does feel pretty good."

    mc "Now, when you thrust, use your waist."

    mc "You generate a lot of power with your hips. Use it. And you've got a strong core."

    scene 55-min with fast_dissolve

    sophie "Oh, uhm, thank you, Daddy."

    mc "Now, when we put this together, we get…"

    scene 56-min with fast_dissolve

    with vpunch

    pause

    mc "See that? You did it!"

    sophie "Oh! I totally get it now!"

    sophie "So, uhm, now I know how to use a knife, I guess."

    mc "That you do, but you need a lot more practice."

    scene 56 alternate-min with fast_dissolve

    sophie "Sooooo… uhh…"

    sophie "Do I get to keep the knife?"

    mc "Let’s not get ahead of ourselves, Baby."

    mc "Besides you’re shorter, so you need something that can give you added reach. That baseball bat you’ve been carrying around will do for now."

    sophie "Ah, bugger."

    mc "But I might let you hold the knife from time to time. After you’ve had more practice, of course."

    scene 57-min with fast_dissolve

    sophie "Brilliant!"

    sophie "Thank you, Daddy!"

    scene 57 alternate-min with fast_dissolve

    mc "Woah! Easy there, Sweetie!"

    mc "The knife!"

    sophie "Don't worry, I know which end is the pointy end."

    mc "Alright, I trust you."

    scene 58-min with fast_dissolve

    sophie "..."

    mc "What's the matter, Baby Girl?"

    sophie "So I’ll really have to {i}hurt{/i} people. Like {i}you{/i} do."

    sophie "And maybe even {i}kill{/i} them."

    menu:
        "Yes, we have no choice"(n="[mc_name] Violent +1"):

            $ sophie_violent +=1

            mc "In a place like this? We won’t have a choice."

            mc "Most of the time, you have to meet violence with violence if you want to survive."

            sophie "..."
        "Only as a last resort"(p="[sophie_name] Good +1"):

            $ sophie_good +=1

            mc "Only if it really comes down to it."

            mc "Like you always say, we should try our best never to resort to violence."

    if sophie_violent >=2:

        scene 59-min with fast_dissolve

        sophie "Okay, Daddy. I will do anything to stay alive."

        sophie "To stay alive {i}with you{/i}."
    else:


        scene 60-min with fast_dissolve

        sophie "I’ll… I’ll only do it if there’s absolutely no other choice."

    mc "Alright."

    mc "Anyway, you head back first, it’s dinner time and Zarja should have something ready."

    mc "I’ll keep watch out here until one of you is done and can take over."

    scene 61-min with fast_dissolve

    pause

    sophie "Cracking, I’m absolutely famished!"

    scene 62-min with fast_dissolve

    pause

    jump chapter05_abandoned_house_main_room_late_noon

label chapter05_abandoned_house_main_room_late_noon:

    play music music_lake_70_min_abb fadein 1.0 fadeout 1.0

    scene 66-min-edit with fast_dissolve

    sophie "Zarja! Whatever you got smells scrummy!"

    zarja "I found some of this… I do not know what you call it in English."

    sophie "Oh, that’s spiced ham. I remember Daddy saying before that it’s the staple of the survivalist or something like that."

    zarja "Talking of your [stepfather_var], how was your training with him?"

    if sophie_violent >=3:

        sophie "It was awesome!"

        sophie "I know how to stab people with a knife now!"

        scene 64-min with fast_dissolve

        zarja "That is… I am happy that it went well."
    else:


        sophie "It was okay. It's something I had to learn. At the very least to defend myself."

        sophie "I still don’t know if I could ever hurt people the way Daddy does."

        scene 65-min with fast_dissolve

        zarja "It’s okay, Effy. You just be yourself."

    scene 66-min-edit with fast_dissolve

    sophie "By the way, zarja, I think you opened too much nosh for us. It looks like a veritable feast compared to what we’ve been having recently!"

    zarja "I just thought maybe Harry and you deserve a reward for all your hard work and training."

    sophie "Oooohh, I’m not sure if Daddy will be too happy about this. We should be rationing the food to make it last longer."

    zarja "Now you sound just like your [stepfather_var], haha."

    sophie "Huh, I guess so!"

    sophie "That would be bad, wouldn’t it? One Harry is more than enough for the three of us! Hahaha!"

    zarja "Perhaps. Haha!"

    jump chapter05_woods_sunset

label chapter05_woods_sunset:

    play music music_p_piano_75_min_abb fadein 1.0 fadeout 1.0

    scene 65-min (1) with fade

    mc "([sophie_name] sure is growing up.)"

    mc "(This is the first time I’ve been together with her for an extended period in 2 years. I think we’ll be getting to know each other a whole lot better very soon, if not already.)"

    mc "(And our family reunion just had to be on this fucking island. Fate sure is a cruel bitch. But was it really just insurmountably bad luck that brought us here together?)"

    mc "(Anyway, I can tell she’s starting to change, both mentally and physically. I’m still not so sure her young mind is maturing fast enough to deal with all this shit right now. I hope it will very, very soon.)"

    play music music_balefire fadein 1.0 fadeout 1.0

    scene 66-min (1) with fast_dissolve

    mc "(But my [stepdaughter_var] sure is a real looker, even at her age. And what’s with the way she’s starting to kiss me now? I gotta talk to her about it soon.)"

    scene 67-min with fast_dissolve

    unk "AAAAaaarggghhh!!" with vpunch

    mc "What the fuck?!"

    scene 68-min with fast_dissolve

    pause

    scene 69-min with fast_dissolve
    pause

    mc "(This guy was obviously sneaking up on me… and someone just stabbed him to death!)"

    scene 70-min with fast_dissolve

    pause

    scene 71-min with fast_dissolve

    pause

    scene 72-min with fast_dissolve

    pause

    mc "(I've been letting my emotions get the better of me. {i}Again{/i}.)"

    mc "(I was caught off guard and almost paid the price for it.)"

    mc "(I don’t know who the fuck that was, but it looked like some kid, and for whatever reason he may have just saved my ass.)"

    scene 73-min with fast_dissolve

    sophie "Daddy! Are you alright?!"

    zarja "We heard a scream!"

    sophie "What happened??"

    scene 74-min with fast_dissolve

    mc "I’m…"

    mc "I’m not entirely sure."

    jump chapter06
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
