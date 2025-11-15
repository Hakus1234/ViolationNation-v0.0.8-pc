image vn_ep7_31_anim = Movie(play="/images/chapter_7/vn_ep7_31_anim.webm", start_image="/images/chapter_7/vn_ep7_31.webp")

image vn_ep7_32_anim = Movie(play="/images/chapter_7/vn_ep7_32_anim.webm", start_image="/images/chapter_7/vn_ep7_32.webp")


label chapter07:

    call title (7) from _call_title_7

    jump chapter07_ext_woods_morning

label chapter07_ext_woods_morning:

    scene ch7_0 with fade

    pause 0.2

    scene ch7_1 with fast_dissolve

    pause 0.4

    scene ch7_2 with fast_dissolve

    mc "Morning, [sophie_name]."

    scene ch7_3 with fast_dissolve

    mc "{i}(Shit…){/i}"

    sophie "Morning, Daddy."

    unk "I was wondering what her name was."

    mc "Speaking of, what's yours? I can't just yell when I need your attention."

    maria "Maria."

    mc "Huh."

    maria "{a=call:ch7_trans_0}Que?{/a}"
    if False:
        label ch7_trans_0:
            maria "What?{fast}"
            return

    menu:
        "Say something nice"(p="[mc_name] Good +1"):
            $ noah_good +=1

            mc "Nothing. It's just a very pretty name."

            maria "Oh… Thank you."
        "Ignore her":


            mc "Nothing."

    scene ch7_4 with fast_dissolve

    sophie "Daddy… I thought we were using our made up names."

    mc "We are."

    mc "I screwed up. Hopefully it won't be a problem for us."

    sophie "Okay, Daddy… I, uhm, also wanted to ask…"

    sophie "Are we still going to go shopping today?"

    maria "Shopping? Here?"

    mc "We'll see what we can find but it can't be our main priority."

    sophie "Oh… Well, uhm…"

    mc "Uhm, what, [sophie_name]? Say whatever it is you need to say."

    sophie "I… You know that I'm a woman, right, Daddy?"

    mc "Uh huh? And?"

    sophie "And… Sometimes, uhm… Womanly things happen…"

    mc "... Okay?"

    sophie "Uhm…"

    maria "{a=call:ch7_trans_1}Dios mio.{/a} She's saying she got her period today."
    if False:
        label ch7_trans_1:
            maria "My God.{fast} She's saying she got her period today."

    scene ch7_5 with fast_dissolve

    mc "Oh, well. I guess that means we need… Tampons?"

    sophie "... And some new clothes…"

    mc "Ah. Yeah, we can… Make sure we get you some new clothes. Will… Will you be okay for the walk?"

    sophie "Yeah. It's not like anything has happened. Just… Made my knickers dirty is all."

    mc "Uhm… Good."

    scene ch7_6 with fast_dissolve

    mc "Maria. Were there any towns that you passed through?"

    maria "{a=call:ch7_trans_2}Si.{/a} "
    if False:
        label ch7_trans_2:
            maria "Yes.{fast} There was a city, maybe a three, four hour walk from where you were."

    mc "Then we know where we're going."

    mc "Let's get you taken care of, [sophie_name]."

    scene ch7_7 with fast_dissolve

    pause 1

    jump chapter07_ext_forest_morning

label chapter07_ext_forest_morning:

    scene ch7_7_5 with fade

    sophie "(Gawd… I can't believe I got my period… You'd think that the stress of being here would have stopped it…)"

    sophie "(Or at least I would have been late! But nooo, instead I had to start bleeding in the middle of the woods! In front of same random woman…)"

    if ep06_sex == True:

        sophie "(A random woman I watched Daddy…Have his way with…)"
    else:


        sophie "(Even though she seems nice, it's still so bloody embarrassing.)"

    sophie "(Though… Having my period explains why I've had so much… {i}Affection{/i} for Daddy lately, like…)"

    if sophie_corrupt >= 12:

        sophie "(Picturing him pinning me down with his big strong arms, his throbbing dick-)"

    elif sophie_corrupt >= 8 and sophie_corrupt < 12:

        sophie "(Imagining his rough hands fondling my tits, his massive cock grinding against my-"

    elif sophie_corrupt >= 4 and sophie_corrupt < 8:

        sophie "(Wanting to feel his lips pressed firmly against mine, his strong arms pulling me into-)"
    else:


        sophie "(Wanting to be held in his arms tight, to feel his heart thumping against my-)"

    scene ch7_8 with fast_dissolve

    mc "[sophie_name], are you daydreaming again?"

    sophie "Uhm…"

    mc "We already talked about this. Come on. And now it's twice as dangerous."

    sophie "Hmmm?"

    mc "We have a prisoner with us. She is going to be looking for an opening to try and escape, and if you're distracted she will try to use that against you."

    sophie "Oh… That's a good point…"

    mc "I need you here, [sophie_name]."

    sophie "Yes, Daddy."

    mc "..."

    mc "Where do you keep going?"

    sophie "What do you mean?"

    mc "When we're walking, and you're thinking or daydreaming… What are you thinking about?"

    sophie "(Oh God! I can't tell him what I was really thinking about!!! Uhm, uhm, uhm!)"

    menu:
        "Tell him a half truth":
            $ ep07_truth = True

            sophie "I think about… How much time we're spending together and… That it's kind of nice…"
        "Tell him a lie":

            $ ep07_truth = False

            sophie "I… Am imagining running around the mall with my friends…"


    mc "Well… Just be present, okay? Keep your eyes and ears open."

    sophie "Of course, Daddy."

    scene ch7_8 with fast_dissolve

    jump chapter07_ext_city_noon

label chapter07_ext_city_noon:

    scene ch7_9 alternate9 with fade

    sophie "Oh my GOD, Daddy! It's a real city!!"

    sophie "I bet they have shops, and clothes, and food-"

    mc "[sophie_name]-"

    sophie "I can finally get new shoes, and pants, and-"

    mc "[sophie_name]!"

    sophie "What?"

    mc "Quiet down. We don't know if there's anyone out there."

    sophie "Oh… Yeah."

    scene ch7_9 alternate10 with fast_dissolve

    mc "When your group came through, did you notice any signs of life?"

    if ep06_sex == True:

        maria "No."

        maria "We didn't."
    else:


        maria "No, but we were not looking for anyone here, just supplies. We were only headed straight for you."

        maria "There is a chance that someone is around. It was something we had discussed."

        mc "Good to know, thank you."

        maria "{a=call:ch7_trans_3}De nada.{/a} "
        if False:
            label ch7_trans_3:
                maria "No problem.{fast}"
                return

    mc "... I don't like it."

    mc "We should keep moving."

    scene ch7_9 alternate10_5 with fast_dissolve

    sophie "What!"

    mc "[sophie_name]-"

    sophie "But it's right there! New shoes, new pants!"

    sophie "And we're low on food. We had to leave so much of it behind at the house."

    mc "..."

    sophie "We can be in and out. Super fast. Please, Daddy?"

    maria "This city is not small. The quickest {a=call:ch7_trans_4}dirección{/a} is through."
    if False:
        label ch7_trans_4:
            maria "This city is not small. The quickest direction is through.{fast}"
            return

    mc "..."

    mc "I still don't like it. But it is our best choice…"

    sophie "Yay!!! Thank you, Daddy!!!"

    mc "But we won't be going looking for anything. If we come across a spot to find some food and clothes, we'll take it."

    scene ch7_9 alternate11 with fast_dissolve

    sophie "Thank you, Daddy. That's all I want."

    mc "Of course, [sophie_name] It's the least I can do…"

    mc "(Even if I don't like it.)"

    mc "(Something about this town is… Off. It's too quiet.)"

    mc "(A resource dense area like this should have more people. Or at least look raided…)"

    sophie "(He's just the best… I can't imagine what this would be like without him…)"

    sophie "(I know, warped up in his big, strong arms that nothing…)"

    sophie "(Nothing can hurt me… And that my Daddy can keep me safe… Make me feel…)"

    sophie "(Good…)"

    mc "(Hmm… [sophie_name] is still hugging me. I {i}really{/i} need to have that talk with her…)"

    maria "Am I to interrupt this moment?"

    scene ch7_9 alternate12 with fast_dissolve

    maria "I do not like to be this exposed. We should move."

    mc "Agreed. Let's go."

    scene ch7_9 alternate13 with fast_dissolve

    pause 1

    jump chapter07_int_store_day

label chapter07_int_store_day:

    scene ch7_15_x with fade

    pause 1

    scene ch7_15_xx with fast_dissolve

    mc "Clear."

    scene ch7_16 with fast_dissolve

    sophie "I'm going in to look for some clothes."

    mc "Don't go too far."

    sophie "I know, Daddy. I won't."

    scene ch7_17 with fast_dissolve

    maria "Then you have felt it too, no?"

    mc "What."

    maria "{a=call:ch7_trans_5}Ojos. Ojos{/a} watching our every move. I can feel them, even now. They watch and they wait… And they plot."
    if False:
        label ch7_trans_5:
            maria "Eyes. Eyes{fast} watching our every move. I can feel them, even now. They watch and they wait… And they plot."
            return

    mc "They your people?"

    maria "No. We are not the watching type. If we were, we may have beat you."

    mc "No, you wouldn't have."

    maria "{a=call:ch7_trans_6}Muy ególatra.{/a}"
    if False:
        label ch7_trans_6:
            maria "Very egotistical.{fast}"

    mc "Keep watch. I'm going to go see what I can find."

    scene ch7_18 with fast_dissolve

    if ep06_sex == True:

        mc "And to make sure you don't run off, I want you to take you pants off."

        maria "{a=call:ch7_trans_7}Puta madre!{/a} No!"
        if False:
            label ch7_trans_7:
                maria "Mother fucker!{fast} No!"

        scene ch7_19 with fast_dissolve

        mc "There we go .."

        maria "{a=call:ch7_trans_8}Cabron…{/a}"
        if False:
            label ch7_trans_8:
                maria "Bastard…{fast}"

        scene ch7_19a with fast_dissolve

        mc "Good, now if you run off, maybe someone will find you and give the same treatment I gave you."

    scene ch7_20 with fast_dissolve

    mc "You find anything back here?"

    sophie "I think so! Or at least something better."

    mc "Good. And some new shoes?"

    sophie "Yeah!"

    scene ch7_21 with fast_dissolve

    mc "Can I come in?"

    sophie "Not yet! I'm still changing!"

    scene ch7_22 with fast_dissolve

    mc "(God, [sophie_name] just left the door cracked open. She still has so many bad habits… They're going to get us both into trouble.)"

    if noah_corrupt > noah_good:
        $ ep07_peek = True

        mc "(She's taking a long time in there…)"

        mc "(... I should check to make sure she's okay.)"

        scene ch7_23a with fast_dissolve

        mc "(Wow… She's really grown into being a woman…)"

        sophie "I'll be out in just a second!"
    else:


        scene ch7_23b with fast_dissolve

        mc "(Another thing that we need to talk about.)"

    scene vn_ep7_24 with fade

    sophie "So?"

    mc "So?..."

    sophie "What do you think!?"

    mc "Oh, well…"

    scene vn_ep7_25 with fast_dissolve

    mc "I think it looks good. I definitely think it's more functional than your last outfit."

    sophie "Not everyone is so lucky to get grabbed out of their house wearing good clothes, Daddy!"

    sophie "Definitely a lesson though in making sure I'm dressed well, even in my sleep!"

    mc "That includes keeping your pants on at night, [sophie_name]."

    sophie "What a load of bollocks that is, though."

    mc "Happier now, though?"

    sophie "Absolutely!"

    scene vn_ep7_26 with fast_dissolve

    sophie "I know that getting my clothes wasn't a huge priority… But thank you, Daddy. For taking care of me."

    scene vn_ep7_27 with fast_dissolve

    sophie "I love you…"

    sophie "(More than I think you know…)"

    mc "I love you too, Baby Girl."

    if ep07_peek == True:

        mc "(Including the woman you've grown into…)"
    else:


        mc "(I promise to keep you safe, always.)"

    if sophie_good >= sophie_corrupt:

        sophie "(I feel so safe and protected in his arms… I never want to leave them.)"
    else:


        sophie "(I love being in his strong arms… This feels… Good…)"

    mc "(This is turning into another one of those long hugs…)"

    if ep07_peek == True:

        mc "(Which… I should try to enjoy. While I can…)"
    else:


        mc "(There are so many things we need to talk about… Hopefully we can tonight.)"

    unk "*Couch, cough, cough*"

    scene vn_ep7_28 with fast_dissolve

    if noah_violent >= 5:

        mc "You take one step, and I will slice your fucking throat from ear to ear."
    else:


        mc "Don't come any closer, I'm warning you."

    scene vn_ep7_29 with fast_dissolve

    unk "I'm sorry… I did not mean to scare you…"

    mc "..."

    unk "You have… {a=call:ch7_trans_9}Bạn muốn gì?{/a}"
    if False:
        label ch7_trans_9:
            unk "You have… A beautiful daughter.{fast}"
            return

    mc "{a=call:ch7_trans_10}Một cô con gái xinh đẹp.{/a}"
    if False:
        label ch7_trans_10:
            mc "What do you want?{fast}"
            return

    sophie "What language is that, Daddy?"

    mc "Vietnamese."

    unk "{a=call:ch7_trans_11}Bạn có… ăn không… Làm ơn. Tôi sẽ làm bất cứ thứ gì.{/a}"
    if False:
        label ch7_trans_11:
            unk "Would you… eat… Please. I will do anything.{fast}"

    sophie "What's she saying?"

    mc "She's asking if we have any food."

    if sophie_good >= 8:

        sophie "Do we have any we could spare her?"
    else:


        sophie "Do we even have enough food for us?"

    mc "I don't know."

    unk "Please, sir. I will do anything. Anything… Even for scraps."

    mc "Anything? Hmmm."

    menu:
        "Take advantage of her situation"(p="[mc_name] Women +1", n="[mc_name] Corrupt +1, [sophie_name] Corrupt +1"):
            $ noah_corrupt +=1
            $ sophie_corrupt +=1
            $ noah_women +=1

            mc "[sophie_name], go check on Maria."

            sophie "Huh?"

            mc "Go check on Maria. I need to speak with this woman some more."

            sophie "But-"

            mc "Do as I say."

            sophie "Yes, Daddy…"

            sophie "(It's not like I don't know what you're doing…)"

            scene vn_ep7_30 with fast_dissolve

            mc "Come here and kneel."

            scene vn_ep7_31 with fast_dissolve

            mc "Show my cock just how hungry you are."

            scene vn_ep7_31_anim with fast_dissolve

            mc "Fuck, you {i}are{/i} hungry, aren't you?"

            mc "Just a cock hungry little slut."

            mc "Mmmmm, you're really working hard for some scraps of food. Damn."

            mc "Maybe it would be better in your native tongue, {a=call:ch7_trans_12}đồ điếm bẩn thỉu.{/a}"
            if False:
                label ch7_trans_12:
                    mc "Maybe it would be better in your native tongue, dirty whore.{fast}"
                    return

            mc "Now stand up, and bend over."

            scene vn_ep7_32 with fast_dissolve

            mc "Good. Obedient little whores get rewards."

            mc "Like getting fucked in the ass."

            scene vn_ep7_32_anim with fast_dissolve

            unk "Agggghhh!"

            mc "Oh, you like that, huh!? Maybe I should fuck you a little harder then!"

            mc "Really make you work for those tiny, little morsels."

            unk "Nnnnggghhhh!"

            mc "God, you're asshole is so clean. I can tell that you haven't eaten in a few days."

            mc "Mmmm, and I think you like this. I can feel your tight, little asshole squeezing my cock."

            mc "Say it, tell me that you love having my cock in your tight, little asshole."

            unk "Nnnnnggghhh."

            mc "Say it! Say it or I won't give you any food!"

            unk "I… I like your cock… In my ass…"

            mc "Mmmmm, fucking good!!"

            scene vn_ep7_32a with fast_dissolve

            mc "Fuck, just a little more, and-"

            mc "FuuuuUUCK!"

            scene vn_ep7_33 with fast_dissolve

            mc "God, that was good you, fucking slut."

            scene vn_ep7_34 with fast_dissolve

            if noah_good >=10:

                mc "Hey, [sophie_name]. Bring in my backpack."

                scene vn_ep7_35 with fast_dissolve

                pause 1.0

                scene vn_ep7_36 with fast_dissolve

                mc "Here you go. You more than earned it."

                scene vn_ep7_37 with fast_dissolve

                unk "Thank you…"

                unk "And… You should be careful. This town… Is not safe."

                mc "What do you mean?"

                unk "There are… {a=call:ch7_trans_13}Có những kẻ ác độc, bạo lực. Với thanh kiếm. Họ giết bất cứ ai họ nhìn thấy.{/a}"
                if False:
                    label ch7_trans_13:
                        unk "There are evil, violent people. With sword. They kill anyone they see{fast}"
                        return

                mc "{a=call:ch7_trans_14}Tôi không thấy người đàn ông nào khi chúng tôi đến thị trấn.{/a}"
                if False:
                    label ch7_trans_14:
                        mc "I didn't see any men when we got to town.{fast}"
                        return

                unk "You will see them. You must be careful."

                scene vn_ep7_38 with fast_dissolve

                mc "Wait!"

                scene vn_ep7_39a with fast_dissolve

                sophie "... Daddy?"

                mc "Grab the backpack. I think it's time for us to go."
            else:


                mc "Thanks for the fuck."

                unk "And the food?"

                mc "Wasn't that good of a fuck."

                unk "{a=call:ch7_trans_15}Đồ khốn!{/a}"
                if False:
                    label ch7_trans_15:
                        unk "Bastard!{fast}"
                        return

                mc "I'm the one with the knife. Don't forget that."

                unk "Please!"

                menu:
                    "Tell her to leave":

                        mc "Leave. Before I decide you shouldn't leave here alive."
                    "Make her leave"(n="[mc_name] Violent +1"):

                        $ noah_violent +=1

                        scene vn_ep7_39 with fast_dissolve

                        mc "Fucking leave, you skank. Before I decide that your life isn't worth the fun I just had."

                unk "{a=call:ch7_trans_18}Tôi rất mong chờ khi bạn gặp những người đàn ông của thị trấn này.{/a}"
                if False:
                    label ch7_trans_18:
                        unk "I look forward to when you meet the men of this town.{fast}"
                        return

                mc "Wait, what do you mean?"

                scene vn_ep7_38 with fast_dissolve

                pause 1.0

                scene vn_ep7_39b with fast_dissolve

                mc "..."

                mc "I think it's time to leave this city."
        "Be kind"(p="[mc_name] Good +1, [sophie_name] Good +1"):

            $ noah_good +=1
            $ sophie_good +=1

            mc "Hey, [sophie_name]. Bring in my backpack."

            scene vn_ep7_35 with fast_dissolve

            pause 1.0

            scene vn_ep7_36 with fast_dissolve

            mc "Here you go. You more than earned it."

            scene vn_ep7_37 with fast_dissolve

            unk "Thank you…"

            unk "And… You should be careful. This town… Is not safe."

            mc "What do you mean?"

            unk "There are… {a=call:ch7_trans_16}Có những kẻ ác độc, bạo lực. Với thanh kiếm. Họ giết bất cứ ai họ nhìn thấy.{/a}"
            if False:
                label ch7_trans_16:
                    unk "There are evil, violent people. With sword. They kill anyone they see{fast}"
                    return

            mc "{a=call:ch7_trans_17}Tôi không thấy người đàn ông nào khi chúng tôi đến thị trấn.{/a}"
            if False:
                label ch7_trans_17:
                    mc "I didn't see any men when we got to town.{fast}"
                    return

            unk "You will see them. You must be careful."

            scene vn_ep7_38 with fast_dissolve

            mc "Wait!"

            scene vn_ep7_39a with fast_dissolve

            sophie "... Daddy?"

            mc "Grab the backpack. I think it's time for us to go."

    scene vn_ep7_40 with fast_dissolve

    maria "You seem to be in a hurry. What is the matter?"

    mc "We need to leave."

    maria "What's going on?"

    mc "I think there are raiders roaming the town."

    maria "{a=call:ch7_trans_19}Que?{/a}"
    if False:
        label ch7_trans_19:
            maria "What?{fast}"
            return

    mc "Like your group. Raiders who lay in wait for people like us."

    maria "{a=call:ch7_trans_20}Mierda.{/a}"
    if False:
        label ch7_trans_20:
            maria "Shit.{fast}"

    mc "{a=call:ch7_trans_21}Mierda,{/a} indeed."
    if False:
        label ch7_trans_21:
            mc "Shit, indeed.{fast}"

    scene vn_ep7_41 with fast_dissolve

    mc "It looks clear…"

    mc "(I fucking knew we shouldn't have stopped here…)"

    mc "(Fuck, and who knows if that woman works for the people in this town. Maybe she was sent in to flush us out.)"

    mc "(But we're sitting ducks if we stay here…)"

    mc "(We have no other choice.)"

    mc "[sophie_name]."

    sophie "Yes?"

    mc "When we go out there, you need to listen to everything I say. Understand?"

    sophie "Mmhmmm."

    mc "No daydreaming, no wandering off. Stay close to me."

    sophie "Okay."

    mc "I need you to get this, [sophie_name]. Or else…"

    sophie "I understand, Daddy. I promise you, I'll do anything you tell me."

    mc "Good. And you-"

    mc "Maria, if you so much as slow me down… You can't imagine what I'm capable of."

    maria "I want to survive this place just as much as you."

    maria "You may have your little girl here, but mine is at home. Waiting for me."

    mc "All right…"

    mc "Let's move."

    jump chapter07_ext_city_noon_2

label chapter07_ext_city_noon_2:

    scene vn_ep7_42 with fast_dissolve

    sophie "So… What should I be looking for?"

    mc "Anything that feels out of the ordinary. Trust your gut."

    sophie "Trust my gut…"

    maria "{a=call:ch7_trans_22}Si, chica.{/a} Your gut will keep you alive out here."
    if False:
        label ch7_trans_22:
            maria "Yes, girl. Your gut will keep you alive out here.{fast}"

    sophie "(But what if my gut is telling me-)"

    mc "[sophie_name], eyes up. I need you here, with me."

    sophie "Yes, Daddy. Sorry."

    mc "Remember what I said. Stay focused. Or you'll end up dead."

    sophie "Mmmhmmm."

    scene vn_ep7_43 with fast_dissolve

    maria "Que pasa?"

    mc "I don't know… Something's changed."

    sophie "Huh?"

    mc "I can feel it… I-"

    mc "Get into that alley. Now."

    sophie "But-"

    mc "What did I say!? Now!"

    scene vn_ep7_44 with fast_dissolve

    mc "Shit."

    maria "Like I said, chica. Good instincts will keep you alive."

    maria "And it seems your padre has good instincts."

    mc "Quiet."

    unk "Here kitty, kitty, kitty!"

    unk "Come out to plaaaaaay!"

    mc "We need to find somewhere to hide."

    unk "We promise we only want to play with you pussy cat!"

    mc "(I wonder if they're talking about the woman from before…)"

    sophie "What should we do?"

    if sophie_violent >= 4:

        sophie "You can kill them, Daddy."
    else:


        sophie "Can you fight them?"

    mc "No. Three on one is already bad odds. If there are more lurking around town…"

    mc "(And I have a bad feeling that there are {i}a lot{/i} more…)"

    mc "It's not an option."

    mc "Head down the alley. See there's anyone else. And look for a place for us. We need to be indoors. Somewhere we can defend."

    sophie "Okay."

    mc "And remember, quiet."

    sophie "Uhm… Okay, Daddy…"

    mc "[sophie_name]?"

    sophie "Yeah?"

    mc "Who's my brave girl?"

    sophie "..."

    sophie "I am."

    mc "You can do this. Now go."

    scene vn_ep7_45 with fast_dissolve

    mc "(So they did have a scout watching us.)"

    maria "What do you see?"

    mc "That they're smart."

    maria "{a=call:ch7_trans_23}Qué quieres decir?{/a}"
    if False:
        label ch7_trans_23:
            maria "What do you mean?{fast}"

    mc "They had a scout watching us. They must have gone back and told their main group."

    mc "(Or that woman in the building was actually a spy…)"

    if noah_violent >=5:

        mc "(I should have killed her when I had the chance.)"
    else:


        mc "(I need to be more careful. Another amateur mistake letting her slip out like that.)"

    maria "We may be in more trouble than we had thought."

    mc "\"We\"?"

    maria "I could have run a half dozen times by now."

    if ep06_sex == True:

        maria "And Lord knows, I'd rather be anywhere than with a bastard like you."

    maria "But I know now, that my best odd of survival, is with you."

    mc "Good."

    mc "To be clear, that means you listen to everything I say."

    mc "{i}Everything.{/i}{w} Comprende?"

    mc "Because I have no problem putting you down if you pose a threat to me and my daughter."

    maria "{a=call:ch7_trans_24}Si. Comprendo.{/a}"
    if False:
        label ch7_trans_24:
            maria "Yes. I understand.{fast}"

    mc "Good."

    scene vn_ep7_46 with fast_dissolve

    sophie "Everything looks clear, Daddy-o. And it looks like there's an open store across the street."

    mc "(Exposing ourselves in the open isn't a good option…)"

    unk "WHERE ARE YOU ITTY BITTY PUSSSSSSY CAT!!!"

    mc "(But I don't think we have any other choice.)"

    mc "Lead the way, [sophie_name]."

    scene vn_ep7_47 with fast_dissolve

    pause 1.0

    jump chapter07_int_abandoned_store_noon

label chapter07_int_abandoned_store_noon:

    scene vn_ep7_48 with fast_dissolve

    sophie "Are you checking to see if anyone saw us?"

    mc "I am."

    mc "(But it didn't feel like anyone was watching us… Which makes me nervous.)"

    sophie "Are we safe here?"

    mc "(Oh, [sophie_name]…)"

    mc "[sophie_name]. While we're here… Nowhere is safe. Ever."

    sophie "I…"

    scene vn_ep7_49 with fast_dissolve

    mc "But, knowing that makes you safer. You can be prepared for everything to go wrong."

    mc "Like the people out there, right now. Going store to store, looking for whomever."

    mc "They think they're safe. They think they have power in numbers, backup is just around the corner."

    mc "But that false sense of security makes them vulnerable. Makes them lazy."

    sophie "Okay, Daddy…"

    sophie "What are we going to do?"

    maria "{a=call:ch7_trans_25}Si,{/a} I am very curious as to what is next."
    if False:
        label ch7_trans_25:
            maria "Yes, I am very curious as to what is next.{fast}"

    scene vn_ep7_50 with fast_dissolve

    mc "We'll wait for dusk. Try and sneak out of the town. We can't risk a head on assault with them. Too many unknowns."

    sophie "And we still need to rescue Zarja…"

    mc "That too. And we can't do that if we're dead."

    mc "We'll wait here for awhile. When the sun starts to get low, we'll move out. I can take the first watch, then you can take over for me [sophie_name]."

    maria "And me?"

    mc "Don't give me any reason to get rid of you."

    scene vn_ep7_51 with fast_dissolve

    mc "(We just need a little good luck…)"

    jump chapter07_int_abandoned_store_dusk

label chapter07_int_abandoned_store_dusk:

    scene vn_ep7_52 with fade

    mc "(Looks like our luck held…)"

    mc "(But it's been too quiet out there.)"

    mc "(They're organized, whoever they are. Strategic. Someone smart must be pulling the strings.)"

    mc "(We need to get out of here. The sooner the better.)"

    mc "[sophie_name], wake up."

    sophie "Mmmrmmm?"

    mc "Come on, up and at 'em."

    sophie "I'mawake, I'mawake. Ipromise…"

    scene vn_ep7_53 with fast_dissolve

    mc "[sophie_name], we have to get moving."

    sophie "Mmmm, Daddy…"

    scene vn_ep7_54 with fast_dissolve

    sophie "Daddy! I, uhm, I'm awake for real now."

    mc "Wow, you managed to sleep, and keep your pants on."

    sophie "I, uhm, uhhhhh-"

    mc "On your feet, it's time to get moving."

    scene vn_ep7_55 with fast_dissolve

    sophie "(Oh my God… The way Daddy put his hand on my face…)"

    sophie "(It felt like electricity was shot through my body. Every hair on my body was standing up…)"

    sophie "(And I think I… I'm a little… Wet.)"

    sophie "(Stop it, [sophie_name]! It's just the period hormones. That's it.)"

    mc "[sophie_name], you ready?"

    sophie "Uhm, yep! I'm good to go."

    scene vn_ep7_56 with fast_dissolve

    mc "Stay close, move quick and quiet. If I say something, do it. No question. Otherwise, no talking. Only hand signals. Hopefully we can make it out of town without incident."

    sophie "Yes, Daddy."

    maria "{a=call:ch7_trans_26}Si.{/a}"
    if False:
        label ch7_trans_26:
            maria "Yes.{fast}"

    mc "All right. Let's move out."

    jump chapter07_ext_city_dusk

label chapter07_ext_city_dusk:

    scene vn_ep7_ext_city_dusk_57 with fast_dissolve

    mc "(Still quiet…)"

    mc "(Unnervingly quiet…)"

    mc "(I can feel someone, lurking in the city. This whole place is a death trap.)"

    scene vn_ep7_ext_city_dusk_58 with fast_dissolve

    mc "(So far our luck is holding though.)"

    mc "(Which is good.)"

    mc "(Sophie's been holding up well.)"

    if ep07_peek == True:

        mc "(Which shouldn't surprise me. She is a woman now…)"

        mc "(A beautiful, grown up woman…)"
    else:


        mc "(Which is good. She's a strong, young woman. Her mother has done a great job raising her while I've been gone.)"

    mc "(Christ, I'm getting distracted. I can't afford that right now.)"

    mc "(I need to do something about [sophie_name]. I can't keep letting my mind wander like this.)"

    mc "(Something needs to give.)"

    mc "(But that's a problem for later, right now-)"

    scene vn_ep7_ext_city_dusk_59 with fast_dissolve

    sophie "What is it, Daddy?"

    maria "{a=call:ch7_trans_27}Puta?{/a}"
    if False:
        label ch7_trans_27:
            maria "Fucker?{fast}"

    mc "Quiet."

    mc "..."

    mc "..."

    mc "Get inside, now."

    scene vn_ep7_ext_city_dusk_60 with fast_dissolve

    pause 1.0

    jump chapter07_abandoned_place_dusk

label chapter07_abandoned_place_dusk:

    scene vn_ep7_abandoned_place_dusk_61 with fade

    maria "Que esto?"

    mc "..."

    unk "WE KNOW YOU'RE OUT THERE PUSSY, PUSSY, PUSSY CAT!"

    maria "{a=call:ch7_trans_28}Mierda.{/a}"
    if False:
        label ch7_trans_28:
            maria "Shit.{fast}"

    maria "Do you think they saw us?"

    mc "I don't know."

    mc "I think they post lookouts around the city. So it's possible."

    unk "COME OUT TO PLAAAAAYYYYYY!!!"

    mc "But they seem to be on the prowl. I think we're safe. For now."

    sophie "Uhm… Daddy?"

    mc "If they were coming for us, I think they'd be silent. They seem like stalkers, not like fighters."

    maria "Give me a weapon."

    mc "Absolutely not."

    maria "I can help. I can fight."

    mc "Yeah, and you can slit my throat in my sleep."

    sophie "Daddy?"

    mc "What?"

    sophie "We're not alone in here."

    scene vn_ep7_abandoned_place_dusk_62 with fast_dissolve

    elsje_unk "No sudden moves."

    scene vn_ep7_abandoned_place_dusk_63 with fast_dissolve

    mc "You're in charge here. Whatever you say."

    elsje_unk "You with them?"

    sophie "Does it look like we're with them?"

    mc "Effy, quiet."

    sophie "Sorry…"

    elsje_unk "You didn't answer my question."

    mc "No, we're not with them."

    elsje_unk "What are you doing here?"

    mc "Scavenging for supplies."

    sophie "And clothes."

    mc "Effy!"

    maria "Effy? I thought her name was [sophie_name]?"

    scene vn_ep7_abandoned_place_dusk_64 with fast_dissolve

    elsje_unk "Fake name? Why are you lying."

    mc "(Fucking Maria…)"

    mc "It's… A habit."

    elsje_unk "I heard her call you \"Daddy\". This some kind of weird sex thing you got going?"

    mc "No. She's my… Daughter."

    elsje_unk "Bullshit."

    mc "Honest truth."

    elsje_unk "What, they get lazy with the Americans? Just visit one house and grab everyone there?"

    mc "She's from Britain."

    elsje_unk "The odds of them taking you both, from different countries…"

    mc "I know."

    elsje_unk "I don't believe you."

    mc "I understand. But it's the truth."

    elsje_unk "What about her? Why is she tied up?"

    mc "She tried to kill us."

    elsje_unk "Then why is she still alive?"

    mc "She has use to me alive."

    elsje_unk "..."

    elsje_unk "I don't like-"

    unk "PUUUUSSSSSSY, PUUUUSSSSSSYYYYY, PUUUUUUSSSSSSSSSY CAAAAAAAAAT!"

    mc "Quick, get down!"

    scene vn_ep7_abandoned_place_dusk_65 with fast_dissolve

    mc "..."

    elsje_unk "..."

    mc "..."

    scene vn_ep7_abandoned_place_dusk_66 with fast_dissolve

    mc "He's moved on. We're good."

    scene vn_ep7_abandoned_place_dusk_67 with fast_dissolve

    mc "You can't send us back out there."

    elsje_unk "You can't stay here."

    mc "Seems we've reached an impasse."

    mc "Look, we're trying to leave town. And I would guess you and that boy are too."

    elsje_unk "..."

    mc "We're all trying to do the same thing. Together, our odds are better."

    elsje_unk "..."

    mc "I'm [mc_name]. You already know this is [sophie_name]. And this is Maria."

    elsje_unk "Are those your real names this time?"

    mc "Yes."

    elsje "I am Elsje. This is Bjorn."

    mc "Good to meet you both."

    elsje "I do not know if it is or not."

    mc "Understandable."

    mc "Look, as soon as we get out of town, we can go our separate ways. Hell, in the morning, we can go."

    mc "But I'm going to guess the patrols get a lot worse at night."

    elsje "..."

    mc "We'll hunker down, and figure it out tomorrow. I promise."

    mc "[sophie_name], I'll take the first watch. You try and get some sleep, okay?"

    elsje "I shall join you."

    mc "Naturally."

    elsje "There is some space in the back. More hidden. [sophie_name], you can join Bjorn back there. And Bjorn?"

    bjorn "Ya?"

    elsje "If there is trouble."

    bjorn "Ya."

    scene vn_ep7_abandoned_place_dusk_68 with fast_dissolve

    mc "It's going to be a long night…"

    elsje "You don't even yet know…"

    jump chapter08
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
