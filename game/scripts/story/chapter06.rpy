label chapter06:

    call title (6) from _call_title_6

    play music music_piano_75_min_b fadein 1.0 fadeout 1.0

    scene 1 with fade

    zarja "Are you awake, Effy?"

    sophie "Mmmm, barely. G'mornin', Zarja."

    zarja "{a=call:ch6_trans_0}Dobro jutro.{/a} It is time to begin the day."
    if False:
        label ch6_trans_0:
            zarja "Good morning.{fast} It is time to begin the day."
            return

    sophie "Please, Zarja. Five more minutes."

    sophie "I'm still tired from the training yesterday."

    zarja "No, no. Come. Before your [stepfather_var] must wake you."

    sophie "Ungh, okay."

    scene 2 with fast_dissolve

    sophie "Last thing we want is him whinging about me sleeping in."

    zarja "I do not understand this \"whinging\", but I do know that he has told you many times about sleeping with pants on."

    sophie "You're right. He would be pretty miffed about that, too. Thanks Zarja."

    if ep04underwear == True:

        sophie "But Daddy said it was kind of fine before. I don't know why he always gets his knickers in a twist about my… knickers."
    else:


        sophie "He did say he doesn't like it, but I don't know why he gets his knickers in such a twist about my… knickers."

    zarja "It is for your safety, Effy. You know this."

    sophie "Eh. How much safer is it, really? Besides, I can't sleep with those bloody things on! They itch!"

    sophie "Maybe when I get new pants it will be better."

    zarja "Hopefully soon we will be able to find you new clothes. I know what it was like. It is not pleasant to feel constrained by your clothing."

    sophie "See! You get it, Zarja. You're aces."

    zarja "Thank you, Effy. I think I like being this \"aces\"."

    zarja "Now, up. You both came home in high spirits last night. We do not want to start the day on a sour foot."

    if noah_good <=3:

        sophie "You make some good points, Zarja. Daddy's been… Well he's different here."

        zarja "What do you mean?"

        sophie "The Daddy I know… Just isn't like this. He's, I don't know, meaner here? He's ruthless honestly."

        zarja "Sometimes that is what it takes."

    elif noah_corrupt >=9:

        sophie "That's true. Especially because Daddy's had a few bad days here…"

        zarja "What do you mean, Effy?"

        sophie "Sometimes, Daddy is just how I remember him at home. But sometimes… He's just different."
    else:


        sophie "You're right. Daddy has been doing so well. I don't want to give him any reason to be mad."

    zarja "I can imagine that this… Is tough on everyone. I could not imagine having a relative here…"

    sophie "(Wow. I've never really thought about it like that…)"

    sophie "Hmmmm…"

    zarja "Is there something you want to say, {a=call:ch6_trans_1}draga moja?{/a}"
    if False:
        label ch6_trans_1:
            zarja "Is there something you want to say, my dear?{fast}"

    sophie "I… No. Everything is grand."

    zarja "It does not sound like everything is grand."

    scene 61_min_bw with fast_dissolve

    pause

    scene 2 with fast_dissolve

    pause

    sophie "..."

    sophie "No. It is."

    scene 3 with fast_dissolve

    zarja "It is okay, dear Effy. I am here to talk. Even about {i}womanly{/i} things. It can not be easy to be young and in such a dreadful place."

    if noah_corrupt <=8:

        zarja "And having spent some time with your father I… Can imagine you need someone more willing to talk to you."

    elif noah_corrupt <-4:

        zarja "I know that your father has his moments, but it can still be good to share how you are feeling with another woman."
    else:


        zarja "And having been with your father for awhile now, I can say he is a good man. But even good men are sometimes not the right person for us to talk to."

    zarja "And I will not judge. So if there is something, some {i}secret{/i} you wish to discuss."

    sophie "You're, uhm, right. I… I think I might just be a little twisted. That's all."

    zarja "It is okay, Effy. What happens here, what you tell me, it is safe."

    zarja "I would hope you know that, especially after…"

    sophie "After what?"

    zarja "I do not know how to say this, {a=call:ch6_trans_2}draga moja…{/a} but the walls here are thin."
    if False:
        label ch6_trans_2:
            zarja "I do not know how to say this, my dear{fast} but the walls here are thin."

    scene 4 with fast_dissolve

    mc "Effy?"

    sophie "(Oh thank God!)"

    sophie "Coming, Daddy!"

    scene 5_m with fast_dissolve

    sophie "We can, uhm, maybe talk later?"

    zarja "Only if you wish, Effy."

    jump chapter06_exterior_house

label chapter06_exterior_house:

    play music music_piano_75_min_b fadein 1.0 fadeout 1.0

    scene 5 alternate with fade

    pause

    scene 5 with fast_dissolve

    pause

    mc "..."

    scene 6 with fast_dissolve

    sophie "Morning, Daddy!"

    mc "Morning, sweetie. Glad to see you're wearing pants."

    mc "(That kinda sounded wrong.)"

    sophie "Erm, yep! Slept in them, just like you wanted me too!"

    mc "Are you ready to continue your training?"

    sophie "Do tigers have stripes?! Of course!"

    mc "Good. Today I'm going to show you how to patrol."

    sophie "Isn't that just walking around?"

    mc "Kind of, but there's more to it than that. You need to be stealthy, you need to keep your eyes and ears open."

    mc "You're looking for things out of place, different, things that just feel off."

    sophie "I can do that! Keep my peepers peeled for weirdness."

    mc "You've got it."

    scene 7 with fast_dissolve

    mc "You know, this house kind of reminds me of the cabin we stayed at right before you went to live with your Mom."

    sophie "Hmm. Now that you mention it. Yea."

    sophie "Except this place is shit compared to that."

    mc "That's true, and do you remember how the listing said that everything was going to be on when we got there?"

    sophie "I do! It was awful! The heater was broken, the water wouldn't turn on-"

    mc "Yeah."

    mc "(Oh fuck, that's {i}right{/i}. That was the trip when-)"

    scene 7 alternate with fast_dissolve

    sophie "You went to take a bath out in the river and I didn't know, so I went looking for you and-"

    sophie "(Oh bloody hell, that's when I caught him naked in the river!)"

    mc "..."

    sophie "I almost completely forgot about it…"

    sophie "(I don't know how, though! I remember seeing Daddy out there and…)"

    scene 8 alternate with fast_dissolve

    sophie "(I used to think about that a lot. That was the first time I had ever seen a guy's… {i}knob{/i} in real life! I was sort of far away, but I could see it looked… So big and…)"

    mc "[sophie_name]?"

    sophie "Oh, uhm, I was just, uh… Just remembering that hike we went on!"

    mc "That's right! We did that little five mile loop."

    mc "We were getting back right at sunset. And the light was coming over the trees juuuust right. It was beautiful."

    scene 8 with fast_dissolve

    sophie "(It was so romantic… being there with just Daddy and I sharing that unbelievable view meant for just the two of us while I held his big strong hand.)"

    mc "..."

    mc "I miss that."

    if noah_good <=10:

        mc "I hope we get to do something like that again soon. I miss those times."

    elif noah_good <=6:

        mc "I'll always look back on the trip fondly."
    else:


        mc "... I think we should get going. Best not to reflect too much on the good times."

    scene 8a with fast_dissolve

    sophie "Uhm... So, patrol?"

    mc "Patrol. Let's get to it."

    jump chapter06_woods_day

label chapter06_woods_day:

    scene 9 with fade

    pause

    scene 9 alternate with fast_dissolve

    sophie "(I can't believe I forgot all about that trip.)"

    sophie "(And now I can't stop thinking about it…)"

    if sophie_corrupt >=3:

        sophie "(Daddy was so nice to me, that whole time. Making sure I was taken care of and…)"

    elif sophie_corrupt >=6:

        sophie "(Daddy was so strong and brave, and gentle, and…)"

    elif sophie_corrupt >=10:

        sophie "(And if I'm honest… It was kind of sexy how he handled the whole weekend, and the river, and…)"

    scene 10 with fast_dissolve

    sophie "(Gawd! I need to stop thinking about it!)"

    sophie "(I'm supposed to be on patrol, not thinking about…)"

    scene 11a with fast_dissolve

    mc "Sweetheart, hello?"

    sophie "Uh, yea! What's cracking?"

    mc "Are you paying attention?"

    menu:
        "Lie"(n="[sophie_name] Corrupt +1"):

            $ sophie_corrupt +=1

            sophie "Uh, yeah, Daddy!"

            mc "Really? Because I said your name three times before you responded."

            sophie "... I, uh… why would I lie about that? Haha."
        "Tell the Truth"(p="[sophie_name] Good +1"):


            $ sophie_good +=1

            sophie "Sorry, Daddy. I was a little distracted."

    scene 11 with fast_dissolve

    mc "You have to pay attention when you're out here. Otherwise-"

    scene 12 with fast_dissolve

    pause

    play music music_dark_amb_90_gab_min fadein 1.0 fadeout 1.0

    scene 13 with fast_dissolve

    with vpunch

    pause

    sophie "Aaahh!"

    sophie "Daddy-"

    mc "Shhh."

    sophie "(Oooh… why does Daddy touching me here feel good??)"

    scene 14 with fast_dissolve

    pause

    sophie "*whispers* What is it?"

    mc "There's someone over there. I don't think they've noticed us yet. I'd bet they're looking for their friend."

    sophie "The wanker from last night?"

    mc "Probably. They're either partnered up like we are with Zarja, or…"

    scene 15 with fast_dissolve

    mc "They're a part of a larger group. Either way, we need to take care of it."

    sophie "Huh?"

    mc "We need to get rid of him, [sophie_name]. This is the perfect moment to practice the skills I taught you last night."

    sophie "You don't mean-"

    mc "I do. I'll be right here to make sure you're safe, but you need to deal with him."

    sophie "…Okay, Daddy. I can do it."

    mc "Good girl. Now, he's distracted. Sneak up behind him and…"

    sophie "Okay…"

    scene 16 with fast_dissolve

    pause

    sophie "(Oh god… oh god…)"

    scene 17 with fast_dissolve

    pause

    sophie "(Ohmygod… ohmygod…)"

    scene 17 alternate with fast_dissolve

    pause

    menu:
        "Kill Him"(n="[sophie_name] Violent +1"):

            $ sophie_violent +=1

            sophie "(Here goes nothing!!)"

            scene 18 alternate with fast_dissolve

            with vpunch

            play sound sfx_baseball_bat

            "*BONK*"

            sophie "Hiyah!"

            scene 18a with fast_dissolve

            unk "AAAAHH!!"
        "Knock Him Out"(p="[sophie_name] Good +1"):


            $ sophie_good +=1

            sophie "(I can't kill this guy! It wouldn't be right!)"

            sophie "Maybe I'll just try to…)"

    scene 18b with fast_dissolve

    with vpunch

    pause

    unk "{a=call:ch6_trans_3}Који курац!?{/a} "
    if False:
        label ch6_trans_3:
            unk "What the fuck!?{fast}"
            return

    scene 19 with fast_dissolve

    sophie "Uh-oh."

    play sound sfx_footsteps_on_forest_ground

    scene 19a with fast_dissolve

    pause

    scene 20 alternate with fast_dissolve

    with vpunch

    pause

    mc "Uungh!"

    sophie "DADDY!!"

    menu:
        "Kill Him"(n="[mc_name] Violent +1, [mc_name] Kills +1"):


            $ noah_violent +=1
            $ noah_kills +=1

            scene 21a with fast_dissolve

            with vpunch

            pause
        "Knock Him Out"(p="[mc_name] Good +1"):


            $ noah_good +=1

            scene 21b with fast_dissolve

            with vpunch

            pause

    scene 22 with fast_dissolve

    pause

    sophie "Daddy! Are you okay!?"

    mc "I'm fine."

    sophie "But your arm!"

    mc "It's just a small cut, mostly superficial."

    mc "I've had way worse. This is nothing."

    mc "We need to get back to the house, I'll try to dress my wound to prevent infection. Who knows if we'll ever find meds here."

    scene 22a with fast_dissolve

    mc "But I also think… it may be time we move on."

    sophie "Move on? You mean leave that house and find somewhere else?"

    mc "Yes."

    sophie "Right."

    mc "Anyway, what happened there, [sophie_name]?"

    sophie "I…"

    sophie "I hesitated. I… I couldn't do it."

    if noah_good >=8:

        mc "That happens, sometimes, with your first time. But you need to fight through that, for your own safety and protection."

    elif noah_good >=7:

        mc "It's you or them, [sophie_name]. Next time I might not be here, and if you want to survive you'll need to do something about it."

    sophie "I know, Daddy. I… I know."

    sophie "I'm sorry."

    scene 23 with fast_dissolve

    mc "It's okay, sweetie."

    mc "Let's get back before more of them show up."

    jump chapter06_interior_house_day

label chapter06_interior_house_day:

    play music music_lake_70_min_abb fadein 1.0 fadeout 1.0

    scene 24 alternate with fade

    zarja "Harry! What has happened?!"

    mc "Another person out in the woods."

    zarja "Your arm!"

    mc "It's fine. It's nothing."

    zarja "That does not look fine!"

    mc "Just a surface cut. Nothing major. I've had a lot worse."

    sophie "That's what he said to me too."

    scene 25 with fast_dissolve

    mc "I'll just put a wrap on it."

    zarja "Come, I'll help you."

    mc "Besides, we have bigger problems right now."

    scene 25a with fast_dissolve

    zarja "What can be bigger than this!?"

    mc "More of them are probably going to show up."

    zarja "Oh, no!"

    mc "Two different people within twelve hours looking around the woods for something… or {i}someone{/i}."

    scene 26 with fast_dissolve

    mc "That's no coincidence. I'm fairly certain there's more. A {i}group{/i}."

    mc "One person not coming back can be anything. But two?"

    mc "They're going to come looking in a short while. And it's more than likely they'll find this cabin."

    zarja "Then we must leave. Go away before those people get here."

    mc "That is a risk too. We don't know which direction they're coming from, or how many there'll be."

    zarja "Then what do we?"

    mc "..."

    scene 27 with fast_dissolve

    mc "I didn't want it to come to this…"

    mc "But at least here if we stay here, right now we have the advantage. We have a fortified position, and they don't know how many of us there are, and they think they'll have the jump on us."

    sophie "Are you saying we have to stand and fight?"

    mc "It's our only option now. So we gotta plan how exactly we can set up an ambush or trap."

    sophie "What's… What's the move, Daddy?"

    mc "Zarja, you hide under the bed. Keep quiet, and stay hidden."

    zarja "If you say so, Harry…"

    mc "And Effy, I want you to hide too. But keep your knife with you. Be prepared to have to defend yourself."

    scene 28_allternate with fast_dissolve

    sophie "This has all gone pear-shaped…"

    mc "Sweetie?"

    sophie "I… I don't know if I can do it."

    menu:
        "Reassure her"(p="[mc_name] Good +1, [sophie_name] Good +1"):


            $ noah_good +=1
            $ sophie_good +=1

            mc "You can, Effy. You've got this. We've been practicing, and you're ready."

            sophie "I'm not sure…"

            mc "Who's my brave girl?"

            sophie "...Me."

            mc "And who can do anything when she puts her mind to?"

            sophie "...Me."

            mc "You can do this. Trust me."

            scene 28 with fast_dissolve

            sophie "Okay. If you think I can, then I can."

            mc "That's my girl."
        "You have no choice"(n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):


            $ noah_corrupt +=1
            $ sophie_corrupt +=1

            mc "You don't have a choice, Effy. It's you or them now."

            sophie "But-"

            mc "No. No buts. You need to defend yourself."

            mc "Because this time, it won't just be a cut on the arm. It'll be your life."

            mc "Or worse."

            sophie "...Yes, Daddy."

            mc "Good girl. Always do what I tell you."

            sophie "I will, Daddy."

    scene 28a with fast_dissolve

    mc "I'll try to take out as many as I can, but in case something happens to me-"

    zarja "{a=call:ch6_trans_4}...O moj Bože.{/a} "
    if False:
        label ch6_trans_4:
            zarja "...My God.{fast}"
            return

    mc "Listen, Zarja. If something happens, I need you to make sure Effy is okay. Wait for them to leave, then run into the woods."

    zarja "..."

    mc "Tell me, Zarja. Are we clear on that?"

    zarja "... Yes, Harry."

    mc "Good."

    scene 29 with fast_dissolve

    mc "We don't know when they'll get here, but they're definitely coming. And more likely sooner rather than later."

    mc "Prepare yourselves now before they arrive. Use the bathroom, have something light to munch on. Stay near your hiding spots. I'll keep a lookout and give the signal when I see them."

    sophie "Okay, Daddy."

    zarja "Yes, Harry."

    scene 29a_alternate with fast_dissolve

    sophie "(Daddy always knows what to say to me...)"

    sophie "(And he's done so much for me and keeps doing everything he can for me. Teaches me, makes sure I'm always okay, saves me...)"

    sophie "(He's {i}everything{/i} to me.)"

    sophie "(I… I…)"

    sophie "(I {i}love{/i} him.)"

    scene 30 with fast_dissolve

    mc "(God, I would kill to have my rifle with me. This would be a cakewalk if I had it.)"

    mc "(But I'll have to make do with what I got.)"

    mc "(If we're lucky, there'll only be three or four of them.)"

    mc "(All we can do now is prepare ourselves mentally, and wait.)"

    scene black with dissolve

    pause 1.0

    jump chapter06_exterior_house_late_afternoon_1

label chapter06_exterior_house_late_afternoon_1:

    play music music_dark_amd_c_min fadein 1.0 fadeout 1.0

    play sound sfx_russian_military_car

    scene 31 alternate with fade

    pause

    play sound sfx_people_gravel

    scene 32 with fast_dissolve

    pause

    jump chapter06_interior_house_late_afternoon_1

label chapter06_interior_house_late_afternoon_1:

    scene 33 with fade

    pause

    scene 34 with fast_dissolve

    pause

    scene 35 with fast_dissolve

    pause

    scene 36 with fast_dissolve

    pause

    scene 36a with fast_dissolve

    pause

    menu:
        "Kill Him"(n="[mc_name] Violent +1, [mc_name] Kills +1"):


            $ noah_violent +=1
            $ noah_kills +=1

            scene 36b with fast_dissolve

            with vpunch

            pause
        "Knock Him Out"(p="[mc_name] Good +1"):


            $ noah_good +=1

            scene 36c with fast_dissolve

            with vpunch

            pause

            scene 36c alternate with fast_dissolve

            pause

    scene 37 with fast_dissolve

    pause

    scene 37a with fast_dissolve

    pause

    scene 37 with fast_dissolve

    unk "Found you!"

    scene 38 with fast_dissolve

    pause

    zarja "Go away, no!"

    zarja "Get your hands off me! Stop!"

    unk "That will not help you, {a=call:ch6_trans_5}cука!{/a}"
    if False:
        label ch6_trans_5:
            unk "That will not help you, bitch!{fast}"
            return

    zarja "Help! God, help!"

    unk "We found one of the girls, {a=call:ch6_trans_6}босс!{/a}"
    if False:
        label ch6_trans_6:
            unk "We found one of the girls, boss!{fast}"
            return

    scene 39 with fast_dissolve

    unk "Very good. Throw her in the truck."

    scene 40 with fast_dissolve

    unk "And find the man! He is most important!"

    scene 41 with fast_dissolve

    pause

    zarja "Harry!"

    zarja "{i}Help{/i}!"

    scene 42 with fast_dissolve

    pause


    unk "{a=call:ch6_trans_7}¿Dónde están ahora?{/a}"
    if False:
        label ch6_trans_7:
            unk "Where are you?{fast}"
            return

    scene 43 with fast_dissolve

    pause

    sophie "(I can do this… I can do this!)"

    menu:
        "Kill Her"(n="[sophie_name] Violent +1"):


            $ sophie_violent +=1
            $ ep06_sophie_kill = True

            sophie "(Come on, [sophie_name]. This is your moment!)"

            sophie "(Be a good girl, just like Daddy wants!)"

            scene 44 with fast_dissolve

            sophie "AAAaarrgghh!!" with vpunch

            scene 44a alternate with fast_dissolve

            with vpunch

            pause
        "Knock Her Out"(p="[sophie_name] Good +1"):


            $ sophie_good +=1

            sophie "(I… I can't kill her… I just can't…)"

            sophie "(But I can try and knock her out!)"

            scene 44a with fast_dissolve

            with vpunch

            pause

            sophie "Haaaa!!"

    scene 45 with fast_dissolve

    pause

    unk "We should leave! One of them is good enough for now!"

    mc "(Shit, Zarja!)"

    scene 46 with fast_dissolve

    mc "(All right! Enough {i}fucking around{/i}!)"

    menu:
        "Kill Him"(n="[mc_name] Violent +1, [mc_name] Kills +1"):


            $ noah_violent +=1
            $ noah_kills +=1
            $ sophie_violent +=1

            scene 47 alternate with fast_dissolve

            with vpunch

            pause

            scene 47 with fast_dissolve

            pause

            if noah_violent >=6:

                mc "Stomach wounds take a while to kill a person. I hope you get to experience every second of that misery, bastard!"

            elif noah_violent >=3:

                mc "You made a mistake coming here, bastard!"
            else:


                mc "You left me no other choice."
        "Knock Him Out"(p="[mc_name] Good +1, [sophie_name] Good +1"):


            $ noah_good +=1
            $ sophie_good +=1

            scene 47b with fast_dissolve

            with vpunch

            pause

            mc "(Lights out, you sonofabitch!)"

    scene 48 with fast_dissolve

    pause

    sophie "Da… Daddy…"

    mc "[sophie_name]! Are you okay!?"

    sophie "Ye… yeah."

    jump chapter06_exterior_house_late_afternoon_2

label chapter06_exterior_house_late_afternoon_2:

    play sound sfx_russian_military_car

    scene 49 with fast_dissolve

    pause

    sophie "Zarja!"

    mc "FUCK!!"

    scene 50 with fast_dissolve

    sophie "Daddy, they're getting away with Zarja!"

    mc "..."

    sophie "What should we do?!"

    menu:
        "Nothing"(n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):


            $ noah_corrupt +=1
            $ sophie_corrupt +=1

            mc "Right now, nothing."

            sophie "Nothing?! But, Dadd-"

            mc "There's nothing we can do, [sophie_name]. We don't know where they're taking her, how well armed they are, or how many of them they've got."

            sophie "..."
        "We'll rescue her"(p="[mc_name] Good +1, Sohpie Good +1"):


            $ noah_good +=1
            $ sophie_good +=1

            mc "Don't worry, [sophie_name]. We'll rescue her."

            mc "I promise."

            sophie "B… but how?"

            mc "I'll… figure something out."

            sophie "Okay. I trust you, Daddy."

    scene 50 alternate with fast_dissolve

    mc "For now, let's gather our stuff and whatever else may be of use. Then get somewhere safe."

    mc "Those in the house who aren't dead will wake up eventually. And the rest of them may regroup back at their base and come back soon with reinforcements. We need to be long gone from here before that happens."

    jump chapter06_interior_house_late_afternoon_2

label chapter06_interior_house_late_afternoon_2:

    play music music_the_long_dark fadein 1.0 fadeout 1.0

    scene 51 with fade

    pause

    unk "Uuunnggghhh."

    mc "This one's alive and conscious."

    sophie "I… I think it's the woman that I…"

    if ep06_sophie_kill == True:

        sophie "I thought I killed her but…"

        mc "You always need to make sure, [sophie_name]."
    else:


        sophie "I couldn't do it, Daddy. I couldn't kill her so I…"

        mc "It's okay."

    scene 52 with fast_dissolve
    pause

    mc "Your friends took our friend. Where did they take her?"

    unk "{a=call:ch6_trans_8}No les diré nada. Me da igual lo que digan.{/a}"
    if False:
        label ch6_trans_8:
            unk "I won't tell you anything. I don't care you say.{fast}"
            return

    sophie "Do you know what she's saying? It's not French, it's more like..."

    mc "Spanish. I only know a few words."

    mc "I think she doesn't want to tell us anything."

    mc "But you answered my question when I asked, so you do understand some English, doncha?"

    unk "..."

    scene 52 alternate with fast_dissolve

    mc "If you won't talk, I'll just slit your throat."

    unk "I don't know how to fight, but I am not {a=call:ch6_trans_9}estúpida.{/a}"
    if False:
        label ch6_trans_9:
            unk "I don't know how to fight, but I am not stupid{fast}"
            return

    unk "You kill me, you don't know where is your friend."

    mc "I'm only going to ask this once more. And if you don't tell me immediately, I will {i}make you{/i} tell me."

    unk "…"

    unk "{a=call:ch6_trans_10}No… no puedo hacerlo. Me harán daño.{/a}"
    if False:
        label ch6_trans_10:
            unk "I… I can't. They'll hurt me.{fast}"

    unk "Please…"

    if noah_corrupt >= noah_good:

        $ sophie_corrupt +=1
        $ ep06_sex = True
        $ noah_women +=1

        jump chapter06_sex_scene

    elif noah_corrupt <= noah_good:

        $ sophie_good +=1
        $ ep06_sex = False

        scene 53 with fast_dissolve

        mc "Argh. Fuck it."

        mc "(I can't do it. Especially not in front of my stepdaughter.)"

        scene 54 with fast_dissolve

        unk "{a=call:ch6_trans_11}Que??{/a}"
        if False:
            label ch6_trans_11:
                unk "What??{fast}"

        scene 55 with fast_dissolve
        pause

        sophie "..."

        scene 56 with fast_dissolve

        mc "Just go."

        mc "Leave and don't come back."

        sophie "Daddy…"

        scene 55 with fast_dissolve

        sophie "I'm not saying what you're doing is wrong. Far from it… but…"

        sophie "But Zarja?"

        scene 56 with fast_dissolve

        mc "We'll find some other way."

        mc "I hope."

        scene 57 with fast_dissolve

        unk "..."

        mc "Well, what are you waiting for? Get outta here already."

        unk "You care for your friend. You two are not like others in Violation Nation."

        mc "Lucky us."

        unk "And this girl called you… \"Daddy\"."

        mc "Why are you even still here, woman??"

        unk "I'm a mother too. I have a 6 year old daughter at home."

        unk "I cannot even think of having her here in this place."

        mc "Yeah."

        unk "..."

        unk "Our building… it is far if you have no vehicle."

        scene 58 alternate with fast_dissolve

        mc "Hm."

        mc "Why are you telling us this?"

        unk "You are different. I think… you may not be as bad as they said."

        scene 57 with fast_dissolve

        unk "I wish I had found someone like you, before I had found {i}them{/i}."

        mc "Huh. What else can you tell us?"

        unk "There are many, all have weapons."

        unk "They want {i}you{/i}."

        scene 58 alternate with fast_dissolve

        mc "Us? Specifically?"

        mc "Why?"

        unk "A negro made a deal with our leaders. He says there is a way for all to live and make money."

        unk "To me, it sounded like lies. But lies for the desperate always sound very good."

        mc "Hmm."

        unk "I can take you to them."

        sophie "You will?"

        mc "Why are you doing this? What do you get from this?"

        scene 58 with fast_dissolve

        unk "I do not have to do the bad things they tell me to do anymore."

        unk "Maybe I can be with nicer people now."

        mc "Hm. Alright."

    mc "Whatever it is, I guess I can't leave you here, and I can't let you go."

    mc "Bring me my bag."

    sophie "Yes, Daddy."

    jump chapter06_woods_night

image ep06_anim_1 = Movie(play="/images/chapter_6/ep06_anim_1.webm", start_image="/images/chapter_6/ep06_anim_1.webp")

image ep06_anim_2 = Movie(play="/images/chapter_6/ep06_anim_2.webm", start_image="/images/chapter_6/ep06_anim_2.webp")

image ep06_anim_3 = Movie(play="/images/chapter_6/ep06_anim_3.webm", start_image="/images/chapter_6/ep06_anim_3.webp")

label chapter06_sex_scene:

    mc "No?"

    mc "Fine then."

    mc "Sweetie."

    scene 59 with fast_dissolve

    sophie "Yea, Daddy?"

    mc "Go to the other rooms and check the other bodies."

    mc "Make sure everyone else is either dead or unconscious. And make sure you check properly this time."

    sophie "But, Daddy…"

    sophie "I kinda… wanna…watc…"

    mc "NOW."

    mc "Don't make me repeat myself."

    sophie "Yes, Daddy."

    scene 60 with fast_dissolve

    pause

    play music music_dark_amb_90_gab_min fadein 1.0 fadeout 1.0

    scene 61 with fast_dissolve

    with vpunch

    pause

    unk "{a=call:ch6_trans_12}Que?!{/a}"
    if False:
        label ch6_trans_12:
            unk "What?!{fast}"

    unk "{a=call:ch6_trans_13}Te lo suplico!{/a} No…!!"
    if False:
        label ch6_trans_13:
            unk "I beg you!{fast} No…!!"

    mc "I gave you a chance, and you decided not to take it."

    mc "It's your own damn fault."

    unk "I will tell you! I will tell you! Please!"

    mc "It's too late for that now, bitch."

    unk "Please! Stop! I have a 6 year old daughter at home!"

    mc "Well, good thing she's not around to see her mother get fucked then, huh?"

    scene 62 with fast_dissolve

    unk "Wait! Please!"

    unk "I didn't want to be with that group! I'm just a single mother trying to live!"

    mc "You should've thought of that before you attacked us."

    unk "I had no choice! I beg you! Please!"

    unk "I'll tell you everything! Anything!"

    mc "Good."

    scene 63 with fast_dissolve

    pause

    mc "You'll tell me what I want to know. {i}After{/i} I fuck you silly!"

    unk "Nooooo!"

    scene ep06_anim_1 with fast_dissolve

    pause

    mc "Fuck, your pussy is so tight!"

    mc "It's fucking incredible!"

    unk "Aaaarrgghhh!! Nooooo!!"

    unk "Mmmppphhh!!"

    mc "Fuck you, bitch! You're my newest little plaything!"

    scene 64 with fast_dissolve

    pause

    sophie "(Bloody… Hell…)"

    sophie "(Daddy… he's being so rough with her…)"

    scene ep06_anim_2 with fast_dissolve

    pause

    mc "You like attacking others?? How do you like being attacked like a piece of meat then, eh?!"

    unk "sob… uuunnngghh… sob sob"

    unk "Please… sob…"

    mc "Shut the fuck up, slut! I'm - fuhhh - getting close!"

    scene 65 with fast_dissolve

    pause

    sophie "(Why… Why is this turning me on so much?!)"

    scene ep06_anim_3 with fast_dissolve

    pause

    mc "I'm going to dump all my cum in your fucking pussy!"

    unk "Nononononono, don't! I don't want another child!"

    unk "{i}PLEASE!!!{/i}"

    menu:
        "Cum inside"(n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):


            $ noah_corrupt +=1
            $ sophie_corrupt +=1

            mc "I don't give {i}a fuck{/i} what you want!"

            mc "Fuck, I'm going to fill you up! Have my baby, you little bitch!"

            scene 66a with fast_dissolve

            with vpunch

            pause

            unk "No no no no… sob sob…"
        "Cum outside":


            mc "Fuuuuuck!"

            scene 66b with fast_dissolve

            with vpunch

            pause

            mc "Fuuuck, that was good."

            unk "sob sob…"

    scene 67 with fast_dissolve

    pause

    unk "sob sob sob…"

    mc "Fuck, that was good."

    mc "So, talk now. Or I'm gonna give you more, slut."

    scene 68 with fast_dissolve

    unk "sob sob… We have a place. It is far if you have no vehicle."

    unk "We are weapons, we are many."

    mc "You've been looking for us specifically. Why?"

    unk "We were told to catch you."

    scene 69 with fast_dissolve

    mc "Capture us? By who?"

    unk "I don't know who he is."

    unk "That is all I know! Please, believe me!"

    mc "Well, at least you seem to be telling the truth now."

    mc "You know the way to your base, don't you?"

    unk "..."

    unk "Si."

    scene black with dissolve

    pause 1.0

    jump chapter06_woods_night

label chapter06_woods_night:

    play music music_lake_70_min_b fadein 1.0 fadeout 1.0

    scene 70 with fast_dissolve

    sophie "Daddy?"

    mc "Yeah?"

    sophie "I have to ask again. Do we really have to bring her with us?"

    mc "She's our only lead to their base."

    if ep06_sex == False:

        sophie "Do we really have to keep her tied up like that? We already took her weapon away. And she seems like a nice person."

        mc "It's safer this way, sweetie. You never know with people."

        unk "It's fine, chica. He is right."

        unk "I will do it to prove I'm not a danger."

    mc "Anyway, we'll stop soon and settle down for the night."

    sophie "Cheers to that."

    sophie "My bloody feet are killing me. These shoes are rubbish."

    mc "I know, sweetie. I know. We'll find you something tomorrow if we come across anything like a store."

    sophie "Honest?"

    mc "Or maybe get it off some dead person."

    sophie "Daddy!"

    mc "Sorry."

    mc "But I promise, we'll do our best."

    sophie "Thank you, Daddy!"

    scene 71 with fast_dissolve

    pause

    scene 72 with fast_dissolve

    pause

    sophie "(God, he's so good to me! I'm certain he's not like that with anyone else!)"

    if ep06_sex == True:

        sophie "(Even though… Watching him… Take advantage of that woman, made me… uh…)"
    else:


        sophie "(Just like with that woman… He could have killed her or worse. And instead he was good to her.)"

        sophie "(That's why I love him.)"

    sophie "(I {i}love{/i} my Daddy. I love him so, so much.)"

    sophie "(He keeps me safe, and protects me, and… Makes me feel…)"

    mc "(These kisses are getting really…)"

    mc "(We really need to talk about that. Something is… changing between us.)"

    mc "(But not tonight. It's been too long of a day.)"

    scene 73 with fast_dissolve

    sophie "Uhm, ahem, soooo… What are we going to do about Zarja, Daddy?"

    mc "I…"

    mc "I don't know yet, honey."

    if sophie_good >=5:

        sophie "We have to save her, right?"
    else:


        sophie "Can… Can we even save her?"

    mc "I don't know."

    mc "Look, let's stop here. We need to rest. It's been a long day, and we're sure to have longer days ahead of us."

    scene 74 with fast_dissolve

    unk "They will keep her alive."

    mc "Why?"

    unk "They know that you will come for her."

    mc "So she's bait."

    sophie "It's another trap, Daddy."

    mc "I know."

    scene 75 alternate with fast_dissolve

    mc "We'll figure it out in the morning."

    mc "Let's settle here for the night. I'll take the first watch."

    sophie "Wait! I want to do it!"

    mc "Don't worry, you'll have a turn to do watch tonight. You just get some sleep, okay?"

    sophie "Okay, Daddy."

    mc "And, please keep your pants on this time. We're in the woods."

    sophie "Ha. Sure, Daddy."

    jump chapter07
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
