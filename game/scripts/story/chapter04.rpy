image ep04_eleksidevaginal = Movie(play="/images/chapter_4/4-Elektra_Base/eleksidevaginal_2x_2560x1440_amq-13.webm", start_image="/images/chapter_4/4-Elektra_Base/eleksidevaginal_2x_2560x1440_amq-13.webp")

image ep04_elektopvaginal = Movie(play="/images/chapter_4/4-Elektra_Base/elektopvaginal_2x_2560x1440_amq-13.webm", start_image="/images/chapter_4/4-Elektra_Base/elektopvaginal_2x_2560x1440_amq-13.webp")

image ep04_elekanalside = Movie(play="/images/chapter_4/4-Elektra_Base/elekanalside_2x_2560x1440_amq-13.webm", start_image="/images/chapter_4/4-Elektra_Base/elekanalside_2x_2560x1440_amq-13.webp")

image ep04_elekanalpov = Movie(play="/images/chapter_4/4-Elektra_Base/elekanalpov_2x_2560x1440_amq-13.webm", start_image="/images/chapter_4/4-Elektra_Base/elekanalpov_2x_2560x1440_amq-13.webp")

image 42-gp-standard-scale-2_00x-min:
    "42a-gp-standard-scale-2_00x-min"
    pause 0.8
    "42b-gp-standard-scale-2_00x-min"
    pause 0.8
    repeat

label chapter04:
    call title (4) from _call_title_4

    play music music_lake_70_min_b fadein 1.0 fadeout 1.0

    scene 1-gp-standard-scale-2_00x-min with fade

    zarja "{a=call:ch4_trans_0}Dobro jutro..{/a}"
    if False:
        label ch4_trans_0:
            zarja "Good morning.{fast}"
            return

    mc "Hm."

    zarja "Good morning."

    mc "Morning. Anything to report?"

    zarja "Nothing. Fortunately, it was a quiet dawn."

    mc "It wasn’t a good idea to sleep outside. But Effy refused to sleep inside the station with that dead body in there. And she didn’t want me to touch it either."

    zarja "I know. And I can understand her completely."

    mc "Something could’ve happened with us so vulnerable out in the open."

    zarja "But nothing happened."

    mc "We might not be so lucky next time."

    scene 2-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Anyhow, we need to start moving soon. This gas station isn’t a secure location, and now that it’s light out, we might attract unsavory characters even more easily."

    zarja "You make a good point. Should we wake Effy?"

    mc "…"

    mc "No. Not yet."

    zarja "I, uhm… wanted to ask you something, Harry…"

    mc "Sure."

    zarja "You said you could handle yourself, and protect us… what you do… how do you do these things…"

    mc "Things?"

    zarja "You know, ubijanje… {i}killing{/i}."

    zarja "I know a lot of men, and many think of themselves as tough. But they cannot do what you do. And they don't… {i}scare{/i} me as much as you do sometimes."

    mc "I… I’d rather not talk about that."

    mc "I worked as a businessman before coming here. My life prior to becoming a businessman was… in the military."

    mc "That’s where I learned to do these things."

    zarja "Oh. Why did you leave the military?"

    mc "The man I was when I was in the military was… he was not a good man."

    if noah_violent >= 3:
        mc "And I think I might be becoming him again."
    else:
        mc "And I hope I don’t have to become him again."

    mc "But please, don't mention it. Especially not in front of Effy."

    scene 3-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Mmmm."

    sophie "Good morning, Daddy."

    mc "(I wish to god she wasn’t here… but at the very least I {i}am{/i} happy to be with her. To protect her.)"

    mc "Good morning, sweetheart."

    sophie "Morning, Zarja."

    sophie "Did I oversleep?"

    mc "No, you woke up just in time. We’re almost done packing up."

    mc "We need to leave soon though."

    sophie "Okay, Daddy."

    scene 4-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Mmm…"

    sophie "Oh crap, I’m so sorry!"

    sophie "I forgot I was in my knickers!"

    menu:
        "I don’t mind"(n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):

            $ noah_corrupt +=1
            $ sophie_corrupt +=1
            $ ep04underwear = True

            mc "If you’re more comfortable like that, I don’t mind."

            sophie "You… you don’t?"

            mc "You might still be a kid for the most part, but you’re old enough to decide for yourself what you wanna wear to sleep."
        "Cover yourself up"(p="[mc_name] Good +1, [sophie_name] Good +1"):


            $ noah_good +=1
            $ sophie_good +=1
            $ ep04underwear = False

            mc "It’s normal to have those automatic responses happen. You’ll start to untrain those habits."

            mc "But Sweetie, while we’re here you should probably sleep with your pants on. You never know what might happen in the night, or when we might get into trouble."

            sophie "You’re right, of course."

    scene 5-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "This is a right pickle we’re in, but I’m very grateful I’m here with you, Daddy."

    mc "Me too, sweetie. Now, get some pants on and let’s go. Me and Zarja will be waiting for you outside."

    sophie "It’s “Zarja and I”. Not “Me and Zarja”."

    mc "Really, Sweetheart?"

    sophie "Just cause we’re stuck in this place doesn’t mean we shouldn’t be civilised, yank. Ha ha."

    mc "Heh."

    scene 6-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    zarja "She is adorable."

    mc "Yeah, she is."

    jump chapter03_long_road

label chapter03_long_road:

    play music music_piano_75_min_b fadein 1.0 fadeout 1.0

    scene 07-gp-standard-scale-2_00x-min with fade

    sophie "Are we theeeeeeeere yet?"

    mc "No, sweetie. What did I say about keeping your voice down?"

    sophie "I know, I know. I’m just sooooo bored! If only I had my phone."

    sophie "Bugger, my feet hurt. Those buffons just had to kidnap me while I was wearing the worst shoes."

    zarja "We will find you some shoes. Your [stepfather_var] found the most perfect store before."

    mc "When we get to the next town, we’ll see what we can do."

    sophie "Argh, what I’d give for a nice, clean bath right now."

    sophie "Any idea how much further?"

    mc "I'm not sure, Sweetheart. I'd guess soon though, judging by the distance and landscape."

    sophie "How can you tell?"

    mc "This road looks, formerly, well traveled, and there was a speed limit change sign a little ways back. Usually slowing down means some sign of civilization."

    mc "Looking around, I'd guess it was a small town or settlement. Small settlement means there’s likely to be less people."

    zarja "That is good, no?"

    mc "Very good. It will give us some time to plan. Hopefully there will be some supplies as well."

    mc "If we’re lucky, we’ll be able to stay for a while."

    sophie "And teach me how to fight?"

    if noah_violent >= 2:

        mc "Yes, Sweetie, I’ll show you how to fight. And more importantly, how to {i}win{/i}."
    else:


        mc "Yes, but only to defend yourself. And {i}survive{/i}."

    if day0303good == True:

        scene 8a-gp-standard-scale-2_00x-min with fast_dissolve

        mc "Yeah?"

        sophie "I… saw you last night."

        mc "What do you mean?"

        sophie "I saw you… kissing Zarja."

        mc "Ah, that."

        sophie "What about Mum?"

        mc "Honey, you know your mother and I are divorced. Anyway, let’s talk about this later, alright?"

        sophie "…"

        mc "Was there something else?"

        sophie "…"

        sophie "I guess… I don’t know…"

        sophie "Deep down, when I saw you and Zarja… I felt… {i}sad{/i}. Like… I… I don’t know."

        mc "If you’re not sure what you wanna say now, let’s just talk about it later. I promise you we will."

        sophie "Okay, Daddy."

    if day0303good == False:

        scene 8b-gp-standard-scale-2_00x-min with fast_dissolve

        sophie "Zarja, looks like some of last evening’s dinner got on you."

        zarja "Huh? Dinner…?"

        scene 8ba-gp-standard-scale-2_00x-min with fast_dissolve

        sophie "You missed a drop of sauce."

        zarja "Wait, that’s not…!!"

        scene 8bb-gp-standard-scale-2_00x-min with fast_dissolve

        mc "Effy… what did you just put in your mouth?!"

        sophie "What? I was still a little hungry, that’s all."

        mc "(Did my [stepdaughter_var] just swallow my…??)"

        sophie "Mmm. Whatever that was, it was kinda salty. But kind of good. I would have more if you have any!"

        zarja "Uh… not at the moment, no."

    scene 9-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Shhh. Stay quiet, girls."

    mc "I think I see something up there."

    zarja "{a=call:ch4_trans_1}U redu.{/a}"
    if False:
        label ch4_trans_1:
            zarja "Alright.{fast}"
            return

    sophie "Deffo, Daddy."

    jump chapter03_small_town

label chapter03_small_town:

    play music music_horror_game fadein 1.0 fadeout 1.0

    scene 10-gp-standard-scale-2_00x-min with fade

    pause

    mc "Hm."

    zarja "What do you see?"

    mc "Nothing. Which I don’t like."

    sophie "Why not?"

    mc "It would be wise to assume that at least someone is here."

    mc "There should be roughly 400 people in Violation Nation, and the island is supposedly the size of a city. We have to assume that those in charge spread everyone all over the island."

    mc "Which stands to reason that there are or were people here. That warehouse would be a good place to stash supplies, yet it’s strange that it still looks untouched."

    mc "Which means we’re either incredibly lucky, or..."

    scene 11-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "It’s a trap!"

    mc "Effy. Focus."

    sophie "Sorry, Daddy."

    zarja "So, what should we do?"

    mc "I think we…"

    scene 12-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    mc "Get back!"

    scene 13-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    menu:
        "Snap his neck"(n="[mc_name] Violent +1, [mc_name] Kills +1, [sophie_name] Violent +1"):
            $ noah_violent +=1
            $ noah_kills +=1
            $ sophie_violent +=1
            $ ep04kill = True

            scene 14a-gp-standard-scale-2_00x-min with fast_dissolve

            with vpunch

            pause

            sophie "EEEEPP!!"

            zarja "{a=call:ch4_trans_2}Moj Bože!{/a}"
            if False:
                label ch4_trans_2:
                    zarja "My God!{fast}"
                    return

            sophie "You killed him?!?!"
        "Render him unconscious"(p="[mc_name] Good +1, [sophie_name] Good +1"):

            $ noah_good +=1
            $ sophie_good +=1
            $ ep04kill = False

            scene 14b-gp-standard-scale-2_00x-min with fast_dissolve

            with vpunch

            pause

            sophie "Oh, god!"

            sophie "Daddy, is he…?"

            mc "Shhhh! No, he’s just unconscious."

    mc "Lower your voice! There might be more guards around."

    scene 15-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Well, I guess that answers the question if the restaurant is a trap."

    zarja "Should we leave here and keep going? We’ll be luckier in the next town maybe?"

    mc "There’s no telling how far the next establishment is. We might not have enough food or water to make it, not with the 3 of us. Unless we’re all prepared to starve and become weak."

    sophie "Then what are we going to do?"

    scene 16-gp-standard-scale-2_00x-min with fast_dissolve

    mc "We’re going to order our meal to go."

    zarja "But did you not say it is a trap?"

    mc "I did, but we know that now. Which should give us an advantage."

    scene 17-gp-standard-scale-2_00x-min with fast_dissolve

    mc "There are crates in there."

    sophie "And boxes of what looks like food!"

    mc "Keep your eyes open. Something doesn’t feel right."

    zarja "We should go then?"

    scene 17-alternate-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Just be alert."

    zarja "Uhm… Harry?"

    scene 18-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    mc "Fuck."

    jump chapter03_warehouse

label chapter03_warehouse:

    play music music_the_long_dark fadein 1.0 fadeout 1.0

    scene 19-gp-standard-scale-2_00x-min with fade

    sophie "Well, this doesn’t look like a future apocalyptic scenario at all."

    ekat "Salut! Bun venit in casa mea!"

    mc "I don’t understand what you’re saying."

    zarja "She is speaking Romanian."

    ekat "{a=call:ch4_trans_3}Un bărbat frumos și două femei frumoase!{/a} Today is a blessed day!"
    if False:
        label ch4_trans_3:
            ekat "A handsome man and two beautiful women!{fast} Today is a blessed day!"
            return

    ekat "You are American, yes? If you prefer, I will speak English then."

    ekat "You can call me Ekaterina. I am Moldovan Queen in this castle."

    mc "(Oh god, now it’s a crazy broad.)"

    ekat "I find this world simple."

    ekat "You have an urge, you look to fill it. Hungry, you find food. Thirsty, water. For the flesh… pleasure."

    ekat "Tell me, you come here. Which is it? Food? Or maybe something else…"

    mc "…"

    ekat "Strong and quiet. {i}I like.{/i}"

    scene 20-gp-standard-scale-2_00x-min with fast_dissolve

    ekat "I become… bored last few days. Let us make a deal. If you can… what’s the word…"

    ekat "{i}Satisfy{/i} my pleasures and my boredom, I will give you food. Everyone becomes happy."

    ekat "Or, you refuse… then take your chances."

    mc "Pleasures?"

    ekat "I think you, American, know what I mean."

    menu:
        "Agree"(p="[mc_name] Women +1", n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):
            $ ep04NoahEkaterina = True
            $ noah_women +=1
            $ noah_corrupt +=1
            $ sophie_corrupt +=1

            play music music_wedding_abb fadein 1.0 fadeout 1.0

            mc "I accept."

            ekat "Very good! Come, I want you first to lick me."

            scene 21-gp-standard-scale-2_00x-min with fast_dissolve

            ekat "Mmmm, yes! Now this is fun!"

            ekat "A real man who knows how to use his tongue, mmmmyyeeesss!"

            mc "*slurp*"

            ekat "Yes, mmmmm, you know {i}all{/i} the right spots!"

            ekat "Oooo, faster, yeeeesss!"

            mc "*lick slurp*"

            ekat "Ahhhhhh, you shown your tongue skills. But can you fuck me like real man?"

            scene 25a-gp-standard-scale-2_00x-min with fast_dissolve

            mc "Close your eyes, Effy."

            scene 23-gp-standard-scale-2_00x-min with fast_dissolve

            pause

            scene 22-gp-standard-scale-2_00x-min with fast_dissolve

            ekat "You are free to watch. Even young ones must learn sooner or later, no?"

            scene ep04_eleksidevaginal with fast_dissolve

            pause

            ekat "Now this is a man! You are a {i}real man!{/i} This is what I {i}needed!{/i}"

            ekat "This is… oh doamne!... what I've been missing!"

            scene ep04_elektopvaginal with fast_dissolve

            pause

            ekat "Nnngghhh, yes fuck me! Fuck me hard!"

            mc "I am {i}not{/i} doing this for your enjoyment."

            ekat "A real man does not lie! You know you enjoy… unnng… this as much as me!"

            mc "…"

            ekat "Nnnng… I need you to fuck me harder!"

            scene ep04_elekanalside with fast_dissolve

            pause

            ekat "Mmmm, yes I can feel you, real man, getting so deep inside me!"

            ekat "Show them, all of them, how to please a woman!"

            ekat "You are here to please me!!"

            if noah_corrupt >=4:

                scene ep04_elekanalpov with fast_dissolve

                pause

                ekat "Oh god! Fuck me, fuck me, fuck meeeee!"

                mc "You don’t tell me what to do. Now shut the fuck up, bitch!"

                ekat "Mmmmm, whatever you say!"

                mc "Now it’s time for me to claim you as mine, tramp."

                mc "I’m going to fill you up with my cum, because you are mine."

                ekat "Yes, I am your dog… uuuuuhhhhnnn… fill me!! Fill me now!"
            else:


                scene ep04_elekanalpov with fast_dissolve

                pause

                mc "I’m only doing this for them."

                ekat "The girls who follow you over there? To please them? To show them your love?! Mmmnnnnn!"

                ekat "If you love them like this, they will never leave you!"

                ekat "Mmmmffuck! I am close! Keep pleeeasing mee!"

                mc "I said shut your mouth, bitch!"

            mc "I… fuck! I’m going to cum!"

            ekat "Yesss! I am going to cum too!"

            ekat "UUUUNNNGGGHHH!!" with vpunch

            scene 24a-gp-standard-scale-2_00x-min with fast_dissolve

            pause

            scene 23a-gp-standard-scale-2_00x-min with fast_dissolve

            pause

            sophie "..."

            scene 24b-gp-standard-scale-2_00x-min with fast_dissolve

            ekat "Wow… {a=call:ch4_trans_4}uimitor.{/a}"
            if False:
                label ch4_trans_4:
                    ekat "Wow… amazing.{fast}"
                    return

            mc "We have a deal. Give us the food you promised."

            ekat "Oh… no {a=call:ch4_trans_5}îmbrățișare după sex?{/a} Straight to business?"
            if False:
                label ch4_trans_5:
                    ekat "Oh… no post sex cuddling?{fast} Straight to business?"
                    return

            ekat "You did well. You will get food."

            scene 26-gp-standard-scale-2_00x-min with fast_dissolve

            pause

            ekat "But… do you want {i}more{/i}?"
        "Refuse"(p="[mc_name] Good +1, [sophie_name] Good +1"):

            $ ep04NoahEkaterina = False
            $ noah_good +=1
            $ sophie_good +=1

            mc "No. We’ll get more supplies another way."

            ekat "You refuse me!?"

            mc "I do."

            ekat "Ha! I am impressed. It takes real man to say that to a Queen."

            ekat "{i}I love it!{/i} You will have some food for impressing me. But only a small number."

            ekat "Hmm… but are you interested in another offer?"

    mc "What do you mean?"

    ekat "You will get your food. But I can give more of it."

    mc "Go on."

    scene 24c-gp-standard-scale-2_00x-min with fast_dissolve

    ekat "If those two {a=call:ch4_trans_6}femei frumoase{/a} kiss, I will give you a little extra."
    if False:
        label ch4_trans_6:
            ekat "If those two beautiful girls{fast} kiss, I will give you a little extra."
            return

    sophie "What??"

    mc "You’re insane."

    ekat "These are my terms."

    menu:
        "No, I won’t let them"(p="[mc_name] Good +1"):
            $ ep04kiss = False
            $ noah_good +=1

            mc "No, absolutely not."

            ekat "You are stubborn too."

            ekat "Fine. It is no loss to me."
        "They will choose"(n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):

            $ ep04kiss = True
            $ noah_corrupt +=1
            $ sophie_corrupt +=1

            scene 25a-gp-standard-scale-2_00x-min with fast_dissolve

            mc "Effy, Zarja… I’ll leave it up to you to decide. A kiss between you two for more food, or no."

            scene 24c-gp-standard-scale-2_00x-min with fast_dissolve

            zarja "If you think it is a good idea, Harry."

            sophie "Will it help, Daddy?"

            mc "…"

            mc "It will."

            sophie "Then I’ll do it."

            scene 25b-gp-standard-scale-2_00x-min with fast_dissolve

            with vpunch

            pause

            mc "(Wow.)"

            mc "(That’s kinda turning me on.)"

            ekat "{a=call:ch4_trans_7}Necrezut.{/a}"
            if False:
                label ch4_trans_7:
                    ekat "Unbelievable.{fast}"
                    return

            ekat "You have earned extra food!"

    play music music_dark_amd_b fadein 1.0 fadeout 1.0

    scene 25a-gp-standard-scale-2_00x-min with fast_dissolve

    ekat "You know, I would have use for man like you. To… what is the word… {i}entertain{/i} me."

    ekat "You and your beautiful girls are welcome to stay, if you so choose."

    mc "No."

    ekat "Hahahaha! “No”? Simple elegance from real man. {i}It is wonderful!{/i}"

    scene 24c-gp-standard-scale-2_00x-min with fast_dissolve

    ekat "Well, what about this one? Not the young one, but the woman traveling with you."

    ekat "She seems delightful. Would you be willing to part with her?"

    menu:
        "She’s a part of us"(p="[mc_name] Good +1, [sophie_name] Good +1"):
            $ ep04ZarjaRomance = True
            $ noah_good +=1
            $ sophie_good +=1

            mc "She’s free to do as she wishes…"

            scene 27a-gp-standard-scale-2_00x-min with fast_dissolve

            zarja "I will not separate from Harry on my life."

            mc "You heard her. She’s a part of our group and always will be."

            zarja "Thank you, Harry."
        "She’s mine alone"(n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):

            $ ep04ZarjaRomance = False
            $ noah_corrupt +=1
            $ sophie_corrupt +=1

            scene ekat_base_choice-render-gp-standard-scale-2_00x-min with fast_dissolve

            mc "No. She’s mine."

            mc "And mine alone."

            scene 27b-gp-standard-scale-2_00x-min with fast_dissolve

            zarja "Yes, I am Harry’s woman. He will do what he wants with me."

            ekat "Such a waste."

    scene 28-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    scene 21q42-standard-scale-2_00x-gp with fast_dissolve

    ekat "I hope we meet again here in Violation Nation, dear."

    mc "I wouldn’t count on it."

    mc "Let’s go."

    ekat "{a=call:ch4_trans_8}La revedere,{/a} real man."
    if False:
        label ch4_trans_8:
            ekat "Goodbye,{fast} real man."
            return

    jump chapter03_monitor_room

label chapter03_monitor_room:

    scene monitor_room_1-gp-standard-scale-2_00x-min with fade

    drmi "You look unsatisfied."

    jim "I may have underestimated [mc_name]."

    drmi "I believe that prognosis may be correct in your context."

    jim "Fuck."

    jim "I’ll have to raise the stakes then, won’t I?"

    drmi "Mr Maguire, I’d like to formally request that you refrain from interfering too much."

    jim "As one of your biggest donors, I think you can afford me some {i}flexibility{/i}. Am I right?"

    drmi "…"

    drmi "Of course."

    jim "Besides, just think of everything I’m doing in the name of your science."

    drmi "As you wish, Mr Maguire."

    scene monitor_room_2-gp-standard-scale-2_00x-min with fast_dissolve

    jim "Good. Then I’ll give you the signal when to pass word to our friend."

    jim "When the time is right, let’s add a little extra {i}incentive{/i} to the game."

    jump chapter03_road

label chapter03_road:

    play music music_piano_75_min_b fadein 1.0 fadeout 1.0

    scene 34-gp-standard-scale-2_00x-min with fade

    mc "Sweetie… are you okay?"

    sophie "Yea."

    mc "Are you sure?"

    sophie "I’m fine, Daddy!"

    mc "…"

    zarja "Harry, where are we going next?"

    mc "Further down along the road. As long as we’re far away from this town."

    zarja "I agree."

    mc "Normally, there'd be some other suburban areas close to small towns like this. Although who knows what the layout of the island actually is."

    mc "Hopefully we can find an empty house or something that will draw less attention. We can regroup and start planning, instead of just reacting."

    mc "Having this food and water we just got will help."

    scene 34 alternate-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Daddy…"

    mc "Yes, Effy?"

    if ep04NoahEkaterina == False:

        sophie "How did you know saying “no” to that mental woman was going to work?"

        mc "I didn’t."

        mc "(I just couldn’t bring myself to do it in front of my baby girl. What in the world would she think if she saw me doing such things?)"

        sophie "What would we have done if she hadn’t given us food?"

        mc "I don’t know. But I've no doubt we would have figured something out."

    if ep04NoahEkaterina == True:

        sophie "Why… why did you agree to do that with that mental case??"

        mc "I had to get food for you and Zarja."

        sophie "Couldn't you have done literally {i}anything else?{/i}"

        mc "I don’t know, Sweetie. I had to make a decision right there and then, and I figured that was the best one."

        sophie "Well, I didn’t much like it."

        mc "I wish you wouldn’t have seen that."

        sophie "It’s not that I saw it! It’s just that… you did it with that mangy bird, Daddy."

        sophie "I’m mad it was her instead of…"

        mc "Mom?"

        sophie "Uh, yea… Mum."

        mc "Have you… are you a… uh… how do I say this…"

        sophie "I’m a… {i}virgin{/i}, Daddy. Yea."

        mc "Okay, then have you seen people {i}getting it on{/i} in real life before? On the internet doesn’t count."

        sophie "…"

        mc "Maybe let’s continue this conversation sometime later, okay, Sweetie?"

        sophie "Okay, Daddy."

    scene 32-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Hey, look there. Do you both see that?"

    zarja "No?"

    sophie "I don’t see anything, Daddy."

    mc "Perfect. Then we’ll set up in there."

    scene 33-gp-standard-scale-2_00x-min with fast_dissolve

    zarja "Oh."

    sophie "This looks promising!"

    jump chapter03_abandoned_house

label chapter03_abandoned_house:

    play music music_heroes_instrumental fadein 1.0 fadeout 1.0

    scene 34a-gp-standard-scale-2_00x-min with fade

    mc "By my count, we should be good on the rations and water front for a little bit."

    if ep04ZarjaRomance == True:

        mc "And the extra we got definitely helps."

    zarja "That’s good news, Harry."

    mc "All that’s left is to secure the perimeter. It’ll be dark soon, I’ll do a quick sweep, and another tomorrow morning when the sun is up."

    mc "However, at first glance this place seems to be well hidden, and somewhat defensible. Most importantly, it seems to be far away from anything else."

    sophie "Cracking."

    mc "I hope it is."

    sophie "There’s a couple of rooms in this house, do we each get one, Daddy?"

    mc "It’s probably not wise to split up."

    sophie "Ah, good point."

    scene 34b-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Speaking of which, let’s check out the rooms and see which one would be best for all of us."

    scene 37-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "At least I can’t believe we get to sleep in a proper bed tonight! Thank god!"

    mc "We can take turns using the bed to sleep, two at a time. Remember, we all must take shifts on watch too."

    sophie "Right."

    sophie "Do you think we have to worry about that here though? We seem to be in the middle of nowhere."

    mc "Always better to be safe than sorry."

    sophie "I remember you telling me that when I was a kid."

    mc "What do you mean? You’re {i}still{/i} a kid."

    scene 35-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Sod off, Daddy! I’m not a kid anymore!"

    mc "Heh."

    sophie "Oh, so are you going to teach me how to fight?"

    menu:
        "Only to protect yourself"(p="[mc_name] Good +1, [sophie_name] Good +1"):
            $ ep04NoahSophieprotect = True
            $ noah_good +=1
            $ sophie_good +=1

            mc "Only as a way to protect yourself while you’re here."

            scene 36b-gp-standard-scale-2_00x-min with fast_dissolve

            sophie "Isn’t that why I have you Daddy?"

            mc "Yes, Effy. But… Just in case."

            sophie "Sure thing, Daddy."
        "Anything for you to survive"(n="[mc_name] Violent +1, [sophie_name] Violent +1"):

            $ ep04NoahSophieprotect = False
            $ noah_violent +=1
            $ sophie_violent +=1

            mc "Yes. You need to be ready for anything if you want to survive."

            scene 36a-gp-standard-scale-2_00x-min with fast_dissolve

            sophie "Anything?"

            mc "Yes, Baby Girl. That includes using melee and close combat weapons."

            sophie "Alright, Daddy."

    sophie "Are there guns here in Violation Nation?"

    mc "Firearms? I don’t know."

    sophie "Will you teach me how to use them if we do find some?"

    mc "Maybe. We’ll see."

    scene 37-gp-standard-scale-2_00x-min with fast_dissolve

    mc "I’ll take the first watch. Zarja, you take second."

    zarja "Of course, Harry."

    sophie "What about me?"

    mc "I can do third watch and cover for you tonight, Sweetheart."

    scene 36a-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Daddy, I told you I’m not a kid anymore. I can do it."

    mc "You need more rest, Sweetie. It’s been a tough few days for you."

    sophie "I’m not some muppet who can’t pull her share of weight around. But I guess that’s all I’ll ever be here if you keep treating me like that!"

    scene 38-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "I’m going to kip down! G’night!"

    mc "…"

    zarja "Harry, step outside with me for a moment please."

    scene 39-gp-standard-scale-2_00x-min with fast_dissolve

    zarja "Your [stepdaughter_var], she is at the age of not being a child and not yet being a woman."

    zarja "I have seen this many, many times with all my students."

    mc "I suppose."

    zarja "She wants to help and be useful. You must learn to treat her as one of us. She is a part of this. You must accept that."

    mc "I guess. Thanks, Zarja."

    zarja "And she is getting very curious about things like what’s right and what’s wrong."

    zarja "Life, relationships and sex. You must guide her through these as well."

    menu:
        "Pack it in for today":
            $ ep04NoahZarjasex = False

            mc "You should rest up too."

            mc "I’ll wake you up later for your watch."

            scene 40a-gp-standard-scale-2_00x-min with fast_dissolve

            zarja "Okay, Harry… good night."

            mc "Good night, Zarja."

            scene 40 choice render-gp-standard-scale-2_00x-min with fast_dissolve

            pause
        "I want to have some fun"(n="[sophie_name] Corrupt +1"):

            $ ep04NoahZarjasex = True
            $ sophie_corrupt +=1

            mc "Speaking of sex…"

            mc "Now that Effy is in bed, we can have some fun."

            zarja "You are not easily satisfied, no?"

            mc "You’re goddamn right. Now strip."

            play music music_wedding_b fadein 1.0 fadeout 1.0

            scene 41-gp-standard-scale-2_00x-min with fast_dissolve

            pause

            zarja "Yes, Harry."

            scene 43-gp-standard-scale-2_00x-min with fast_dissolve

            zarja "Harry… can you please not cum in my pussy this time?"

            if noah_corrupt >= 4:

                mc "I’ll do as I fucking please."
            else:


                mc "I’ll think about it."

            scene 42-gp-standard-scale-2_00x-min with fast_dissolve

            mc "God Zarja, your pussy is so tight!"

            mc "Unngh, fuck this amazing."

            zarja "Yes, Harry, I can feel you stretching me!"

            zarja "Your dick is so big, it’s filling me up!"

            mc "I want to cum on your face, get down on your knees."

            scene 44-gp-standard-scale-2_00x-min with fast_dissolve

            mc "Fuck, here it comes!"

            scene 45-gp-standard-scale-2_00x-min with fast_dissolve

            with vpunch

            mc "Uuuuunnggghhh…!!"

            scene 46-gp-standard-scale-2_00x-min with fast_dissolve

            with vpunch

            pause

            scene 47-gp-standard-scale-2_00x-min with fast_dissolve

            pause

            zarja "You’ve made a mess on my face."

            mc "I know."

            if day0303good == False:

                mc "Make sure to clean yourself up well this time. I don’t need a repeat of what happened with Effy this morning."

            scene 48-gp-standard-scale-2_00x with fast_dissolve

            pause

            sophie "…"

    scene 49-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    jump chapter05
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
