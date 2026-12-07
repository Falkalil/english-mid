from sg2common import *
UT = 'Unit 2 · What Are They Making?'
cast('Director, Actor, Lee, Painter, Reporter, Jet Chang, Adel, Greg, Writer', '')
CAST['Painter'][2] = 'b3'; CAST['Reporter'][2] = 'M'; CAST['Writer'][2] = 'T'

def U2():
    return [
    les(2, 'a', 'Listen and Discuss · Pair Work', 'استمع وناقش · عمل ثنائي', (10, 11), ut=UT, badge='🎬', learn=[
        text('<p>What do you think the TV film is about? What is happening?</p>', h='Listen and Discuss', ar='استمعْ وناقش', page=10),
        dialog(D('''Actor: The soup smells good, but it tastes terrible.
Actor: I love pizza. It’s excellent.
Director: Kim, Wang, what are you doing? It’s not lunch time yet!
Director: No, that’s wrong, Lee.
Director: Why are you feeding the fish?
Director: Don’t look around, Yao. Get over the wall.
Director: Chen, you’re doing fine. That’s great.
Director: Let’s do it again.
Director: Why are you running away? Come back!
Painter: Help! He’s breaking my ladder.
Lee: Am I doing this right?
Writer: Hmm. I’m writing a new script. This one isn’t going well.'''), page=10, h='On the TV set', ar='في استوديو التصوير', title='The TV film'),
        words(W('The soup smells good.|الحساء رائحته طيّبة|👃; It tastes terrible.|طعمه فظيع|😖; It’s excellent.|إنه ممتاز|👍; That’s great.|هذا رائع|👏; You’re doing fine.|أداؤك جيّد|🙂; That’s wrong.|هذا خطأ|❌; Let’s do it again.|لنُعد المحاولة|🔁; director|مخرج|🎬; script|نصّ (سيناريو)|📜; ladder|سلّم|🪜'), page=10, h='Approval and disapproval', ar='عبارات الاستحسان والاستنكار'),
        text('<p>A. Ask and answer about the people in the TV studio.<br>What is the cook doing? — He’s making soup.<br>Is Lee feeding the fish? — Yes, he is.</p><p>B. This story takes place in the past, many years ago. With a partner, find things that are wrong in the picture. Well, the old man is holding a cell phone.</p>', h='Pair Work', ar='عمل ثنائي', page=11),
    ], practice=[
        match(['The actor at the food stand', 'The director', 'The man near the pond', 'The man on the wall', 'The old man'], ['isn’t enjoying the soup.', 'is talking to the actors.', 'is feeding the fish.', 'is shouting for help.', 'is running away.'], page=10, h='B. Comprehension. Match the parts of the sentences.', ar='صِلْ أجزاءَ الجمل'),
        sort(['Approval — استحسان', 'Disapproval — استنكار'], [['It’s excellent.', 0], ['That’s great.', 0], ['You’re doing fine.', 0], ['It tastes terrible.', 1], ['That’s wrong.', 1], ['Let’s do it again.', 1]], page=10, h='A. Vocabulary. Words to express approval and disapproval.', ar='صنّفِ العبارات'),
    ]),
    les(2, 'b', 'Grammar · Listening · Pronunciation', 'القواعد · الاستماع · النطق', (12, 13), ut=UT, badge='📗', learn=[
        grammar(['What are you doing now? — I’m working. / You aren’t working.', 'He’s reading. / He isn’t reading. · She’s / She isn’t · We’re / We aren’t · They’re / They aren’t', 'Am I …? — Yes, I am. / No, I’m not.', 'Are you / we / they …? — Yes, we are. / No, we aren’t.', 'Is he / she …? — Yes, he is. / No, she isn’t.'], page=12, note='المضارع المستمر (am/is/are + V-ing) للأفعال التي تحدث الآن.'),
        grammar(['I like martial arts films. · I don’t hear anything.', 'A: What are you doing tomorrow? B: I’m going to the park.'], page=12, note='لا نستعمل المستمر عادةً مع أفعال مثل like, love, want, see, smell, taste, hear. ويمكن استعماله لأفعال مستقبلية مخطَّط لها.'),
        words(W('he|هو|/i/; eat|يأكل|/i/; read|يقرأ|/i/; sleep|ينام|/i/; it|هو (لغير العاقل)|/ɪ/; this|هذا|/ɪ/; listen|يستمع|/ɪ/; sit|يجلس|/ɪ/'), page=13, h='Pronunciation: /i/ and /ɪ/', ar='النطق: صوت /i/ (e, ea, ee) وصوت /ɪ/ (i)'),
        grammar(['He likes to sleep on the beach.', 'This is Bill’s car.'], page=13, note='الصوت /i/ يُكتب غالبًا e أو ea أو ee، والصوت /ɪ/ يُكتب عادةً i.'),
    ], practice=[
        blank([['Adel: Excuse me. What', '?', 'is happening', ['is happening', 'happens', 'are happening'], None, 'Adel: Excuse me. What is happening?'],
               ['Greg: They', 'a TV series.', 'are making', ['are making', 'make', 'is making'], None, 'Greg: They are making a TV series.'],
               ['Adel: Oh, I', 'detective stories.', 'love', ['love', 'am loving', 'loves'], None, 'Adel: Oh, I love detective stories.'],
               ['Greg: He', 'to Brad Novak, the actor.', 'is talking', ['is talking', 'talks', 'are talking'], None, 'Greg: He is talking to Brad Novak, the actor.'],
               ['Adel: He', 'a raincoat.', 'is wearing', ['is wearing', 'wears', 'wearing'], None, 'Adel: He is wearing a raincoat.'],
               ['Greg: He usually', 'a smart detective.', 'plays', ['plays', 'is playing', 'play'], None, 'Greg: He usually plays a smart detective.'],
               ['Greg: In this scene, he', 'an explosion and goes to investigate.', 'hears', ['hears', 'is hearing', 'hear'], None, 'Greg: In this scene, he hears an explosion and goes to investigate.'],
               ['Adel: Oh, look. They', 'to film.', 'are starting', ['are starting', 'start', 'starts'], None, 'Adel: Oh, look. They are starting to film.']], page=12, h='A. Present progressive or simple present?', ar='أكملِ المحادثة: مضارع مستمر أم بسيط؟'),
        mcq([['3. What is the crew painting? (picture, p. 13)', ['A wall.', 'A car.', 'A ladder.'], 0], ['5. What game are the people on the street playing? (picture, p. 13)', ['Basketball.', 'Football.', 'Tennis.'], 0], ['7. What are the men in the café doing? (picture, p. 13)', ['They’re sitting at a table.', 'They’re cooking.', 'They’re running.'], 0], ['8. What is the waiter doing? (picture, p. 13)', ['He’s carrying a tray.', 'He’s painting.', 'He’s playing basketball.'], 0]], page=13, h='B. Look at the picture, and answer the questions.', ar='انظرْ إلى الصورة وأجِب (إثراء: الإجابات مأخوذة من الصورة)'),
        sort(['/i/ (he)', '/ɪ/ (it)'], [['sleep', 0], ['eat', 0], ['read', 0], ['he', 0], ['this', 1], ['listen', 1], ['sit', 1], ['it', 1]], page=13, h='5. Pronunciation', ar='أيُّ صوتٍ في الكلمة: /i/ أم /ɪ/؟'),
    ]),
    les(2, 'c', 'Conversation · About You · Reading', 'المحادثة · عنك · القراءة', (14, 15), ut=UT, badge='🎙️', learn=[
        dialog(D('''Reporter: So, Jet, how’s the new project going?
Jet Chang: It’s going very well.
Reporter: Tell me about it.
Jet Chang: Well, it’s a documentary series about martial arts. We’re filming the studio scenes here in Hong Kong and the rest in locations all over Asia.
Reporter: Are you using a stuntman for the martial arts scenes?
Jet Chang: No, I’m doing the stunts all by myself.
Reporter: Are the stunts dangerous?
Jet Chang: Not at all. I’m trained in karate. But without proper training, people shouldn’t try the stunts.
Reporter: Are there any fight scenes?
Jet Chang: No. Today, karate is not about fighting like you see in films. It’s about physical strength and balance.
Reporter: Are you planning a lot of episodes?
Jet Chang: Yes, if this first episode is a success.'''), page=14, h='Conversation', ar='المحادثة: مقابلة مع نجم أفلام', title='An interview with Jet Chang'),
        words(W('So|إذن (لبدء موضوع جديد)|💬; all by myself|وحدي بلا مساعدة|🙋; Not at all.|أبدًا (نفي قوي)|🙅'), page=14, h='Real Talk', ar='عبارات من الواقع'),
        read('E-Learning Is Easy!', ['You see a young executive in a public place staring into his laptop and you think: “Oh, poor guy, he’s working so hard.” But, in fact, perhaps he’s looking at Facebook or Skype. Perhaps he’s chatting online with friends or watching a video from his family who lives far away. The Internet makes it easy to communicate. Lots of people share photos and videos with their family and friends. Webcams also make it possible for others to see you when you are talking online.', 'But web videos and webcams are much more than that. They are becoming popular tools for e-learning. Many teachers today show web videos in their classrooms. What better way to help students understand geography or science. And there are thousands of video clips to choose from—you can see active volcanoes, the latest developments in technology, or learn more about global warming. For some students and teachers, the Web is their classroom. More and more students are taking online lessons. Some language students, for example, learn on their own from websites, and others connect with their teacher online with the help of a webcam. There are also online schools like the Khan Academy with over 3,000 video lessons in math, science, economics, and history—and it’s absolutely free. Do you want to know how to make a cheesecake or learn how to play golf? Free how-to videos online can teach you. Anyone can e-learn, and it’s easy!'], page=15, h='Before Reading: What do you know about web videos and e-learning?', ar='القراءة: التعلّم الإلكتروني'),
    ], practice=[
        mcq([['1. What kind of project is Jet working on?', ['A documentary series about martial arts.', 'A detective story.', 'A cooking show.'], 0], ['2. Where are they filming the documentary?', ['In Hong Kong and in locations all over Asia.', 'Only in a studio in Riyadh.', 'In Europe.'], 0], ['3. Is Jet using a stuntman?', ['No, he isn’t. He’s doing the stunts by himself.', 'Yes, he is.', 'Yes, there are two stuntmen.'], 0], ['4. What does Jet say about karate today?', ['It’s about physical strength and balance.', 'It’s about fighting like in films.', 'It’s very dangerous.'], 0], ['5. Are they planning a lot of episodes?', ['Yes, if the first episode is a success.', 'No, they aren’t.', 'No, there is only one.'], 0]], page=14, h='About the Conversation', ar='أسئلة عن المحادثة'),
        tf([['Teachers usually use webcams in the classroom.', False, 'Many teachers show web videos; webcams are used by some language students.'], ['More and more people are learning online.', True], ['You need to pay to use video websites.', False, 'Khan Academy is absolutely free.'], ['You can probably learn how to fix a bike on the Web.', True]], page=15, h='After Reading. Answer yes or no.', ar='بعد القراءة: صحيحة أم خطأ؟'),
        write(prompt='About You: What martial arts do you know about? Do you think they’re good sports? Why? Do you watch documentaries? What kind do you like? Do you ever watch videos online to learn more about something?', ideas=['I know about', 'I think they are good sports because', 'I like documentaries about', 'I watch videos online to learn'], page=14, h='7. About You', ar='عنك'),
    ]),
    les(2, 'd', 'Writing · Project · Form & Function', 'الكتابة · المشروع · الصيغة والوظيفة', (16, 17), ut=UT, badge='✍️', learn=[
        grammar(['such as · like · for example · for instance · especially · because'], page=16, note='Writing Corner: اربط الفكرة بالتفاصيل والأمثلة بكلمات الربط: such as, like, for example, for instance, especially, because.'),
        grammar(['Sit down. / Please sit down.', 'Don’t sit down. / Please don’t sit down.', 'Try the pizza. It’s excellent.', 'Don’t have the soup. It tastes terrible.'], page=17, note='فعل الأمر للأوامر والتعليمات، وقل please للتهذيب. ويُستعمل أيضًا لإعطاء النصيحة.'),
        grammar(['The mouse is inside the box. · The cat is outside the box.', 'The mouse is in front of the cat. · The cat is behind the mouse.', 'The cat is over the mouse. · The mouse is under the cat.', 'The mouse is running away.'], page=17, note='حروف الجرّ: inside, outside, in front of, behind, away, over, under.'),
        text('<p>Project: With a few of your classmates, write a script for a short how-to video. Perform the scene for the class, or record it and show the video to the class.</p>', h='10. Project', ar='المشروع: اكتب نصًّا لفيديو تعليمي قصير', page=16),
    ], practice=[
        match(['Many teachers today show web videos in their classrooms.', 'More and more students are taking online lessons.', 'The Internet is a valuable tool that makes learning interactive and entertaining.', 'There are thousands of resources available online.', 'It is fast and easy to find up-to-date information on almost any topic.', 'The Internet is like a global database of information.'], ['What better way to help students understand subjects such as geography or science.', 'Some language students, for example, learn on their own from websites, and others connect with their teacher online with the help of a webcam.', 'Students, especially children, have fun learning through online activities and games.', 'Students can make use of references like online dictionaries, thesauruses, and encyclopedias.', 'For instance, you can watch the news in French, read an article in Arabic, or listen to a lesson in Spanish.', 'Students do not have to spend hours in a library because they have an electronic library at home or school.'], page=16, h='A. Match each idea with its supporting detail or example.', ar='صِلِ الفكرةَ بالمثال الداعم'),
        mcq([['1. It’s not lunch time yet!', ['Don’t eat lunch yet!', 'Eat lunch now!', 'Please eat lunch.'], 0], ['2. Why are you feeding the fish?', ['Don’t feed the fish!', 'Feed the fish!', 'Please feed the fish.'], 0], ['3. Why are you running away?', ['Don’t run away!', 'Run away!', 'Please run away.'], 0], ['4. Help! He’s breaking my ladder.', ['Don’t break my ladder!', 'Break my ladder!', 'Please break my ladder.'], 0], ['5. No! You’re doing that wrong.', ['Don’t do that wrong!', 'Do that wrong!', 'Please do that wrong.'], 0]], page=17, h='A. Write the negative imperative.', ar='اختر الأمرَ المنفيّ المناسب'),
        blank([['1. The cameraman is filming the scene. He’s standing', 'the camera.', 'behind', ['behind', 'over', 'under']], ['2. The thieves are getting', 'in a fast car.', 'away', ['away', 'inside', 'under']], ['3. They are filming the talk show live', 'the television studio.', 'inside', ['inside', 'outside', 'over']], ['4. They are making a documentary about dolphins', 'water.', 'under', ['under', 'over', 'behind']], ['5. In this scene, the stuntman is jumping', 'a wall.', 'over', ['over', 'under', 'inside']], ['6. The actors are ready to perform', 'the camera.', 'in front of', ['in front of', 'behind', 'away']], ['7. They are filming the scenes', 'on location in the desert.', 'outside', ['outside', 'inside', 'under']]], page=17, h='B. Write the correct prepositions.', ar='أكملْ بحرف الجرّ'),
        write(prompt='B. How is the Internet useful for students? Write your ideas and examples. Use: such as, for example, for instance, especially, because.', ideas=['The Internet is useful because', 'For example,', 'Students can', 'such as'], page=16, h='B–C. Writing', ar='كيف يفيد الإنترنت الطلاب؟'),
    ]),
    ]
