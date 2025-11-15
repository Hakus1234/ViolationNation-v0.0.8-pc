image ep03 class bj 1 = Movie(play="/videos/chapter_3/ep03-anim-bj1.webm", start_image="/videos/chapter_3/ep03-anim-bj1.webp")
image ep03 class bj 2 = Movie(play="/videos/chapter_3/ep03-anim-bj2.webm", start_image="/videos/chapter_3/ep03-anim-bj2.webp")
image ep03 class bj 3 = Movie(play="/videos/chapter_3/ep03-anim-bj3.webm", start_image="/videos/chapter_3/ep03-anim-bj3.webp")

label chapter03:

    call title (3) from _call_title_3

    scene black with dissolve

    zarja "HARRY!!"

    scene ep03-class-1-gp-standard-scale-2_00x-min with fade

    pause

    zarja "HAR… hhmmpphh…!!" with vpunch

    play music music_pseudo fadein 1.0 fadeout 1.0

    scene ep03-class-2-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    scene ep03-class-3-gp-standard-scale-2_00x-min with vpunch

    pause

    unk "Well, well. What do we have here?"

    zarja "Harry!"

    mc "(Goddammit! How did they get in here?!)"

    mc "(And how in the hell did I allow myself to let my guard down?? Have my senses really become completely useless because of a decade of civilian life?? Fuck!)"

    unk "I knew someone was in here. Imagine my surprise to find 2 people!"

    scene ep03-class-4-gp-standard-scale-2_00x-min with fast_dissolve

    unk "Hahaha!"

    unk "It took us a while to get in. From the way you barricaded this room and your fighting stance, I can tell you’re army too."

    unk "Or should I say ex-army, because you seem a little rusty. I’m shocked you didn’t notice us trying to get in."

    scene ep03-class-3-gp-standard-scale-2_00x-min with fast_dissolve

    mc "(He has a heavy African accent. I assume the other guy is from an African country too. Not a bad idea to team up with other like-minded individuals. If they’re both military or likewise, then this doesn’t look good at all.)"

    mc "(Gotta think of a strategy and use my surroundings to my advantage if possible. Maybe distract him somehow. It’s the only way to get out of this. Fuck.)"

    scene ep03-class-5-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Easy, man."

    mc "We can talk about this. Don’t do anything rash now."

    unk "Oh, don’t worry, sir. Anything I do now will be quite {i}deliberate{/i}."

    mc "(Shit, they’re blocking the only entrance to this classroom. Unless I break through the window, jump down and make a run for it. We’re on the second floor, so I’ll probably get a broken ankle or foot at worst.)"

    mc "(But what about Zarja?)"

    mc "Let’s talk. What’s your name? Where are you from?"

    scene ep03-class-6-gp-standard-scale-2_00x-min with fast_dissolve

    unk "Cawil, we’ve already killed 4 others. Why are we even taking prisoners now?!"

    unk "Forget about these m’zungu! Let’s just kill them and be done with it!"

    cawil "Eish! Now you’ve gone and told him {i}my name{/i}. I wanted to do that just now!"

    cawil "{i}Don’t{/i} do that again. This is my only warning to you. Sawa?!"

    cawil "Anyway, where’s the fun in just killing an ex-army man? We should have some entertainment first!"

    scene ep03-class-13-gp-standard-scale-2_00x-min with fast_dissolve

    mc "(This guy seems to be slightly off his hinge. Couple that with his military experience, that’s the most dangerous, unpredictable sort of person there is.)"

    mc "(Crap.)"

    scene ep03-class-7-gp-standard-scale-2_00x-min with fast_dissolve

    cawil "So, anyway!"

    cawil "Howzit? My name is Cawil. It’s nice to make your acquaintance…"

    cawil "{i}Harry{/i}. If that’s indeed your real name."

    cawil "Now we know each other. Lekker!"

    scene ep03-class-8-gp-standard-scale-2_00x-min with fast_dissolve

    cawil "But I still don’t know what this beautiful white flower’s name is, ya?"

    zarja "H… Harry…!"

    cawil "Your name is Harry too??"

    cawil "What’re the chances of running into two Harrys in the same room!"

    mc "There’s no need for all this, Cawil."

    cawil "Oh, are you and this flower here more than just friends?"

    cawil "Are you her lover or guardian or something?"

    menu:
        "She’s an innocent"(p="[mc_name] Good +1, [sophie_name] Good +1"):


            $ day0301good = True
            $ noah_good += 1
            $ sophie_good +=1

            scene ep03-class-13-gp-standard-scale-2_00x-min with fast_dissolve

            mc "She’s just an innocent civilian trapped here."

            mc "She’s not even military like us, Cawil. Just leave her be."

            mc "You have the power to let her go. All of us here can just walk away from one another and be on our separate ways. No one has to get hurt."

            scene ep03-class-1-standard-scale-2_00x-gp-min with fast_dissolve

            cawil "Hmm."

            cawil "You make a good argument, Harry. Me and my crew probably won’t be able to take you on without getting a few scratches ourselves. Maybe."

            cawil "It’s still early days, and I don’t exactly wish to sustain any serious injuries so early into our stay here in Violation Nation. Especially not from someone like you, Mr ex-military."

            cawil "I was hoping to take this experience here as more of a… fun vacation."
        "She means nothing"(n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):


            $ day0301good = False
            $ noah_corrupt +=1
            $ sophie_corrupt +=1

            scene ep03-class-13-gp-standard-scale-2_00x-min with fast_dissolve

            mc "She’s just a woman who passed by and traded sex for a place to sleep."

            mc "She means nothing to me."

            scene ep03-class-1-standard-scale-2_00x-gp-min-1 with fast_dissolve

            pause

            cawil "Oh, Harry. We both know that's not true."

            cawil "If it were, you’d have jumped through the window and ran off by yourself long ago."

            cawil "Now I feel like I know you a little better. We’re so alike you and I. We’re both military men, serial liars, and big perverts who like making use of girls."

            cawil "Speaking of which…"

    scene ep03-class-7-gp-standard-scale-2_00x-min with fast_dissolve

    cawil "Tell you what. I want to play a game."

    cawil "My friend here was right about one thing. Keeping prisoners is only going to slow us down. Not to mention I’m like a lion... a big eater and I really hate sharing my food."

    scene ep03-class-cawilsnapfinger-gp-standard-scale-2_00x-min with fast_dissolve

    "*snap*" with vpunch

    scene ep03-class-12-gp-standard-scale-2_00x-min with fast_dissolve

    with vpunch

    pause

    sophie "Mmmppphhh!! Duuummm!!"

    scene ep03-class-choice-render-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    mc "(WHA…)"

    mc "(WHAT THE FUCK…?!)"

    scene ep03-class-14-gp-standard-scale-2_00x-min with fast_dissolve

    mc "([sophie_name]?!?!)"

    sophie "Hhhhmmmpphh!!"

    cawil "We picked up this little cupcake last night near here. She’s been entertaining us the whole night."

    scene ep03-class-choice-render-gp-standard-scale-2_00x-min with fast_dissolve

    mc "(Why is [sophie_name] here?! What in the name of god is happening?! How is this even possible?!)"

    cawil "I can see from your face that you’re really smitten with this young one."

    scene ep03-class-15-gp-standard-scale-2_00x-min with fast_dissolve

    cawil "Do you like little girls as much as I do too?"

    sophie "Hmmmpphhh!"

    scene ep03-class-16-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Touch her again and I will {i}kill{/i} you where you stand."

    cawil "Oh, so Harry here does have emotions!"

    cawil "What, you don’t like seeing young girls being taken advantage of, eh, Captain America?"

    cawil "But don’t forget, we’re playing a {i}game{/i}. And in this game, you have to {i}choose{/i}."

    scene ep03-class-17-gp-standard-scale-2_00x-min with fast_dissolve

    cawil "Choose which one of these females I’ll release, and which one’s throat I’ll slit."

    cawil "Who lives and who dies? The beautiful white flower or the pretty little cupcake?"

    mc "(FUCK!)"

    cawil "You choose, Harry."

    cawil "You’d better choose {i}fast{/i} cause my knife is itching, and don’t even think of trying anything funny or my hand might just slip and cut something."

    mc "(There’s no time to think of a way to save them both, I have to make a decision before this murderous maniac kills both of them!)"

    menu:
        "[sophie_name] to live":


            $ day0302sophie = True
            $ day0302zarja = False

            scene ep03-class-16-gp-standard-scale-2_00x-min with fast_dissolve

            mc "Let the little girl live."

            scene ep03-class-17-gp-standard-scale-2_00x-min with fast_dissolve

            cawil "Ah, I knew you’d choose the sweet, little cupcake."

            cawil "Because that’s what heroes do. You sure are predictable, Harry."
        "Zarja to live"(n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):


            $ day0302zarja = True
            $ day0302sophie = False
            $ noah_corrupt +=1
            $ sophie_corrupt +=1

            scene ep03-class-16-gp-standard-scale-2_00x-min with fast_dissolve

            mc "I… I say let the adult woman live."

            scene ep03-class-14-gp-standard-scale-2_00x-min with fast_dissolve

            sophie "Fuuuuuhrrrmmhh?!?!"

            cawil "The woman? Really?"

            scene ep03-class-17-gp-standard-scale-2_00x-min with fast_dissolve

            cawil "I’m surprised at you, Harry. I seriously thought you’d choose the little girl, seeing as to who she is."

    scene ep03-class-19-gp-standard-scale-2_00x-min with fast_dissolve

    cawil "Hahahahaha!!"

    cawil "This is rich! You, Harry, have given me the most fun I’ve had in probably a year!"

    cawil "The last time I enjoyed myself this much was when I wiped out a resistance camp back home and tortured all the captives! Hahaha!"

    cawil "Since you’ve made me so happy, tell you what…"

    cawil "I’ll let {i}both{/i} these lovely ladies go. And my gang and I will just walk away."

    scene ep03-class-16-gp-standard-scale-2_00x-min with fast_dissolve

    mc "What?"

    scene ep03-class-19-gp-standard-scale-2_00x-min with fast_dissolve

    cawil "Yup. You heard me, Harry."

    scene ep03-class-16-gp-standard-scale-2_00x-min with fast_dissolve

    mc "No conditions, no strings?"

    scene ep03-class-19-gp-standard-scale-2_00x-min with fast_dissolve

    cawil "Nope."

    scene ep03-class-16-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Just like that?"

    scene ep03-class-20-gp-standard-scale-2_00x_3_11zon with fast_dissolve

    cawil "Just like that."

    zarja "???"

    scene ep03-class-21-gp-standard-scale-2_00x-min with fast_dissolve

    zarja "Oh, Harry!"

    scene ep03-class-22-gp-standard-scale-2_00x-min with fast_dissolve

    zarja "*muack*"

    mc "..."

    scene ep03-class-14-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Hhrrrmmhh?!?!"

    scene ep03-class-18-standard-scale-2_00x-gp-min with fast_dissolve

    unk "Ag, Cawil?! Are we really just going to leave and let them be??"

    cawil "Hey, clutchplate! I said you could join me only if you do everything I say."

    cawil "And I’m saying now… let them go."

    scene ep03-class-23-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Ggggaaaaarrggghh!!" with vpunch

    scene ep03-class-24-gp-standard-scale-2_00x_4_11zon

    pause

    unk "OOOOWWW!!"

    unk "That little bitch bit my hand!"

    cawil "Yoh, that’s what you get for not bladdy listening to me, poephol."

    unk "I’ll kill you, you little white…!"

    cawil "Don’t you dare do anything to her. Or you will {i}answer to me{/i}."

    scene ep03-class-25-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    sophie "*Sob sob sob*"

    cawil "Oh, what an adorable scene this is! You 3 look like you could be one big happy family!"

    play music music_dark_amd_c fadein 1.0 fadeout 1.0

    scene ep03-class-26-gp-standard-scale-2_00x_6_11zon with fast_dissolve

    cawil "Well, I may be a skollie, but I always keep my promises."

    cawil "Goodbye for now, Harry. I’ll leave you and these lovely ladies to it then."

    scene ep03-class-26alternate-gp-standard-scale-2_00x with fast_dissolve

    cawil "This island is not so big. I promise we will meet again soon."

    scene ep03-class-29-gp-standard-scale-2_00x-min with fast_dissolve

    zarja "They really left."

    zarja "Are you okay, little girl?"

    zarja "Harry, I’m sorry, it was my fault! I was changing into new clothes and did not notice they found a way in…"

    scene ep03-class-27-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "*sob sob sob*"

    sophie "DADDY!!"

    mc "Are you alright, did they hurt you? Or did they do anything else to you??"

    sophie "They were pretty rough. But it’s not overly painful anywhere, so I don’t think I’m injured."

    sophie "The two guys did touch me on my thighs, the backside and, uh, breasts. But thank goodness it was only a couple of times."

    mc "I swear, I will get them for what they did to you, sweetie."

    play music music_on_the_way fadein 1.0 fadeout 1.0

    scene ep03-class-28-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Daddy, you have no idea how happy I am to see you here!"

    mc "(I can’t say the same about seeing her here. This is quite possibly the last place on earth I’d ever want her to be in.)"

    scene ep03-class-29-gp-standard-scale-2_00x-min with fast_dissolve

    zarja "Harry, why is she calling you “Daddy”?"

    zarja "Are you alright, little girl? Did they hit you in the head very hard?"

    mc "Not now, Zarja."

    mc "Just get your weapon and keep an eye on the door in case those thugs change their minds."

    scene ep03-class-30-gp-standard-scale-2_00x-min with fast_dissolve

    mc "{i}How{/i} did you get here, sweetheart? {i}When{/i} did you get here?"

    sophie "I can’t recall precisely, but I think I was kidnapped on my way home from school. Someone grabbed me and I passed out."

    sophie "The next thing I knew, I woke up in this abandoned school’s gymnasium about 2 and a half days ago. I found a bag of supplies and a note next to me."

    sophie "Daddy, are we… are we really in Violation Nation?!"

    mc "Unfortunately yes, sweetie."

    sophie "This… this is absolutely mental!!"

    sophie "But how?? Why??"

    mc "I know you’re scared and confused, baby. But I need you to calm down for me, alright? Breathe."

    mc "Now tell me as much as you can remember. Try not to leave anything out, every little bit of information could be useful."

    scene ep03-class-31-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Y… yes, of course, Daddy."

    sophie "After reading the note and checking the bag, I… I didn’t know what to do. I was spooked outta my mind. For the whole of the first day, I looked around the gymnasium, and peeked outside a few times just to gander."

    sophie "I’ve heard rumours of this place, the kids in my school said everyone dies here. Or worse. So then I thought to myself… what would Daddy do?"

    sophie "There didn’t seem to be anyone around but I knew I had some supplies that could last maybe 2 or 3 days. So I decided to stay put and keep a low profile. Just like what you once told me."

    mc "That’s my girl."

    sophie "The first night was awful, Daddy. The floor was hard and the air was cold. There weren’t any lights. It got… dark and lonely oh so quickly. I slept in the storeroom and locked the door so no one would find me."

    mc "I’m so sorry I wasn’t there for you, honey, and what you had to go through by yourself."

    sophie "Then yesterday, sometime in the afternoon, I heard footsteps outside the gymnasium."

    sophie "I hid back in the storeroom to wait for whoever it was to leave. After they left, I waited a tad longer then came back out of the storeroom."

    sophie "It was later that very evening, while I was having a ration packet for dinner, that someone quietly snuck up from behind and nabbed me. It was Cawil and his cronies."

    scene ep03-class-32-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "I’m sorry, Daddy. I mucked it up."

    mc "It’s not your fault, baby. You did everything right."

    sophie "Other than… {i}touching{/i} me… they said beastly things like wanting to kill me, or even… {i}having their way{/i} with me."

    sophie "But thank goodness, they didn’t."

    sophie "They found a couple of bottles of alcohol, so the rest of the night was pretty much just everyone telling stories. They also made me tell them what life in England is like. They weren’t much impressed."

    sophie "They also shared amongst themselves things they all did in the past back in their countries. Horrendous things."

    mc "I swear to you, sweetie, those motherfuckers will pay."

    sophie "Language, Daddy."

    scene ep03-class-33-gp-standard-scale-2_00x-min with fast_dissolve

    zarja "I don’t understand."

    zarja "Harry… this little girl, who is she?"

    mc "She’s… uh… she’s my [stepdaughter_var]."

    zarja "Your [stepdaughter_var]?"

    zarja "You mean, your {i}real{/i} [stepdaughter_var]?!"

    mc "Yeah."

    zarja "But how can this be??"

    mc "I don’t know."

    mc "But what I do know, is that those African guys now know our location and might come back at any time. Our position’s been compromised."

    scene ep03-class-31-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Does that mean we have to find another safe place?"

    mc "Yeah."

    mc "Let’s wait for an hour, keep our eyes and ears peeled to make sure they’re really gone."

    mc "Then we move out."

    jump chapter03_control_room

label chapter03_control_room:

    play music music_horror_game fadein 1.0 fadeout 1.0

    scene ep03-control-1-gp-standard-scale-2_00x-min with fade

    jim "Absolutely amazing, simply scintillating!"

    jim "Now {i}this{/i} is what I call breathtaking television! It’s better than anything one can find on streaming or MeTube!"

    jim "As always, everything is going according to plan. {i}My{/i} plan."

    drmi "Glad you find it so… amusing."

    scene ep03-control-2-gp-standard-scale-2_00x-min with fast_dissolve

    drmi "But I have to admit, it is somewhat {i}fascinating{/i}."

    drmi "In our 10 years of running operations for the Hwalchag Act, this is the first time 2 {i}family members{/i} have been involved in the {i}same{/i} experiment."

    drmi "The information we collect from this could prove to be invaluable to our research."

    jim "I don’t give a damn about your experimentation."

    jim "I’m only here for the {i}entertainment{/i}."

    drmi "Yes, you’ve made that abundantly clear so far, Mr Maguire."

    scene ep03-control-3-gp-standard-scale-2_00x-min with fast_dissolve

    jim "At least those dumb brutes played their parts. I was worried what that madman would do with [mc_name]'s [stepdaughter_var] before they even got a chance to reunite."

    drmi "Because of you, Mr Maguire, we’ve already had to make several inexplicable {i}circumventions{/i} of our rules."

    jim "And for that, I’m grateful, Doctor Mi."

    jim "I believe I’ve shown my appreciation through my company’s generous donation to the Council."

    drmi "Yes, you most definitely have."

    scene ep03-control-1-gp-standard-scale-2_00x-min with fast_dissolve

    jim "So there’s no problem."

    jim "Let’s keep going then."

    jim "I can’t wait to see what he does next, now that the stakes have been raised through the roof."

    jump chapter03_open_road_halfway

label chapter03_open_road_halfway:

    play music music_piano_75_min_b fadein 1.0 fadeout 1.0

    scene ep03-road-1-gp-standard-scale-2_00x-min with fade

    pause

    zarja "Are we not out in the open here?"

    mc "Yeah, but it works both ways. We can also clearly see if anyone is following us."

    zarja "We should find you new clothes too, Effy."

    sophie "I can decide for myself if I need clothes or not. Thank you very much."

    sophie "And, umm… actually yeah I think new clothing would be rather nice."

    scene ep03-road-1 alternate-gp-standard-scale-2_00x-min with fast_dissolve

    zarja "Harry, should we go back to the clothes shop we found yesterday and let her try some, like how we tried on in front of each other?"

    sophie "Uh, excuse me??"

    mc "Zarja, we don’t need to talk about that."

    zarja "Ah, okay. I am sorry."

    sophie "Wait a blooming minute, yes we do need to talk about that!"

    scene ep03-road-2-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Daddy, what did she mean when she said you tried on clothing in front of each other??"

    menu:
        "It’s no big deal"(n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):


            $ noah_corrupt +=1
            $ sophie_corrupt +=1

            mc "Look, the store was dark cause there wasn’t electricity, so we couldn’t use the changing rooms in the back."

            mc "We had to try on new clothes in front of each other near the entrance of the store so we could see. We had no choice."

            sophie "So you’ve seen her completely {i}starkers{/i}??"

            mc "Well, I mean it’s no big deal."

            scene ep03-road-39-standard-scale-2_00x-gp-min with fast_dissolve

            sophie "Please tell me you at least had your knickers on?!"

            mc "Look, people in sports teams or even the military get dressed and undressed in front of one another all the time in locker rooms and such. This is no different."

            sophie "Are you taking the piss outta me?! Last I checked, locker rooms are still separated by gender, innit?!"

            mc "Language."
        "It’s not what you think":


            mc "It’s nothing, sweetie."

            mc "She’s just not very good at explaining things in English."

            scene ep03-road-39-standard-scale-2_00x-gp-min with fast_dissolve

            sophie "I can tell you’re fibbing, Daddy."

            sophie "Mommy could never tell when you lied because of your military intelligence training. But {i}I can{/i}. You’re taking the piss outta me right now, and I know it."

            mc "Language."

    sophie "You haven’t even told me who this woman is yet, yea!"

    scene ep03-road-40-gp-standard-scale-2_00x-min with fast_dissolve

    mc "What do you mean, I introduced you two while we were waiting to leave the classroom."

    sophie "That’s all she wrote!"

    mc "And?"

    sophie "Well, who the bloody hell is she?! Where does she come from, how did you two meet?"

    sophie "And most importantly, can we trust her??"

    mc "Sigh, those aren’t important, but alright. She’s a teacher from Slovenia."

    mc "I stationed myself in the classroom, she cluelessly wandered in on the first day, we got to know one another, then we stuck together for protection."

    mc "And yeah, I think we can trust her. She’s pretty meek, but she can speak several languages, and she’s done everything I’ve asked of her so far."

    scene ep03-road-39-standard-scale-2_00x-gp-min with fast_dissolve

    sophie "{i}You got to know each other{/i}? What does that mean?"

    sophie "And {i}stuck together for protection{/i}? I know for a fact you’re always saying you work better alone."

    if day0302zarja:

        sophie "Daddy. I have to ask…"

        mc "Hm?"

        scene ep03-road-41-standard-scale-2_00x-gp-min with fast_dissolve

        sophie "Back in the classroom, when that maniac forced you to choose between Zarja and I…"

        sophie "You chose {i}Zarja{/i}."

        sophie "Do you… do you {i}fancy{/i} her?"

        mc "That was…"

        sophie "I saw her {i}snogging{/i} you. {i}Passionately{/i}."

        sophie "You’d really pick her over me?"

        mc "That was… I was just planning to create a distraction before rescuing the both of you. That’s all, nothing more."

        sophie "…"

        sophie "If you say so, Daddy."

    if day0302sophie:

        sophie "Daddy. I have to ask."

        mc "Hm?"

        scene ep03-road-41-standard-scale-2_00x-gp-min with fast_dissolve

        sophie "I saw her {i}snogging{/i} you. {i}Passionately{/i}."

        sophie "Do you… do you {i}fancy{/i} her?"

        mc "I… I don’t know."

    mc "Anyway, none of that matters. What matters is we’re all a {i}team{/i} now, whether we like it or not."

    scene ep03-road-42-standard-scale-2_00x-gp-min with fast_dissolve

    sophie "So why is she calling you {i}Harry{/i}? And why did you tell her my name is {i}Effy{/i}?"

    mc "It’s better if no one here knows our real identities, sweetie."

    sophie "Hmph. You could’ve at least picked a better alias for me."

    sophie "Effy? Really, Daddy?"

    mc "If and when we manage to get outta here alive, we don’t want any other survivors to find out who we are back in the real world."

    sophie "Will we though?"

    mc "Will we what, sweetheart?"

    sophie "Will we get out of here {i}alive{/i}?"

    menu:
        "Fight to survive"(n="[mc_name] Violent +1, [sophie_name] Violent +1"):


            $ noah_violent +=1
            $ sophie_violent +=1

            mc "I believe we can."

            mc "If we do what we must."

            sophie "And what’s that, Daddy?"

            mc "We must fight to ensure our own survival."

            scene ep03-road-choice-gp-standard-scale-2_00x-min with fast_dissolve

            sophie "Does that mean we have to… kill or be killed?"

            mc "Yeah."

            mc "You know first hand now there are people like Cawil out there. We don’t have a choice."

            sophie "You promised me you’d {i}change{/i}."

            mc "You can’t stay a naive, little girl forever, sweetie. I’m sure you understand the situation we’re in calls for desperate measures."

            mc "This is life and death here. Yours and mine."

            sophie "…"
        "We must do it properly"(p="[sophie_name] Good +1", n="[mc_name] Corrupt +1"):


            $ noah_corrupt +=1
            $ sophie_good +=1

            mc "I don’t know, baby."

            mc "But I can tell you right now… I’ll damn sure as hell do my best to ensure we make it out together."

            scene ep03-road-43-gp-standard-scale-2_00x-min with fast_dissolve

            sophie "I’ve no doubt whatsoever that you’ll do everything in your power for us, Daddy."

            sophie "But… I’d really prefer if we could keep our humanity while doing it. There’s already so much wrong going on in this world, I don’t want us to lose ourselves in it."

            mc "I made you a promise that I’d change, to be a better person. I’ll be sure to do my best not to harm anyone without reason."

            mc "For {i}you{/i}, baby girl."

            sophie "Thanks, Daddy. I know you will."

    scene ep03-road-40-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Which reminds me, once we find a new place to set up base camp, I need to teach you how to handle weapons. At the very least for your own safety."

    sophie "Then what were all those self-defense lessons you made me take when I was a kid for?"

    mc "Firstly, you’re still a kid, and I’m sure you’ve forgotten most of it by now."

    mc "Secondly, you only did like a year of those lessons, and they probably won’t help you as much once actual weapons are involved."

    sophie "Daddy, I’m not a kid anymore!"

    mc "Sure you aren’t, sweetie."

    sophie "Hmph!"

    mc "Looks like you’ve just proved my point. Ha."

    scene ep03-road-42-standard-scale-2_00x-gp-min with fast_dissolve

    sophie "You can be such an arse, Daddy!"

    mc "That’s why you love me."

    sophie "You know, when I said I wanted you to spend more time with me… this wasn’t exactly how I pictured it."

    sophie "Us together, fighting for survival in Violation Nation."

    mc "Me neither, baby."

    scene ep03-road-43-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "But if there really is a god, I’d thank him right now for arranging it such that my Daddy is here with me."

    sophie "There’s no one in this world I’d rather be stuck here with than you."

    scene ep03-road-44 alternate-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    scene ep03-road-44-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    scene ep03-road-2-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "So do we just keep walking and hope we find a new place to stay or…"

    mc "Zarja and I found a small town to the east yesterday. The one with the clothing store she mentioned earlier."

    mc "But we encountered a few people there, so we’re heading west now to hopefully find a more secluded spot."

    mc "In addition to finding a new safe location, we’ll have to scavenge for more food and water too, now that there’s the 3 of us. We don’t have enough to last us more than 2 days now."

    sophie "I’m sorry I let those hooligans take my supplies, Daddy."

    mc "It wasn’t your fault, sweetie. None of this is. There’s no need to apologize for anything."

    sophie "Fuck those mental rank bastards."

    mc "Language."

    mc "But in this case, I’ll allow it."

    scene ep03-road-45-gp-standard-scale-2_00x-min with fast_dissolve

    mc "(I still have my suspicions about Cawil’s behavior. Why did he let both [sophie_name] and Zarja go? It makes no sense at all, especially if he’s a straight up murderer.)"

    mc "(Could there be something else at play? But that madman is clearly batshit crazy, so maybe I’m just overthinking it.)"

    mc "(But couple that with both [sophie_name] and me being here, that can’t simply be a coincidence… can it?)"

    scene ep03-road-46-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "What’s that over there?"

    mc "Where?"

    scene ep03-road-46 alternate-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Over there. I’m gonna check it out."

    mc "(Oh shit!)"

    mc "Wait, sweetie! Don’t…!!"

    scene ep03-road-47-gp-standard-scale-2_00x-min with fast_dissolve

    with vpunch

    pause

    sophie "Oh my days… is that…?!"

    mc "Sweetheart, don’t look at it…!"

    sophie "OH GOD."

    scene ep03-road-48-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Bllleeeeaaauuurrrrgghhh!!"

    if not day0201good:

        zarja "First time?"

    if day0201good:

        zarja "{a=call:ch3_trans_0}Križana gora.{/a}"
        if False:
            label ch3_trans_0:
                zarja "My god.{fast}"
                return

    zarja "Harry, what are you doing?!"

    mc "I’m checking for anything useful on the body."

    zarja "I understand why you must do it, but it is still very {i}disgusting{/i}."

    sophie "Gordon Bennett! Do you seriously have to do that, Daddy?!"

    zarja "How do you know this man’s name is Gordon?"

    mc "Well, if he’s got anything useful on him, it’s not like he’s gonna need it anyway."

    scene ep03-road-49-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "But… but that was a person!"

    sophie "How can you be so nonchalant about it?!"

    mc "Sweetie, I’m just doing what needs to be done for us to survive, and I was in the…"

    sophie "In the {i}army{/i}. Served several tours of duty to war zones. I know I know, yea!"

    sophie "Well, some of us are still human beings."

    sophie "Uh, should we close that man’s eyes?"

    zarja "Effy, I agree with you about what you are saying. But I also trust your [stepfather_var] to do what he must for us to be alive."

    sophie "I know. There’s no one on this earth I trust more than my [stepfather_var]."

    sophie "I’m just saying I can’t, in good conscience, go along with such things."

    zarja "For you, maybe not {i}yet{/i}."

    jump chapter03_open_road_further_down

label chapter03_open_road_further_down:

    scene black with dissolve

    scene ep03-road-50_alternate-gp-standard-scale-2_00x-min with fade

    sophie "We’ve been on this main road for some time now. Sorry, but I’m getting rather peckish."

    zarja "Peck-eesh?"

    sophie "Hungry."

    zarja "I thought you are still sick from seeing that dead body?"

    sophie "Definitely, probably."

    sophie "But I also haven’t had any munch since yesterday."

    zarja "Harry, she’s hungry. We must stop."

    zarja "We’ve been walking in this hot sun too for about an hour. It’s not good for a young girl."

    mc "Alright, I see a gas station up front. We can rest there for dinner if it’s clear."

    zarja "Gas station? I do not see a…"

    sophie "He means {i}petrol{/i} station. Not a giant gas factory."

    zarja "Ah, I see. Thank you, Effy."

    zarja "Americans can be strange sometimes."

    sophie "You can say that again, Zarja. Hee hee."

    zarja "Okay. Americans can be strange sometimes."

    jump chapter03_gas_station_further

label chapter03_gas_station_further:

    scene gp-standard-scale-2_00x-min with fade

    pause

    scene ep03-gas-2 alternate-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    mc "This looks promising."

    sophie "The sun is starting to set. Can we stay here tonight?"

    sophie "I’m also kinda knackered from all the walking and everything else that’s happened today."

    scene ep03-gas-2-gp-standard-scale-2_00x-min with fast_dissolve

    zarja "She’s not wrong, Harry. We should rest, and I think it wouldn’t be safe for us to walk on the open road in the dark."

    mc "You both are right, let’s stop here for tonight."

    scene ep03-gas-4-gp-standard-scale-2_00x-min with fade

    pause

    scene ep03-gas-3-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    scene ep03-gas-5 alternate-gp-standard-scale-2_00x-min with fast_dissolve

    zarja "It’s good that no one else is here."

    zarja "It’s unfortunate we couldn’t find any more food, and Harry did find another dead body inside the station."

    scene ep03-gas-7-alternate-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Thank god he told us before I went in! If I had seen it I don’t think my stomach could’ve kept down my dinner."

    zarja "You finished your food already?"

    sophie "Umm… yea."

    scene ep03-gas-8-alternate-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Did you say you’re done with dinner already?"

    mc "Holy cow, sweetie. That was fast."

    sophie "I wasn’t bluffing when I said I was hungry, Daddy."

    mc "Might wanna watch how much you’re eating, Sweetie… you don’t wanna…"

    sophie "What?! Are you saying I’m {i}fat{/i}?!"

    scene ep03-gas-9-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Uh, no, sweetie."

    mc "But it seems you ate a little more than your allotted share."

    sophie "Oh, shit. Seriously?!"

    scene ep03-gas-10-gp-standard-scale-2_00x-min with fast_dissolve

    sophie "Bugger all. I’m sorry, Daddy! I’m such a git!"

    zarja "Your [stepdaughter_var] is still a growing girl, Harry. There is nothing wrong for her to eat a little more."

    mc "Sigh. It’s no biggie, sweetie. I’m sure we’ll be able to find more food tomorrow."

    sophie "Are… are you sure, Daddy? I’m so sorry!"

    mc "Don’t sweat it, baby."

    scene ep03-gas-11-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Hey if you’re done, maybe you can take over lookout duty and let me eat."

    mc "Remember to keep an eye out in all directions, not just on the road. You never know where people may pop up from. And don’t get distracted. Even a moment’s hesitation can lead to disastrous consequences."

    sophie "Of course, Daddy! No worries. I got this, yea!"

    sophie "And I, uh, kinda need to use the loo too. So I’ll just be stepping behind the station for a bit."

    mc "Sure thing, sweetie."

    scene ep03-gas-12-gp-standard-scale-2_00x-min with fast_dissolve

    pause

    zarja "Your [stepdaughter_var] is… what’s the word… {i}adorable{/i}."

    mc "Yes, she is."

    zarja "Just like her [stepfather_var]."

    mc "Not sure if “adorable” is the right word for me."

    scene ep03-gas-13-gp-standard-scale-2_00x-min with fast_dissolve

    mc "Damn, looks like she really ate quite a bit more than anticipated."

    zarja "I can eat less, Harry. It is not a problem."

    zarja "I, uh… I also want to ask you…"

    zarja "Do I owe you anything for this meal? Is there anything you wish me to do for you?"

    menu:
        "No, just eat"(p="[mc_name] Good +1, [sophie_name] Good +1"):


            $ day0303good = True
            $ noah_good +=1
            $ sophie_good +=1

            scene ep03-kiss-1-gp-standard-scale-2_00x_8_11zon with fast_dissolve

            mc "Don’t worry about it, Zarja. Go ahead, finish up your share."

            mc "I can have less myself, no problem. I can’t protect us if I’m too bloated and full either, can I?"

            scene ep03-kiss-2-gp-standard-scale-2_00x-min with fast_dissolve

            zarja "Are you sure, Harry?"

            zarja "Thank you. You are truly the nicest man I have ever known."

            scene ep03-kiss-6-gp-standard-scale-2_00x-min with fast_dissolve

            pause

            scene ep03-kiss-7-gp-standard-scale-2_00x-min with fast_dissolve

            pause
        "Yeah, let’s do it"(n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):


            $ day0303good = False
            $ noah_corrupt +=1
            $ sophie_corrupt +=1

            scene ep03-bj-1-gp-standard-scale-2_00x-min with fast_dissolve

            mc "Yup. A deal is a deal. No backing out."

            mc "Now get down on your knees."

            scene ep03-bj-2-gp-standard-scale-2_00x-min with fast_dissolve

            zarja "Huh? Wait…"

            zarja "You want to do it {i}here{/i}??"

            mc "Why not? What’s wrong with here?"

            zarja "But… but your [stepdaughter_var] is just behind the building!"

            scene ep03-bj-1-gp-standard-scale-2_00x-min with fast_dissolve

            mc "Let’s make it a quick blowjob then. Anyway, there’s not enough rations for all of us for the couple of days, so you should eat more of my protein instead."

            zarja "Maybe we should go inside the station at least?"

            mc "Do you really want to do it next to a dead body?"

            zarja "..."

            zarja "No."

            scene ep03-bj-2-gp-standard-scale-2_00x-min with fast_dissolve

            zarja "But if Effy sees us, that would be very… what is the word… {i}awkward{/i}!"

            mc "Don’t worry about her. She takes a long time to go to the bathroom. Trust me, I know."

            zarja "This is very… uh…"

            mc "Unethical?"

            zarja "I don’t know what that word means. I was going to say {i}corrupt{/i}."

            zarja "But if you insist, I will do what you want, Harry. Even if it feels uncomfortable."

            scene ep03 class bj 1 with dissolve

            mc "Ooohh fuck."

            zarja "Gluuuurrrr… mmmppphhh…"

            scene ep03 class bj 2 with fast_dissolve

            pause

            mc "Yeah, your mouth always feels so good wrapped around my cock, Zarja."

            mc "Go faster so I can cum in your mouth already. We have to make this quick in case Effy sees us!"

            mc "(I don’t know why, but the thought of my [stepdaughter_var] catching us is kinda making me excited?)"

            mc "(What the hell is wrong with me??)"

            scene ep03 class bj 3 with fast_dissolve

            pause

            zarja "Sluuuugggg… hhhhaaarrrr…!"

            mc "Oh god, I’m cumming!"

            mc "I’m gonna flood your mouth with my cum, Zarja!"

            mc "UUUUNNNGGGHHH!!" with vpunch

            scene ep03-bj-4-gp-standard-scale-2_00x-min with fast_dissolve

            pause

            zarja "*gulp gulp*"

            scene ep03-bj-6-gp-standard-scale-2_00x-min with fast_dissolve

            pause

            scene ep03-bj-7-gp-standard-scale-2_00x-min with fast_dissolve

            pause

    jump chapter04
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
