image ep02 class bj 1 = Movie(play="/videos/ep02 class bj 1.webm", start_image="/videos/ep02 class bj 1.webp")
image ep02 class bj 2 = Movie(play="/videos/ep02 class bj 2.webm", start_image="/videos/ep02 class bj 2.webp")
image ep02 class bj 3 = Movie(play="/videos/ep02 class bj 3.webm", start_image="/videos/ep02 class bj 3.webp")
image ep02 class doggy 1 = Movie(play="/videos/ep02 class doggy 1.webm", start_image="/videos/ep02 class doggy 1.webp")
image ep02 class doggy 2 = Movie(play="/videos/ep02 class doggy 2.webm", start_image="/videos/ep02 class doggy 2.webp")
image ep02 class doggy 3 = Movie(play="/videos/ep02 class doggy 3.webm", start_image="/videos/ep02 class doggy 3.webp")
image ep02 class doggy 4 = Movie(play="/videos/ep02 class doggy 4.webm", start_image="/videos/ep02 class doggy 4.webp")
image ep02 nightsex 1 = Movie(play="/videos/ep02 nightsex 1.webm", start_image="/videos/ep02 nightsex 1.webp")
image ep02 nightsex 2 = Movie(play="/videos/ep02 nightsex 2.webm", start_image="/videos/ep02 nightsex 2.webp")

label chapter02:
    play music music_dark_amd_c fadein 1.0 fadeout 1.0

    scene ep02 bg kitchenscene 1 with dissolve
    pause
    scene ep02 bg kitchenscene 2 with fast_dissolve
    pause
    play sound sfx_footsteps
    scene ep02 bg kitchenscene 3 with fast_dissolve
    "*footsteps*"
    play sound sfx_creaky_door
    scene ep02 bg kitchenscene 4 with fast_dissolve
    pause
    play sound sfx_creaky_door
    scene ep02 bg kitchenscene 5 with fast_dissolve
    pause

    menu:
        "Take him out"(n="[mc_name] Violent +1, [mc_name] Kills +1"):
            $ noah_violent += 1
            $ noah_kills += 1
            $ day0102good = False
            play sound sfx_knife_slit
            scene ep02 bg kitchenkill with vpunch
            unk "Mmmmmppphhhh...!!"
        "Let him live"(p="[mc_name] Good +1"):
            $ noah_good += 1
            $ day0102good = True
            scene ep02 bg kitchenspare 1 with vpunch
            unk "Mmmmmppphhh?!"
            mc "Shhhhh."
            mc "Stop struggling and listen to me if you want to live."
            mc "I'm going to let you go, but you mustn't make a sound or we might attract unwanted attention. Got it?"
            unk "Mmm hhmmm mmmpphh!!"
            play sound sfx_cough
            pause 0.5
            play sound sfx_cough
            scene ep02 bg kitchenspare 2 with fast_dissolve
            pause
            play sound sfx_running
            scene ep02 bg kitchenspare 3 with fast_dissolve
            pause
            mc "(Shit. Maybe that wasn't such a good idea.)"
            mc "(He might blabber to others about this location. Intentionally or unintentionally.)"
            scene ep02 bg kitchenscene choice render with fast_dissolve
            mc "(Although I promised [sophie_name] I'd {i}never{/i} go back to being the man I was in the military... maybe I shouldn't allow myself to be too {i}soft{/i} either while I'm here.) "
            mc "(I may not be able to survive this place.)"

    play music music_lovely_secrets fadein 1.0 fadeout 1.0
    scene ep02 bg classevening 1 with fade
    pause
    scene ep02 bg classevening 2 with fast_dissolve
    zarja "You did not find the survival kit I left behind? Did you find any other food?"
    mc "No."

    zarja "{a=call:ch2_trans_0}Sranje.{/a}"
    if False:
        label ch2_trans_0:
            zarja "Shit.{fast}"
            return

    mc "I did find more bottled water. We have enough water now to last us several days, although it may be a little heavy to carry around."
    mc "But we only have rations for 2 days, seeing as to how we've got to share mine between the two of us. And even then that's only if we both eat like mice. "
    mc "We'll need to scavenge for food tomorrow."
    zarja "Is that not dangerous? Leaving this classroom, this school compound?"
    scene ep02 bg classevening 4 with fast_dissolve
    mc "If you have any other ideas of how we can get more food before we begin to starve, I'm all ears."
    scene ep02 bg classevening 5 with fast_dissolve
    zarja "..."
    zarja "Is that what the weapons are for?"
    scene ep02 bg classevening 6 with fast_dissolve
    pause

    menu:
        "Only to protect ourselves"(p="[mc_name] Good +1"):
            $ noah_good += 1
            mc "They're only so we can {i}defend{/i} ourselves, or for other basic tasks."
            mc "I have no wish to harm anyone while I'm here, if it can be helped."
            scene ep02 bg to protect 1 with fast_dissolve
            mc "I made a {i}promise{/i} to someone that I'd change from the man I used to be. Those days are behind me now."
            scene ep02 bg classevening 3 with fast_dissolve
            zarja "Was your promise made to a woman?"
            zarja "Do you have someone special back home?"
            scene ep02 bg classevening choicerender with fast_dissolve
            mc "You could say that, yeah."
            mc "But I'm no longer married, if that's what you're trying to find out from me."
        "We do what we must to survive"(n="[mc_name] Violent +1"):
            $ noah_violent += 1
            mc "They're for both defense and offense."
            scene ep02 bg classevening 3 with fast_dissolve
            zarja "Offense?"
            zarja "You mean to {i}attack{/i} others?"
            mc "Yes."
            scene ep02 bg to kill 1 with fast_dissolve
            mc "There will more likely than not be times we'll have to fight hard to secure our share of food, water, shelter, or other necessities in order for us to stay alive. "
            mc "I aim to survive at all costs. And I'm sure you do too."
            scene ep02 bg classevening 5 with fast_dissolve
            zarja "..."
            zarja "I suppose you're right."

    scene ep02 bg classevening 2 with fast_dissolve
    zarja "You sound like you have experience in fighting."
    zarja "Are you from a gang? Maybe the army or a government group? "
    mc "Let's just say I can handle myself in a scrap."
    scene ep02 bg classroomevengsex-1 with fast_dissolve
    zarja "I am lucky I chose the {i}right man{/i} to follow then."
    scene ep02 bg classevening 4 with fast_dissolve
    mc "Which reminds me, I'll need to teach you at least some basic blade combat."
    zarja "I may be a teacher, but I'll be glad to learn from you, Harry."
    mc "We'll do the lessons after dinner then."
    scene ep02 bg classevening 2 with fast_dissolve
    zarja "I'm getting hungry."
    zarja "May I eat now?"

    menu:
        "Of course, dig in"(p="[mc_name] Good +1"):
            $ noah_good += 1
            $ day0103good = True
            mc "Of course."
            mc "It's not much. But dig in."
            zarja "Thank you, Harry."
            scene ep02 bg classevening 3 with fast_dissolve
            zarja "You are really a {i}gentleman{/i}. I do not know what I would be doing without you."
            scene ep02 bg classevening 4 with fast_dissolve
            mc "That's a first. Don't think anyone's ever called me a \"gentleman\" before. Not even my ex-wife."
            zarja "I hope you do not mind me saying then..."
            scene ep02 bg classroomevengsex-1 with fast_dissolve
            zarja "Maybe she did not know what she {i}had{/i}, and what she {i}lost{/i}."
        "You know what you must do first"(n="[mc_name] Corrupt +1"):
            $ noah_corrupt += 1
            $ day0103good = False
            if not day01corrupt:
                $ noah_women += 1

            mc "So I'm giving you some of my very limited rations."
            zarja "I know. And I am very grateful."
            mc "Just how {i}grateful{/i} are you?"
            play music music_wedding_abb fadein 1.0 fadeout 1.0
            scene ep02 bg classevening 5 with fast_dissolve
            zarja "..."
            zarja "You want me to show you my gratitude."
            mc "If you want my food and water, you know what you {i}must do{/i}."
            zarja "Yes, I know."
            scene ep02 bg classroomevengsex choice render with fast_dissolve
            mc "Lie on the table."
            zarja "Lie down on the table?"
            zarja "I don't understand, but how can...?"
            mc "Just do it. Now."
            scene ep02 class sex 1 with fast_dissolve
            zarja "Oh... what is this?"
            mc "You'll see."
            scene ep02 class bj 1 with fast_dissolve
            pause
            scene ep02 class bj 2 with fast_dissolve
            pause
            mc "Oh yeah, that feels great."
            zarja "Gluuuurrrr... mmmppphhh..."
            zarja "Ai haf never done thees gefore!"
            scene ep02 class bj 3 with fast_dissolve
            pause
            zarja "Sluuuugggg... hhhhaaarrrr..."
            zarja "Are yoo cumming yat?"
            scene ep02 class sex 2 with fast_dissolve
            mc "No, I want to do something else."

            zarja "{a=call:ch2_trans_1}Kaj?{/a}"
            if False:
                label ch2_trans_1:
                    zarja "What?{fast}"
                    return

            mc "Get up and turn around."
            scene ep02 class sex 3 with fast_dissolve
            zarja "You want to have sex with me?"
            zarja "But..."
            mc "What, aren't you clean? You don't have a disease do you?"
            zarja "Of course not."
            mc "Then what's the problem?"
            zarja "Do you have a {i}condom{/i}?"
            mc "Are you serious? Do you think I have one with me here?!"
            zarja "..."
            scene ep02 class sex 4 with vpunch
            pause

            zarja "{a=call:ch2_trans_2}O moj bog!{/a}"
            if False:
                label ch2_trans_2:
                    zarja "Oh my god!{fast}"
                    return

            zarja "You are so fucking big! You are {i}stretching{/i} me!"
            scene ep02 class doggy 1 with fast_dissolve
            pause
            zarja "Aaaaaahhhh... uuuunnnngggghhh..."
            mc "Jesus, you're so fucking tight, Zarja!"
            zarja "Mmmuuuuhhh... aaaaahhhhhh..."
            mc "I need a better angle. Get next to the wall."
            scene ep02 class doggy 4 with fast_dissolve
            pause
            mc "Aaaaahhh... yeeeaaahhh..."
            zarja "Mmmuuuuhhh... aaaaahhhhhh..."
            scene ep02 class doggy 3 with fast_dissolve
            pause
            zarja "Aaaaaahhhh... uuuuunnnnhhh..."
            mc "Oh fuck! I'm gonna cum!"
            scene ep02 class doggy 4 with fast_dissolve
            zarja "Do it outside! Please!"
            mc "I'M CUMMING!! I'M GONNA CUM IN YOUR PUSSY!!"
            zarja "No! Please don't...!!"
            scene ep02 class doggy 2 with vpunch
            pause
            mc "UUUUUNNNGGGHHH!!"
            zarja "Nooooo!"
            scene ep02 class sex 5 with fast_dissolve
            zarja "I don't want to become {i}pregnant{/i}!"


    play music music_horror_game fadein 1.0 fadeout 1.0
    if day0103good:
        scene day000 control alt1 with fade
        jim "I refuse to believe [mc_name] has even an ounce of virtue in his blood."
        jim "That man {i}has{/i} to have an even {i}darker{/i} side. I swear it."
    else:
        scene day000 control 4 with fade
        jim "Keep at it, [mc_name], you degenerate."
        jim "Keep proving me right."

    scene ep02 control 1 with fast_dissolve
    jim "Tell me, Doctor Mi."
    jim "Are acts of depravity common in Violation Nation?"
    drmi "\"Violation Nation\" is a crude nickname given by the general public. We prefer to just call it \"The Island\"."
    scene day000 control alt2 with fast_dissolve
    drmi "But to answer your question... it really depends on the backgrounds of the subjects. It differs every year. For the most part though, people are generally more civil or afraid in the very beginning."
    drmi "However, as the experiment drags on, people tend to devolve into their {i}baser instincts{/i}. Usually driven by 2 factors - do whatever it takes to {i}survive{/i}; and do everything they can to {i}win{/i} a bigger share of the cash prize."
    jim "That's human nature for you."
    drmi "Indeed."
    jim "Are the participants aware that they're being watched by us?"
    drmi "Well, most of the subjects know this is an experiment. As such, they know they're being observed, however most believe only the public areas are being watched. "
    drmi "That is untrue, of course. We use the latest nano-cameras and place them in spots where no one would ever think to look."
    jim "And they cover every nook and cranny of the island? Even supposedly private places?"
    scene ep02 control 1 with fast_dissolve
    drmi "Yes, pretty much. Our scientists and doctors require as much information as possible."
    jim "Has anyone ever found these cameras?"
    drmi "Of the approximately 4,000 participants we've had over the years, there have only ever been 3 who've found our cameras. Even then, it mattered not. It's not like it would've done them any good anyhow."
    jim "I heard from the other council members that we're not the only ones who can watch the live streams?"
    drmi "You would be correct."
    drmi "We also occasionally allow some {i}family members{/i} of the participants to access the encrypted live streams, provided they receive the appropriate approval from a Council Member. "
    scene ep02 control 3 with fast_dissolve
    drmi "Speaking of which... your main subject has no immediate family members of age who can watch him. Taking into consideration the special arrangements we've made. "
    jim "I know."
    drmi "However, the other..."
    jim "Maybe it {i}is{/i} time to {i}up the ante{/i}."

    if not day0102good:
        scene day000 control 4 with fast_dissolve
        jim "That sadistic bastard's already straight up {i}killed a man{/i}. Just as I predicted he would."
        jim "I wonder what he'll do if we raise the stakes even higher?"

    scene day000 control 4 with fast_dissolve
    jim "I can't wait to see what that son of a bitch does tomorrow."

    play music music_close_your_eyes fadein 1.0 fadeout 1.0
    scene ep02 night 1 with fade
    pause
    scene ep02 night 2 with fast_dissolve
    pause
    mc "So those are the basics of how to defend and attack, both melee and with a sharp weapon."
    zarja "I understand."
    zarja "Thank you for teaching me to fight."
    scene ep02 night 3 with fast_dissolve
    zarja "This is one of the most important lessons I've ever had in my life so far."
    mc "Yeah, it is. You'll need it if you want to stay alive here."
    zarja "I know. And I want to stay alive {i}with you{/i}."
    mc "It's getting late. We'll take turns staying awake to keep watch. That way we both get at least some rest."
    mc "You sleep first, I'll take first watch. I'll wake you when it's your turn."
    zarja "Okay."
    scene ep02 night 4 with fast_dissolve
    pause
    zarja "Uh, Harry?"
    zarja "It's difficult to sleep. The floor is hard and the air is cold."
    zarja "Would you... maybe {i}accompany{/i} me? {i}Hug{/i} me while I fall asleep?"
    mc "..."
    mc "Alright. But only for a couple of minutes."
    zarja "A couple of minutes {i}in your arms{/i} is all I need."
    scene ep02 night 5 with fast_dissolve
    pause

    call title (2) from _call_title_2

    play music music_forest_summer fadein 1.0 fadeout 1.0
    scene ep02 street 1 with dissolve
    pause
    scene ep02 street 2 with vpunch
    pause
    play sound sfx_running
    scene ep02 street 3 with fast_dissolve
    pause
    scene ep02 street 4 with fast_dissolve
    pause
    scene ep02 street 5 with fast_dissolve
    zarja "*whispers*\nWhat is it?"
    mc "A woman."
    zarja "Did she see us?"
    mc "No. She's gone now."
    zarja "Why are we hiding from her? Should we not talk to her? Maybe she needs help?"
    scene ep02 street 2 with fast_dissolve
    mc "No. We don't know who she is and what her intentions are."
    zarja "But she is a woman. She can't be a danger to us... can she?"
    mc "You never know. It's always better to err on the side of caution."
    zarja "I do not understand what that means."
    mc "It's always better to be safe than sorry. Especially in a place like Violation Nation."

    scene ep02 store 1 with fade
    pause
    mc "Besides food and drinks, look for anything else that may be useful."
    mc "Lighters, flashlights, stationary, weapons..."
    zarja "I found two backpacks."
    mc "That's great. We can carry more stuff around."
    mc "Good job, Zarja."
    zarja "Thank you, Harry."
    zarja "Did you know there would be a small town here?"
    mc "No. But you usually can't go wrong following a road. Although it does leave you exposed out in the open."
    scene ep02 store 2 with fast_dissolve
    zarja "How is there still food in these places? This has been going on for years already. I would think everything has been gone a long time ago."
    mc "Rumors say they restock food and other supplies for every year's experiment for participants to find."
    mc "I mean, think about it. It wouldn't be much fun voyeuring for the big wigs if everyone just died of starvation and thirst in the first few days, would it?"
    scene ep02 store 3 with fast_dissolve
    zarja "Voi... voier... voyeuring?"
    mc "It means when people like to watch others suffering or doing sexual acts."
    zarja "Ah, they will most definitely get a lot of that."
    mc "And giving us basic weapons and making us go out and find stuff will force us to interact with the other participants for the sick entertainment of The Council."
    zarja "I heard people saying they have cameras all around this island. But no one knows how many."
    zarja "Gross fuckers."

    scene ep02 cloth 1 with fade
    pause
    zarja "Usually, I'm more excited when I go to a clothing shop."
    zarja "I'm guessing we both need to find something else to wear, and some extra clothes too."
    mc "Yeah. We need clothes that'll be comfortable and easy to move in."
    mc "You can't be running around in office wear and heels, and I can't exactly be protecting us while in a suit."
    zarja "That makes sense."
    zarja "There are new clothes in this shop. I am guessing they put them here for the participants."
    zarja "But most of them are so ugly. Maybe that's why nobody has taken them."
    mc "Let's try on some of these. There are one or two decent ones I think."

    play music music_moody fadein 1.0 fadeout 1.0
    scene ep02 cloth 2 with fast_dissolve
    pause
    scene ep02 cloth 3 with fast_dissolve
    pause
    scene ep02 cloth 4 with fast_dissolve
    mc "Uh, don't you want to use the changing rooms?"
    zarja "You are taking off your clothes right here, yes? Why can't I?"
    zarja "Also, it's too dark in the changing rooms with no electricity and no lights.."

    scene ep02 cloth 5 with fast_dissolve
    if noah_corrupt >= 1:
        zarja "Anyway, you have already {i}seen{/i} me {i}naked{/i}, and we have already done things together."
        mc "That's true."
        mc "I think I like you best when you're nude."

        zarja "Heh. {a=call:ch2_trans_3}Perverznež.{/a}"
        if False:
            label ch2_trans_3:
                zarja "Heh. Pervert.{fast}"
                return
    else:

        zarja "And for some reason, it doesn't feel weird doing such things around you, Harry."
        mc "Oh. Okay."

    scene ep02 cloth 6 with fast_dissolve
    zarja "How do I look?"
    mc "Uh, we're not here for a fashion show, we're here to..."
    zarja "I know."
    scene ep02 cloth 7 with fast_dissolve
    zarja "But please indulge me for a minute, Harry. It's not like we have anything much else to do today anyway."
    mc "Alright."
    mc "You look stunning in that."
    zarja "Thank you."
    scene ep02 cloth 9 with fast_dissolve
    zarja "And this?"
    mc "You can't seriously be thinking of walking around in..."
    zarja "I'm beginning to think you have no sense of humor at all, Harry."
    scene ep02 cloth 10 with fast_dissolve
    zarja "You haven't told me how I look in this."
    mc "Okay. You look {i}sexy{/i}."
    zarja "At least it seems you haven't lost your sense of taste."
    scene ep02 cloth 12 with fast_dissolve
    zarja "I found some jeans and t-shirts that are my size, I'll keep them in my bag. But I think I'll wear this for now."
    mc "That's not too bad. Nice."
    zarja "I'm happy it's to your liking."

    play music music_forest_summer fadein 1.0 fadeout 1.0
    scene ep02 evenstreet 1 with fade
    pause
    zarja "We are going back to the school, yes?"
    mc "Yes. We know the layout of the grounds, and we know how to fortify our classroom."
    zarja "How far do you think is this town from the school?"

    mc "By my estimates, it's about {a=call:ch2_trans_4}4 klicks.{/a}"
    if False:
        label ch2_trans_4:
            mc "By my estimates, it's about 2.5 miles.{fast}"
            return

    zarja "How big do you think is this island?"
    mc "I've heard rumors that it's about the size of Chicago. But there's no way to know for sure."
    scene ep02 evenstreet 2 with fast_dissolve
    zarja "Sorry, I don't know how big your country's Chicago is."
    mc "Ah, sorry. It's about the size of... Prague in the Czech Republic."
    zarja "I see. "
    zarja "So when we look for supplies, we will surely meet oth..."
    mc "Shhhhh!"
    play sound sfx_running
    scene ep02 evenstreet 6 with fast_dissolve
    pause
    play music music_dark_amd_c_min fadein 1.0 fadeout 1.0
    scene ep02 evenstreet 7 with vpunch
    pause
    unk "Inimesed!"
    mc "Stop where you are! Don't come any closer!"
    unk "Mis? Ma ei saa aru?"
    scene ep02 evenstreet 8 with fast_dissolve
    zarja "I think he is speaking Finnish or Estonian."
    mc "Can you translate?"
    zarja "I will try."
    scene ep02 evenstreet 9 with fast_dissolve

    zarja "{a=call:ch2_trans_5}Kdo si? Kaj bi rad?{/a}"
    if False:
        label ch2_trans_5:
            zarja "Who are you? What do you want?{fast}"
            return

    scene ep02 evenstreet 10 with fast_dissolve
    unk "Olen üksi. Mul pole toitu. Ma vajan abi. Kas ma saan sinuga liituda?"
    scene ep02 evenstreet 8 with fast_dissolve
    zarja "I think he's saying he's alone, hungry, and wants to join us."
    mc "Hmm. I don't know if him joining us is a good idea."
    zarja "Why not? We could help this poor man. He must be lonely, scared and w..."
    scene ep02 evenstreet 12 with vpunch
    unk "AAARRGGGHHH!!"

    zarja "{a=call:ch2_trans_6}Kaj za vraga?!{/a}"
    if False:
        label ch2_trans_6:
            zarja "What the hell?!{fast}"
            return

    menu:
        "Knock him out"(p="[mc_name] Good +1"):
            $ day0201good = True
            $ noah_good += 1
            scene ep02 evenstreet good 1 with vpunch
            pause
            scene ep02 evenstreet good 2 with fast_dissolve
            pause
            scene ep02 evenstreet good 3 with fast_dissolve
            pause
            play music music_forest_summer fadein 1.0 fadeout 1.0

            zarja "{a=call:ch2_trans_7}O bog!!{/a}"
            if False:
                label ch2_trans_7:
                    zarja "Oh god!!{fast}"
                    return

            zarja "Is he... is he dead?"
            mc "No. I just knocked him out. He's unconscious."
            zarja "He tried to attack us!"
            mc "Yup."
            zarja "You saved us!"
            mc "Uh huh."
            scene ep02 evenstreet good 4 with fast_dissolve
            zarja "You were right. I'm sorry I didn't listen to you. I will from now on."
            zarja "Thank you, Harry!"
            scene ep02 evenstreet good 5 with fast_dissolve
            pause
        "Kill him"(n="[mc_name] Violent +1"):
            $ noah_violent += 1
            $ day0201good = False
            scene ep02 evenstreet kill 1 with vpunch
            pause
            scene ep02 evenstreet kill 2 with fast_dissolve
            pause
            scene ep02 evenstreet kill 3 with fast_dissolve
            pause
            play music music_forest_summer fadein 1.0 fadeout 1.0

            zarja "{a=call:ch2_trans_8}O bog!!{/a}"
            if False:
                label ch2_trans_8:
                    zarja "Oh god!!{fast}"
                    return

            zarja "You... you killed him!!"
            mc "I had to. He gave me no choice."
            scene ep02 evenstreet kill 4 with fast_dissolve
            zarja "*sob sob sob*"
            zarja "I... I know."
            zarja "You were right. I'm sorry I didn't listen to you. I will from now on."

    play music music_close_your_eyes fadein 1.0 fadeout 1.0
    scene ep02 classnight 2 with fade
    pause
    zarja "I..."
    zarja "Harry, uh... I want to...um..."
    mc "What is it?"
    zarja "I... thank you for saving us today."
    zarja "For saving {i}me{/i}."
    mc "It's no big deal."
    scene ep02 classnight 3 with fast_dissolve
    zarja "But it is. To {i}me{/i}."
    zarja "No one has done anything like that for me before."
    zarja "I... I wish to thank you properly."
    zarja "I want to have {i}sex{/i} with you."

    menu:
        "We don't have to"(p="[mc_name] Good +1"):
            $ noah_good += 1
            $ day0202good = True
            scene ep02 classnight good 1 with fast_dissolve
            mc "I know you want to show your gratitude, but we don't have to if you don't really want to."
            zarja "Are... are you sure?"
            mc "Yeah, I'm sure."
            scene ep02 classnight good 2 with fast_dissolve
            zarja "Then... I would like to give you a kiss."
            zarja "Is that okay?"
            mc "..."
            mc "Alright, sure."
            scene ep02 classnight good 3 with fast_dissolve
            pause
            scene ep02 classnight good 4 with fast_dissolve
            pause
        "Fuck yeah"(n="[mc_name] Corrupt +1"):
            $ day0202good = False
            if noah_corrupt < 1:
                $ noah_women += 1
            $ noah_corrupt += 1

            scene ep02 classnight sex 1 with fast_dissolve
            mc "Glad you're finally coming around."
            zarja "What would you have me do?"
            mc "Strip and come here."
            mc "I want to suck on your tits."
            scene ep02 classnight sex 3 with fast_dissolve
            pause
            scene ep02 classnight sex 4 with fast_dissolve
            pause
            scene ep02 classnight sex 6 with fast_dissolve
            zarja "Mmmmm.... aaaaahhhhh..."
            scene ep02 classnight sex 5 with fast_dissolve
            pause
            zarja "It feels good when you do that."
            mc "You have really nice tits."
            zarja "Thank y... oooohhhh..."
            mc "Now turn around and bend over."
            scene ep02 classnight sex 2 with fast_dissolve
            pause
            scene ep02 classnight sex 7 with fast_dissolve
            zarja "You are so big!"
            zarja "Pl... please be gentle with me."
            scene ep02 nightsex 1 with fast_dissolve
            pause
            zarja "Oh god! I feel so full from your cock!"
            zarja "Uuuunnnhhhh... aaaaahhhhh..."
            mc "Holy shit, you're tight!"
            scene ep02 nightsex 2 with fast_dissolve
            pause
            zarja "Aaaaaaahhhhh... Mmmmmppphhh..."
            mc "Fuck, I'm gonna cum!"
            mc "I want to cum inside you, Zarja! I wanna shoot deep inside your pussy!"
            zarja "But... I..."
            zarja "Okay. Cum inside me."
            mc "I'M CUMMING!!"
            mc "FUUUUUUCCCCCKKKK!!"
            zarja "AAAAAAAHHHHHH!!"
            scene ep02 classnight sex 9 with fast_dissolve
            pause

    scene black with dissolve

    jump chapter03
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
