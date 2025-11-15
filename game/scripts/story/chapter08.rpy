image vn_ep8_41_anim_0_7 = Movie(play="/images/chapter_8/vn_ep8_41_anim_0_7.webm", start_image="/images/chapter_8/vn_ep8_41_anim.webp")

image vn_ep8_41_anim_1_5 = Movie(play="/images/chapter_8/vn_ep8_41_anim_1_5.webm", start_image="/images/chapter_8/vn_ep8_41_anim.webp")

label chapter08:
    scene vn_ep8_1 with fade

    mc "..."

    elsje "..."

    mc "..."

    elsje "..."

    elsje "I am impressed that you were able to live through entering the city."

    mc "Thanks. It's more impressive that you've been surviving here."

    elsje "Mmm… I do not know if I would call it surviving. Hiding, yes."

    mc "In my experience, those are often one in the same."

    elsje "Yes. You have experience, that is for certain. Are you a soldier?"

    mc "..."

    elsje "This is what I thought. Noone withstands having a knife in their face and being unaffected, unless they have experienced it once before."

    mc "How do you know that I'm not in shock? Or that in my old life I got held at knifepoint before?"

    scene vn_ep8_2 with fast_dissolve

    elsje "Because you have been thinking of the best way to kill me since you entered this store."

    mc "Seems I'm not the only one that's had some training."

    elsje "You are correct. My husband… He is somewhat paranoid. He wanted me to be prepared for anything."

    elsje "It seems… He was not wrong."

    mc "Which of the Baltic Islands are you from?"

    elsje "Finland."

    mc "Same with the boy?"

    elsje "Yah, he-"

    unk "FOOOOOUND YOOOOU PUSSSSYCAT!"

    scene vn_ep8_3 with fast_dissolve

    unk "{a=call:ch8_trans_0}Mẹ kiếp, đồ con lợn bẩn thỉu!{/a}"
    if False:
        label ch8_trans_0:
            unk "Fuck you, you dirty pig!{fast}"
            return

    unk "Shut the FUCK UP!!! GUYS!!! I FOUND HER!!! LOOKS LIKE WE GET TO HAVE SOME FUN TONIGHT!!!"

    unk "{a=call:ch8_trans_1}Hãy để tôi đi!{/a}"
    if False:
        label ch8_trans_1:
            unk "Let me go!{fast}"
            return

    elsje "It seems as though our luck is holding. For the moment."

    scene vn_ep8_4 with fast_dissolve

    elsje "What is troubling you."

    mc "That woman. She never stood a chance."

    elsje "How do you know this?"

    mc "We… Saw her earlier. She was in no way in fighting condition."

    mc "If that's who they've been looking for, that confirms what I thought."

    elsje "That these beasts are not fighters, yes?"

    mc "I wasn't going to say it so poetically, but yeah. They're stalkers. Not here for the fight, just for the thrill of killing another person."

    elsje "This is a correct assumption."

    mc "How have you two survived here the last… Jesus, it's only been a week."

    elsje "I feel the same."

    elsje "We have been lucky. It seems that this area is popular for a beginning point. There were many people left here, and these… Animals have decided to pick the weak off first."

    elsje "We have been lucky in our ability to hide from them. But I fear that with each passing person, our luck slowly dwindles."

    mc "In my experience, you're not wrong."

    scene vn_ep8_5 with fast_dissolve

    mc "What's the story with you and the boy?"

    elsje "I can ask the same of you and your companions. It is strange to be here with your daughter. And… Wife?"

    mc "No. Not my wife. She is a… It's a long story."

    elsje "It is going to be a long night."

    mc "Maria… All you need to understand is that Maria is helping us now."

    elsje "Being a bound woman does not usually mean helpful."

    mc "What can I say. I have trust issues."

    elsje "This much is plain."

    mc "So, you and the boy. What's the story."

    elsje "On day two… Or maybe day three, I do not know. It all blends together. I stumbled upon a man who had cornered Bjorn."

    elsje "I heard him screaming in Finnish, so I had to intervene. He is from a small fishing village. Confused, scared, alone. I offered to travel with him. To… Protect him, as best I can."

    mc "I understand."

    elsje "I had assumed, you being a father."

    elsje "I cannot fathom the fear you must have, being here with your daughter."

    mc "..."

    elsje "I think it will be good for Bjorn, as well as your daughter, to be together. Even if we must part ways."

    mc "Yeah, you think so."

    elsje "I do. It is good for the young ones to have company their own age. To be able to see youth given a moment to be innocent and carefree in this misery."

    mc "..."

    mc "([sophie_name] hanging out with a boy her own age… I think…That'll be good for her.)"

    if noah_corrupt >= 8:

        mc "(Then why does it make me angry that she's around him?)"
    else:


        mc "(She could use a break from Violation Nation.)"

    mc "So, you and Bjorn have been here since the beginning?"

    elsje "Yah."

    mc "What tactical information do you have of the area?"

    elsje "Tactical? This word escapes me."

    elsje "Oh, {a=call:ch8_trans_2}taktisk.{/a} Tactical. I do not know if that is what I would say it is."
    if False:
        label ch8_trans_2:
            elsje "Oh, tactical.{fast} Tactical. I do not know if that is what I would say it is."
            return

    elsje "We have been trying to survive, not gather intelligence."

    mc "It seems like it's hard to survive here. Why not leave."

    elsje "We had this thought. We worked our way towards the edge of the city, and so had others. But, the animals, they expect this. Their patrols on the border are often, and thorough."

    elsje "It is difficult to escape this way. We have been trapped."

    mc "Then why was it so easy for us to walk in?"

    elsje "You cannot trap the mouse that does not walk towards the trap."

    mc "Trap… That's what this place has felt like ever since we walked in. That's the word I haven't been able to think of."

    elsje "Yes. It is the most appropriate word for our situation."

    elsje "Maybe not yours, however. It is… Quite odd that you are here with your daughter."

    mc "Uh huh."

    elsje "What do you believe the odds of such a thing happening are?"

    mc "Non-existent."

    elsje "This is my conclusion as well."

    mc "..."

    mc "The only explanation that makes sense is that the two of us being together was planned. I'm not sure by who, or why, but it's the only thing I can come up with."

    elsje "Yes. This is plain."

    scene vn_ep8_6 with fast_dissolve

    elsje "I must sleep. I have spent too many nights guarding us from becoming prey."

    mc "You suddenly trust me?"

    elsje "No. But I am but a little fish in the pond you swim, and you have sharks looking for you. It would not be in your best interest to kill me."

    elsje "That, I can trust."

    mc "You make a good point there."

    elsje "Wake me, if you get tired. Or, Maria, your not wife. Try to sleep."

    mc "Maybe."

    elsje "If we are to leave this place, we will both need to be in our best condition."

    call title (8) from _call_title_8

    scene vn_ep8_7 with fast_dissolve

    elsje "Did you get any sleep?"

    mc "Two or three hours. I had Maria keep watch."

    elsje "And you awoke without a slit throat."

    mc "I know, I'm shocked."

    elsje "Maybe it is time for you to be more trusting."

    mc "Funny thing to say in Violation Nation."

    elsje "Speaking of trust, I should not be as surprised to see you have looked through my things."

    mc "No, you shouldn't be."

    mc "But, I have to say, I approve of your choice of paper."

    elsje "It is all I can find here. I must make do with the materials at hand."

    mc "Outside of that, this is great intel. You seem to have tracked their movements, gotten rough ideas of their patrol times, know where their main base of operations is…"

    mc "And you made it sound like you hadn't done any of that."

    elsje "I must keep a few things close to the chest."

    mc "Uh huh. All in all, this is quite impressive though, Elsje."

    elsje "Thank you. I think my husband would be proud to see how I have used my skills here."

    mc "I think so too."

    scene vn_ep8_8 with fast_dissolve

    mc "But looking at this, I can't help but to wonder why you haven't escaped yet."

    elsje "There is the unknown of what lies beyond this city. I have been able to see some of it, but I worry there may be another outpost just past their patrols. I see some of the men go outside of the city, but I do not know to where."

    mc "Hmm…"

    elsje "What do you think?"

    mc "I think… I need to examine this map more."

    mc "And that maybe it's time to get everyone up. We have the day to plan, and tonight, we leave."

    elsje "I like this thinking."

    scene vn_ep8_8b with fast_dissolve

    mc "[sophie_name]. Rise and shine."

    scene vn_ep8_9 with fast_dissolve

    pause 0.5

    scene vn_ep8_10 with fast_dissolve

    sophie "'Mmmmup!"

    mc "Get out here. We need to get started on our day."

    sophie "I'll be right there!"

    sophie "(Bollocks. I must have spaced last night and taken my jeans off. Again. If Daddy came back here and saw me…)"

    sophie "(He would be furious.)"

    sophie "(Especially because I'm sleeping next to a boy…)"

    sophie "(A handsome boy...)"

    scene vn_ep8_11 with fast_dissolve

    sophie "(A boy I don't really know… Even if he is handsome, he's not… And…)"

    sophie "(He wouldn't be able to keep me safe… Like Daddy…)"

    sophie "(What am I thinking? Why am I thinking like that? We can't, we shouldn't…)"

    mc "[sophie_name], don't make me come drag you out of bed."

    sophie "I'm coming, Daddy! No need to come back here and drag me anywhere!"

    sophie "(Unless…)"

    sophie "([sophie_name]! Knock it off! Get your pants on before you have a bigger problem on your hands.)"

    scene vn_ep8_12 with fast_dissolve

    maria "What's going on? We are dragging someone somewhere?"

    mc "It's the only threat that gets [sophie_name] out of bed."

    maria "Ahh, {a=call:ch8_trans_3}comprendo.{/a} Why not yell for her? That works well for my child at home."
    if False:
        label ch8_trans_3:
            maria "Ahh, I understand.{fast} Why not yell for her? That works well for my child at home."
            return

    mc "Loud noise means attention. Attention from anyone who can hear us, and we don't know who can all hear us right now."

    maria "{a=call:ch8_trans_4}Si, comprendo, comprendo.{/a}"
    if False:
        label ch8_trans_4:
            maria "Yes, I understand, I understand.{fast}"
            return

    mc "That's something I should be teaching [sophie_name] as well. Quiet is alive, loud is dead."

    scene vn_ep8_13 with fast_dissolve

    maria "What do you have here? A map of the city?"

    mc "Uh huh."

    maria "Have you already scouted this whole place?"

    mc "No. Elsje did. She and Bjorn have been in this small city since the start."

    maria "Aye - this is a rough place to be when things begin."

    mc "I agree. She's tenacious, and smart."

    maria "Are you sure you can trust her? This map? What if she is like a spy for the unsuspecting. A lure to drag smart survivors like you into their nest?"

    mc "Maybe. Maybe not. Hell, I'm not even sure I can trust you, yet."

    maria "Oi, papi, I'm hurt by your words!"

    mc "Yeah, yeah. Either way, it's not like we have much choice. Knowing this much already about the town, she'll make getting out of this place a lot easier."

    maria "Oh, she better be careful."

    mc "Yeah? Why's that."

    maria "If you have a use for someone, they tend to end in a binding."

    mc "That's not true. She hasn't tried to kill me."

    maria "Yet."

    mc "Fair enough."

    mc "I also appreciate you deciding not to kill me last night."

    maria "Who is to know? Maybe I am waiting for a more advantageous moment to strike. Like the viper in the bush."

    mc "And that's why you're still tied up."

    maria "{a=call:ch8_trans_5}Puta madre.{/a}"
    if False:
        label ch8_trans_5:
            maria "Mother fucker.{fast}"
            return

    mc "Yeah, I know."

    scene vn_ep8_14 with fast_dissolve

    maria "..."

    maria "Hmm. These routes are very coordinated."

    mc "They are."

    maria "From what I have seen, the men on the street are wild and savage."

    mc "Yeah, and?"

    maria "It would suggest leadership, no?"

    mc "It would… Wouldn't it?"

    mc "(How did I miss that?)"

    maria "If we must fight, killing the leader will most likely end-"

    mc "With the group falling apart and running away. Yeah, that's good…"

    mc "We are going to try and escape without violence though."

    maria "No violence, from you?"

    if ep06_sex == True and noah_kills >= 3:

        maria "A man who killed most of the people I have known here before forcing himself on me?"

        mc "Mind yourself. I will do it again if you need to be taught a lesson."

    elif ep06_sex == True and noah_kills <= 3:

        maria "A man who bent me over and forced himself onto me?"

        mc "Mind yourself. I will do it again if you need to be taught a lesson."

    if ep06_sex == False and noah_kills >= 3:

        maria "A man who killed everyone I had met since coming here?"

        mc "I did what was required to survive."
    else:


        maria "A warrior and soldier, and no violence?"

        mc "Yeah, I know. But I'm trying something different."

    maria "Anyway. I agree that we should leave. {a=call:ch8_trans_6}Rapido.{/a}"
    if False:
        label ch8_trans_6:
            maria "Anyway. I agree that we should leave. Rapidly.{fast}"
            return

    mc "Yeah. That's the plan. As soon as-"

    scene vn_ep8_15 with fast_dissolve

    mc "There she is, sleeping beauty."

    sophie "G'mornin'."

    mc "You manage to get some shut eye in?"

    sophie "Uh huh."

    maria "Bien. It is good to rest."

    sophie "Yeah. I wouldn't mind resting some more."

    mc "We will. As soon as we put this place behind us."

    sophie "Okay, okay… What're you looking at?"

    mc "It's a map-"

    elsje "That your father stole from my backpack while I slept."

    sophie "Daddy!"

    mc "Details. What's important is that I think I've found a route to get out of the city."

    scene vn_ep8_16 with fast_dissolve

    elsje "Are you thinking of going through the south corridor?"

    mc "I am. That's where the patrols have been the most inconsistent. And will probably give us our best shot."

    elsje "There is another important factor. I believe they have another safe house outside of their base where they store supplies. Food, water, weapons. The man who return from these patrols often have large bags with them."

    mc "Hmmm. Smart. Having a separate cache from your main base in the event things get FUBAR'ed."

    mc "(It's too smart for a bunch of wreckless thugs going building to building…)"

    elsje "What is this word, fubar?"

    mc "It's an acronym. In the military back home it's an expression for when things go bad."

    elsje "Ahh, yes."

    elsje "But, going this way should bring us past their supply cache. Here we can attempt to replenish what we have, before continuing our journey."

    maria "Do you know where the supplies are?"

    elsje "Roughly."

    maria "I don't like it… And we do not know if they have guards, or a second camp…"

    maria "And you said the patrols are inconsistent. How do we know we'll get a big enough window to escape? Or to loot these hidden supplies?"

    mc "We'll have to create some kind of diversion."

    maria "It looks like this corridor is difficult to travel. Maybe we make it harder for them to get back there?"

    mc "That's a good idea… Probably the easiest thing to do."

    elsje "I also know that this is the furthest point from their base. I have seen some of the animals taking extra time to search these areas."

    maria "It could be risky, but we can leave some things in a few of the buildings to make them believe someone is there?"

    elsje "Yah, I've thought of that as well. However, it will make them more suspicious."

    elsje "Suspicion is danger. I do not know if the risk is worth the reward."

    mc "I…"

    menu:
        "Agree with Maria"(wt="Opens a Maria scene"):
            $ ep08_maria = True

            mc "Agree with Maria. Anything we can do to buy us some time would be good."
        "Agree with Elsje"(wt="Opens a Elsje scene"):

            $ ep08_maria = False

            mc "I think Elsje is right. It's not worth the risk. If they start looking harder, they might realize it's a diversion and come running even faster."

    mc "Either way, we need to come up with a plan. The longer we're here, the more danger we're in."

    elsje "I am in agreement."

    maria "{a=call:ch8_trans_7}Yo también.{/a}"
    if False:
        label ch8_trans_7:
            maria "Me too.{fast}"
            return

    elsje "I will go and get Bjorn. He should be here as well."

    scene vn_ep8_17 with fast_dissolve

    pause 0.5

    scene black_screen with dissolve

    pause 0.5

    scene vn_ep8_18 with fade

    mc "All right. Is everyone clear on the plan?"

    elsje "Yah."

    bjorn "Yah."

    maria "{a=call:ch8_trans_8}Si.{/a}"
    if False:
        label ch8_trans_8:
            maria "Yes.{fast}"
            return

    sophie "..."

    mc "[sophie_name]?"

    sophie "I… Could you go through it one more time, Daddy?"

    mc "Yeah, I can do that baby girl. Plus, it never hurts to go over the plan more than you need to."

    mc "First, we're going to wait for the sun to go down a little bit more. Then we-"

    unk "BOOOOSSSSSS! WE HAVEN'T CHECKED THIS ONE!"

    scene vn_ep8_19 with fast_dissolve

    maria "Mierda!"

    mc "Hide! Quick!"

    scene vn_ep8_20 with fast_dissolve

    mc "(Shit, where is she going!?)"

    mc "(You shouldn't split up like this, [sophie_name]!)"

    scene vn_ep8_21 with fast_dissolve

    unk "YO, YOU SEE ANYTHING IN THERE!?"

    unk "NAH. NOTHING."

    scene vn_ep8_22 with fast_dissolve

    unk "DEFINITELY PEOPLE STAYING HERE THOUGH."

    unk "Man, you don't need to yell. I'm in the doorway."

    unk "Oh shit, sorry."

    unk "Definitely looks like people are crashing here though."

    unk "Yeah, there's a back room. Probably where they're hiding."

    mc "(Fuck, [sophie_name]! Please tell me you hid well…)"

    scene vn_ep8_23 with fast_dissolve

    unk "Now, where the hell are you…"

    unk "Anything?"

    unk "Not yet. But someone is definitely staying here."

    unk "Then they have to be around somewhere, right?"

    unk "Ri-"

    scene vn_ep8_24 with fast_dissolve

    unk "Gotcha."

    scene vn_ep8_25 with fast_dissolve

    unk "Lookie what I found!"

    sophie "Let me go!!!"

    mc "([sophie_name]!!!)"

    scene vn_ep8_26 with fast_dissolve

    unk "Oh hell yeah! GUYS, WE GOT SOME MORE!"

    mc "(Fuck, Maria's right… It sounds like there's a raiding party out there… I don't know if I could talk them all on…)"

    sophie "Please! Let me go!"

    unk "Shut the fuck up, bitch!"

    mc "(I am going to kill this mother fucker.)"

    unk "Come on, let's get these two little pussy cats back to base! I got a feeling Johan is going to put these two up on the stage!"

    mc "(Johan… Sounds like I know who the leader is now.)"

    scene vn_ep8_27 with fast_dissolve

    mc "(Fuck. Fuck, fuck, fuck.)"

    maria "Do you think… They are gone?"

    mc "We should stay hidden for a while longer. They may have someone watching the building."

    elsje "They took Bjorn…"

    maria "And [sophie_name]."

    mc "..."

    maria "[mc_name]?"

    mc "..."

    elsje "They took Bjorn…"

    maria "[mc_name], what are we going to do?"

    mc "We're going to change our plan. We're not escaping anymore. We're going to rescue Bjorn and [sophie_name]."

    elsje "They-"

    mc "You need to snap out of it, Elsje."

    elsje "..."

    elsje "Yes, I am sorry… I…"

    mc "I understand. But we need to do move. If we hesitate, that's it for the kids."

    elsje "You are correct."

    elsje "What do you propose?"

    mc "Have you seen their base?"

    elsje "No."

    mc "Then that's what we need to do first."

    maria "Then let us go!"

    mc "No, Maria. You need to stay here. On the off chance [sophie_name] and Bjorn escape, this will be their first stop."

    maria "... If you say so."

    mc "I do."

    scene vn_ep8_28 with fast_dissolve

    mc "You know this city better than me. You take point."

    elsje "Yah. Follow me."

    mc "And Maria?"

    maria "Yes?"

    mc "Stay safe."

    scene vn_ep8_29 with fast_dissolve

    pause 0.5

    scene black_screen with dissolve

    pause 0.5

    scene vn_ep8_30 with fade

    elsje "I knew this is where they came from, but did not realize they were underground."

    mc "Yeah… This makes everything just that much harder."

    elsje "What are we going to do?"

    mc "I don't know… Watch for now. Maybe there's something we're not seeing quite yet."

    elsje "Okay…"

    elsje "We must save them. The both of them."

    mc "We will."

    elsje "Good. Bjorn has… Become special to me."

    mc "Oh, is there something…"

    elsje "No. Nothing like that. Bjorn is… I must think of the word."

    elsje "Back in Finland, me and my husband… We tried for many years to have a baby."

    elsje "We are not sure if it is he or I, but so far, it has been… difficult to bear a child."

    elsje "We have both wanted such a thing for so long… Now it feels like a distant dream."

    elsje "I do not know, but Bjorn has become the son I never got to meet."

    mc "..."

    mc "We had troubles too. [sophie_name] was a gift me and my ex never expected."

    elsje "Divorced?"

    mc "Yeah."

    elsje "It is the way of the world now."

    mc "That it is…"

    elsje "I am sorry to hear it though. What caused the rift between you two?"

    mc "I was deployed. It was… harder on her than she expected."

    elsje "It is a selfless act to go to war."

    mc "I… Sure. Selfless."

    elsje "My husband is… difficult in the best of times. I can understand why it is better to be apart, than together."

    mc "That's how it was with us."

    mc "Things got better after we split up. I think it gave [sophie_name] some level of normal."

    mc "But, that's in the past. Right now, we need to think of how we're going to get Bjorn and [sophie_name] back."

    elsje "Yes…"

    scene vn_ep8_31 with fast_dissolve

    mc "They lack discipline. Which is good for us."

    elsje "It does not change the fact that they are somewhere we cannot see."

    mc "But them being undisciplined means that these are probably the only guards. Once we're past them, there won't be anyone waiting for us."

    elsje "This is a fact you do not know. You cannot see."

    elsje "For that matter, we do not even know if they are there."

    mc "That's… true. But I don't know what other options we have."

    mc "We can try and storm them, but we don't know how many there are."

    mc "Unless you've been keeping track."

    elsje "It is difficult. The largest grouping I have seen is five. But they are all too similar to distinguish between."

    mc "Five, plus a leader. That's manageable, if it's not much more then that."

    mc "Have you seen Johan?"

    elsje "Until today, I did not know his name. But no, I don't believe I have."

    elsje "Most of our watching has been done at a distance. We did not wish to get to close to harm."

    elsje "Like this…"

    mc "Like you said. Our luck was going to run out eventually."

    scene vn_ep8_32 with fast_dissolve

    mc "What are the odds there's another egress point?"

    elsje "Egress? I do not know this word."

    mc "Sorry, entry point. Another way to get down there."

    elsje "It is possible, but to find it will take time I fear we do not have."

    mc "Hmmm. It also wouldn't make sense to go underground if there was more than one way to get to their base."

    mc "Have you thought of trying to sneak in dressed as one of the raiders?"

    elsje "That is a new idea… But how do we capture one? Get his clothes?"

    elsje "And that is not even the hard part. We need a name, idiom… Again, time we do not have."

    mc "Goddamnit."

    mc "Time. The real enemy, fucking time."

    mc "So rarely too much, always never enough… Fuck."

    elsje "I have no ideas."

    mc "I… I don't either. Shit."

    mc "(Shit, shit, shit…)"

    mc "I guess all we can do is wait… Watch… Pray."

    elsje "That is the way of this place, it seems. It is all I have done for the last week."

    mc "We should get Maria. The odds of them escaping are… Unlikely. Just a dream…"

    elsje "I will stay and watch. Hope that something reveals itself."

    elsje "And to pray for our kids."

    scene vn_ep8_33 with fade

    pause 0.5

    scene black_screen with dissolve

    pause 0.5

    scene vn_ep8_34 with fade

    mc "Maria? Hello?"

    mc "..."

    mc "(Shit… Did she run off?)"

    mc "(I knew leaving her alone was a bad idea…)"

    scene vn_ep8_35 with fast_dissolve

    maria "You miss me, {a=call:ch8_trans_9}puta?{/a}"
    if False:
        label ch8_trans_9:
            maria "You miss me, fucker?{fast}"
            return

    mc "Uh huh, sure."

    maria "You thought I made a break for it, didn't you?"

    mc "Crossed my mind."

    maria "Really? Still think so lowly of me?"

    mc "No. But if I was in your shoes, I would think about it."

    maria "The difference, you wouldn't ever be in my shoes."

    mc "The old me, sure. Here… I've been different. I… I don't know."

    maria "It is obvious to me, not to you?"

    mc "..."

    maria "It is [sophie_name]."

    mc "(If only she knew…)"

    mc "(The conflicting feelings and fear I've had surrounding her…"

    mc "What do you mean?"

    maria "I heard you and Elsje talking. About you and [sophie_name] being here together, that something is wrong."

    maria "Whatever you are here for, they sent [sophie_name] to make you weaker."

    maria "She is meant to be a weight, to drag you down. To make you susceptible to pain."

    mc "..."

    maria "I say this not to hurt you-"

    mc "Then what the fuck are you trying to say, Maria."

    maria "That if this is her reason for being here, that you must find a way to combat it."

    mc "Yeah, maybe…"

    scene vn_ep8_36 with fast_dissolve

    maria "You are a protector. It is what you do."

    mc "..."

    maria "But even protectors need help."

    scene vn_ep8_37 with fast_dissolve

    maria "Let me help you."

    mc "Oh, so that's what the big speech was about."

    maria "{a=call:ch8_trans_10}Si.{/a}"
    if False:
        label ch8_trans_10:
            maria "Yes.{fast}"
            return

    mc "Why should I?"

    maria "How much more do I have to prove myself to you?"

    if ep06_sex == True:

        maria "I had the chance last night to kill the man who forced himself on me, but I did not."
    else:


        maria "I have had many chances to kill you, but haven't."

    maria "I am willing to go on a suicide mission to save your daughter."

    maria "Even now, I could have left. Made my own way. Escaped from you. But did not."

    maria "What else do you want from me?"

    mc "I can't trust you, Maria."

    maria "Why, [mc_name]?"

    mc "I… just can't."

    maria "Give me a chance to prove it to you."

    maria "I will do {i}anything{/i} to prove it to you."

    scene vn_ep8_38 with fast_dissolve

    mc "Why didn't you run."

    maria "{a=call:ch8_trans_10_2}Que?{/a}"
    if False:
        label ch8_trans_10_2:
            maria "What?{fast}"
            return

    mc "Why didn't you run? Last night, today. You've had enough chances. I've been… distracted. Why are you still here?"

    maria "I have a better chance with a {a=call:ch8_trans_11}cabron{/a} like you, than I do out there on my own."
    if False:
        label ch8_trans_11:
            maria "I have a better chance with a fucker{fast} like you, than I do out there on my own."
            return

    mc "Bull shit. I took away your weapon, I've kept you tied up, and I'm about to bring you on a suicide mission."

    mc "Why didn't you leave."

    maria "I told you-"

    mc "You're lying. I want the truth, Maria."

    maria "I…"

    maria "I am scared to be alone."

    maria "I want to survive this place… I want to see my daughter again."

    maria "A man like you can survive here. I… can not. I am the same as [sophie_name]. I may be able to kill a man, but I may also not… I am conflicted. You… have fortitude."

    if ep06_sex == True:

        maria "You may have even been the man to force himself on me, but in your own way, it was… Well, it was better than what I have seen some men do here."

        maria "Besides, I like it a bit rough."
    else:


        maria "You are strong, with the {a=call:ch8_trans_ojos_de_muerta}ojos de muerta.{/a} But you are not cruel, like many of the men I have seen here."
        if False:
            label ch8_trans_ojos_de_muerta:
                maria "You are strong, with the eyes of death. But you are not cruel, like many of the men I have seen here.{fast}"
                return

    maria "That is why I did not run."

    mc "..."

    scene vn_ep8_39 with fast_dissolve

    mc "(God, I hope I don't regret this…)"

    maria "Ahhh, {a=call:ch8_trans_11_2}libertad.{/a}"
    if False:
        label ch8_trans_11_2:
            maria "Ahhh, freedom.{fast}"
            return

    maria "Thank you."

    mc "If you give me any reason-"

    maria "I will not. In fact… I know how I can show you that I am willing to do anything."

    scene vn_ep8_40 with fast_dissolve

    maria "Use me. Clear your mind before we go and rescue your daughter."

    if ep08_maria == True:

        menu:
            "Let Maria give you a blowjob"(n="[mc_name] Corrupt +1"):
                $ noah_corrupt +=1
                $ ep08_blowjob = True

                mc "Maria, now isn't-"

                maria "Here, it never is the time. You must make it."

                maria "Now take your hard pollo, and shove it down my throat. If I threaten you in any way, you still have the knife, and I nothing."

                mc "..."

                maria "Trust me."

                scene vn_ep8_41 with fast_dissolve

                if ep06_sex == True:

                    maria "This time, I can appreciate you more. I can be whatever you need of me."
                else:


                    maria "I have wondered what you have had down there. I am happy that you do not disappoint."

                scene vn_ep8_41_anim_0_7 with fast_dissolve

                mc "(Fuuuuck, maybe I did need this.)"

                mc "Fuck, you're a greedy little cocksucker, aren't you?"

                maria "Uuuuack - guuuuack - guuuuack!"

                mc "Hard to talk with my dick down your throat, huh?"

                mc "Fuck, your throat must be made out of gold though! Jesus - this is great."

                mc "You hear that? Your little slutty throat feels great, Maria."

                scene vn_ep8_41_anim_1_5 with fast_dissolve

                mc "If I had known that you were going to give me a blowjob like this, I would have taken those bindings off a long time ago!"

                mc "(Man, she really meant anything!)"

                mc "Fuck, I'm getting close, Maria!"

                mc "Are you going to be good and swallow all of my cum?"

                mc "Because I think I'll have to punish you if you don't!"

                mc "Fuck, I'm cumming!"

                scene vn_ep8_42 with fast_dissolve

                mc "Get every drop! Don't let a single bit of my cum out."

                scene vn_ep8_43 with fast_dissolve

                mc "Good girl."

                maria "See, am I not better without the restraints?"

                mc "That remains to be seen. But we need to get going."
            "We don't have the time":

                $ ep08_blowjob = False

                mc "No matter how badly I may or may not want this, we need to get back to Elsje."

                maria "But-"

                mc "You said anything, right? Now do as I say and get up."

    scene vn_ep8_44 with fast_dissolve

    maria "Where is Elsje right now?"

    mc "Watching the raider camp."

    maria "Did you manage to see where they are keeping [sophie_name] and the other one?"

    mc "Bjorn?"

    maria "Si. Sorry, he has been very quiet."

    mc "(A lesson I wish [sophie_name] and Maria would learn…)"

    mc "Actually, we didn't. Bad news."

    maria "Why?"

    mc "Turns out their base of operations is underground."

    maria "Mierda."

    mc "Yeah. Mierda."

    maria "What is our plan?"

    mc "We don't have one."

    maria "What about… Finding another way in?"

    mc "We've already thought about it. The odds that there's another place to enter are slim."

    maria "..."

    maria "All we have our bad ideas, no?"

    mc "Right now, that's it. Yeah."

    maria "Mierda."

    mc "Maybe something has changed though. Only way to find out-"

    maria "-Is to go back. Lead the way."

    scene vn_ep8_45 with fast_dissolve

    pause 0.5

    scene black_screen with dissolve

    pause 0.5

    scene vn_ep8_46 with fade

    sophie "Why'd you take our clothes?"

    unk "Johan likes to meet all the prisoners like this."

    sophie "So, he's some kind of a perv?"

    unk "I'd watch your mouth, young lady. Because if you don't, he'll find a way to fill it."

    sophie "..."

    unk "Good. At least you're smart. Smarter than some of the other bitches we've found."

    scene vn_ep8_47 with fast_dissolve

    bjorn "Careful."

    sophie "..."

    bjorn "These men are… No longer men. They will hurt us. Badly."

    sophie "They won't get a chance."

    bjorn "I wouldn't be so sure…"

    sophie "My Daddy is going to come for us, just wait."

    sophie "He'll save us."

    bjorn "It is almost certain death to come for us."

    sophie "Not for my Daddy it isn't. Just wait, you'll see."

    unk "PIPE DOWN YOU TWO!"

    scene vn_ep8_48 with fast_dissolve

    unk "Or do I need to put something in your mouth so you can't talk!?"

    sophie "..."

    unk "One more fuckin' word and I'll do it. Understand?"

    sophie "..."

    unk "Good. Now come on. Johan is waiting for us."

    scene vn_ep8_48_2 with fast_dissolve

    pause 0.5

    scene black_screen with dissolve

    pause 0.5

    scene vn_ep8_49 with fade

    pause 0.5

    scene vn_ep8_50 with fast_dissolve

    elsje "You startled me. I was prepared to kill you."

    mc "Sorry, didn't want to accidentally draw any attention by warning you."

    elsje "We should come up with a system."

    elsje "It is good you are here now, Maria."

    maria "{a=call:ch8_trans_12}Gracias.{/a}"
    if False:
        label ch8_trans_12:
            maria "Thanks.{fast}"
            return

    mc "Any change?"

    elsje "Unfortunately, yes."

    mc "What did you see?"

    elsje "The savages returned with [sophie_name] and Bjorn."

    maria "How did they look?"

    elsje "They…"

    elsje "The savages took their clothes."

    maria "What?"

    elsje "Yah. I do not know why, but-"

    scene vn_ep8_51 with fast_dissolve

    mc "Whatever it is, it isn't good."

    elsje "Yah…"

    elsje "I've been thinking of a way to get in. If Maria and I-"

    mc "No."

    maria "What do you mean, no?"

    mc "Just that. No."

    elsje "If you-"

    mc "I'm not going to wait out here for some madman to… hurt our children."

    mc "(If this fucker lays one hand on my [sophie_name], I swear to god.)"

    if noah_corrupt >= 6:

        mc "(She's mine.)"
    else:


        mc "(She's my baby girl. I won't let anyone hurt her.)"

    elsje "There may be a madman, but another one will not help us."

    mc "I'm not a madman."

    mc "I'm a machine. Cold, calculating, efficient."

    elsje "But we know nothing about them. Their weapons, how many, fortifications-"

    mc "Have you been able to figure any of that out, sitting here and watching?"

    elsje "..."

    elsje "No."

    scene vn_ep8_52 with fast_dissolve

    mc "Then we have a new plan."

    maria "What, wait-"

    mc "I'm going to take this knife, and I'm going to in there and get our kids back."

    elsje "Wait, [mc_name]-"

    mc "If I don't come out in… Let's say an hour, most of them should be dead and it shouldn't be to hard to get them out."

    scene vn_ep8_53 with fast_dissolve

    mc "You said you'd do anything for me to keep those bindings off, right?"

    maria "{a=call:ch8_trans_13}Si…{/a}"
    if False:
        label ch8_trans_13:
            maria "Yes…{fast}"
            return

    mc "If I don't come out of there, keep [sophie_name] safe. Comprende?"

    maria "Si, comprendo."

    mc "Bien."

    elsje "Just, wait, [mc_name]-"

    mc "No. I'm tired of waiting."

    scene vn_ep8_54 with fast_dissolve

    mc "Since I've gotten here, I've been struggling with the reality that I might… Turn into the guy I was in the military."

    mc "An unfeeling, brutal, killing machine. But, I'm realizing that's who I need to be to survive."

    mc "I'm going to go be that guy and save them."

    mc "(I'm coming baby girl.)"

    scene vn_ep8_55 with fast_dissolve

    pause 1

    scene black with dissolve

    pause 0.5

    call end from _call_end

    $ MainMenu(confirm=False)()
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
