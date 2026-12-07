from sg2common import *
UT = 'Unit 1 · Are You Here on Vacation?'
cast('Colin, Jean, Lee, Joe, Bob, Francisco, Faris, Ketan, Ibrahim, Desk clerk, Receptionist, Guest, Concierge', '')
CAST['Receptionist'][2] = 'M'; CAST['Desk clerk'][2] = 'M'; CAST['Guest'][2] = 'b3'; CAST['Concierge'][2] = 'T'
CAST['A'] = ['Student A', '#1a74b8', 'b1', '🙋‍♂️']; CAST['B'] = ['Student B', '#c03a8a', 'g1', '🙋‍♀️']
CAST['Friend'] = ['Friend', '#c0571a', 'b2', '🧑']

V1 = W('Nice to meet you.|تشرّفت بمعرفتك|🤝; It’s good to see you.|يسعدني أن أراك|😊; How are you?|كيف حالك؟|👋; Fine, thanks. How about you?|بخير، شكرًا. وأنت؟|🙂; Good night. See you tomorrow.|تصبح على خير. أراك غدًا|🌙; Bye. Take care.|مع السلامة. اعتنِ بنفسك|👋; nickname|اسم الشهرة / الاسم المختصر|🏷️; last name|اسم العائلة|🪪; I was born in|وُلدتُ في|👶; I was raised in|نشأتُ في|🏡')

def U1():
    return [
    les(1, 'a', 'Listen and Discuss · Pair Work', 'استمع وناقش · عمل ثنائي', (2, 3), ut=UT, badge='🧳', learn=[
        text('<p>What kinds of international festivals do you know about? Where do they take place?</p>', h='Listen and Discuss', ar='استمعْ وناقش', page=2),
        dialog(D('''Receptionist: Are you here for the festival?
Jean: Yes, I am. My name is Jean Fournier.
Receptionist: How do you spell your last name?
Jean: F-O-U-R-N-I-E-R.
Jean: Excuse me. Where’s the restaurant?
Receptionist: Behind the elevators, on your right.'''), page=2, h='At the festival hotel', ar='عند مكتب الاستقبال', title='International Writers Festival'),
        dialog(D('''Friend: It’s good to see you, Colin.
Colin: How are you?
Friend: Fine, thanks. How about you?'''), page=2, h='Greeting a friend', ar='تحيّة صديق'),
        dialog(D('''Friend: Lee, I’d like to introduce you to Joe.
Joe: Nice to meet you, Lee.
Lee: Nice to meet you, too.
Bob: My name is Robert Atkinson, but everyone calls me Bob.
Francisco: Hi, Bob. I’m Francisco Ramirez. But my nickname is Pancho.
Faris: I’m Faris. I’m from Saudi Arabia. Where are you from, Ketan?
Ketan: Well, I was born in Mumbai, but I was raised in New Delhi and I still live there.
Friend: Good night. See you tomorrow.
Bob: Bye. Take care.'''), page=3, h='Meeting people', ar='التعارف والوداع', title='In the hotel lobby'),
        words(V1, page=3, h='Greetings, introductions, and farewells', ar='التحيّات والتعارف والوداع'),
    ], practice=[
        mcq([['Quick Check B1. Who is it? “He’s from India.”', ['Ketan', 'Faris', 'Bob', 'Colin'], 0],
             ['Quick Check B2. Who is it? “His nickname is Pancho.”', ['Francisco Ramirez', 'Robert Atkinson', 'Jean Fournier', 'Joe'], 0],
             ['Quick Check B3. Who is it? “He’s checking into the hotel.”', ['Jean Fournier', 'Colin', 'Lee', 'Ketan'], 0],
             ['Quick Check B4. Who is it? “His friend is introducing him to Joe.”', ['Lee', 'Bob', 'Faris', 'Colin'], 0],
             ['Quick Check B5. Who is it? “He’s from Saudi Arabia.”', ['Faris', 'Ketan', 'Bob', 'Pancho'], 0]], page=3, h='Comprehension. Who are they?', ar='مَن هم؟ (Quick Check B)'),
        sort(['Greeting — تحيّة', 'Farewell — وداع'], [['How are you?', 0], ['It’s good to see you, Colin.', 0], ['Nice to meet you.', 0], ['Good night. See you tomorrow.', 1], ['Bye. Take care.', 1]], page=3, h='Vocabulary. Greetings and farewells.', ar='صنّفِ العبارات: تحيّة أم وداع؟ (Quick Check A)'),
        write(prompt='Pair Work: Greet someone you know. Introduce yourself. Introduce a friend. Say goodbye.', ideas=['Nice to meet you.', 'I’d like to introduce you to', 'My name is', 'Bye. Take care.'], page=3, h='Pair Work', ar='عمل ثنائي: حيِّ وعرِّف بنفسك وودِّع'),
    ]),
    les(1, 'b', 'Grammar · Listening · Pronunciation', 'القواعد · الاستماع · النطق', (4, 5), ut=UT, badge='📗', learn=[
        grammar(['I’m on vacation. · Riyadh is in Saudi Arabia.', 'Are you here on vacation? — Yes, I am. / No, I’m not.', 'Is Ahmed happy in his new job? — Yes, he is. / No, he isn’t.', 'Is it very cold in your country? — Yes, it is. / No, it isn’t.', 'Are you here for the festival? — Yes, we are. / No, we aren’t.', 'Are they from Egypt? — Yes, they are. / No, they aren’t.'], page=4, note='المضارع البسيط للفعل be: للحقائق والأحداث الحالية. أسئلة Yes-No تبدأ بـ Am/Is/Are وتُجاب بإجابة قصيرة.'),
        grammar(['How’re you doing? (How + are) — Fine, thanks.', 'What are your names? — My name is Saud, and his name is Ali.', 'When’s the festival? (When + is) — It’s in February.', 'Where are you from? — I’m from Jeddah.', 'Who’s that tall man? (Who + is) — That’s my uncle.', 'Why’re you studying? (Why + are) — Because we have a test!'], page=4, note='أسئلة المعلومات: How, What, When, Where, Who, Why. الاختصارات غير رسمية ولا تُكتب في الكتابة الرسمية.'),
        grammar(['Are you a student?  ↗ (rising)', 'Are they from Jordan?  ↗ (rising)', 'Is he on vacation?  ↗ (rising)', 'What’s her name?  ↘ (falling)', 'Where is she from?  ↘ (falling)', 'Who are they?  ↘ (falling)'], page=5, note='النطق: أسئلة Yes-No بنغمة صاعدة، وأسئلة المعلومات بنغمة هابطة.'),
    ], practice=[
        blank([['A:', 'you here on vacation?', 'Are', ['Are', 'Is', 'Am'], None, 'A: Are you here on vacation?'],
               ['B: No, I', 'here for the writers festival.', 'am', ['am', 'is', 'are'], None, 'B: No, I am here for the writers festival.'],
               ['A: It sounds like fun. So, what', 'your job?', 'is', ['is', 'are', 'am'], None, 'A: It sounds like fun. So, what is your job?'],
               ['B: I', 'a novelist, and my friend is a poet.', 'am', ['am', 'is', 'are'], None, 'B: I am a novelist, and my friend is a poet.'],
               ['B: My friend', 'a poet. We are here for the festival.', 'is', ['is', 'are', 'am'], None, 'B: My friend is a poet. We are here for the festival.'],
               ['B: We', 'here for the festival.', 'are', ['are', 'is', 'am'], None, 'B: We are here for the festival.'],
               ['B:', 'you here for the festival, too?', 'Are', ['Are', 'Is', 'Am'], None, 'B: Are you here for the festival, too?'],
               ['A: No,', '. I am here on vacation.', 'I’m not', ['I’m not', 'I am', 'we aren’t'], None, 'A: No, I’m not. I am here on vacation.'],
               ['A: I', 'here with my friend, too.', 'am', ['am', 'is', 'are'], None, 'A: I am here with my friend, too.'],
               ['A: He', 'there near the reception desk.', 'is', ['is', 'are', 'am'], None, 'A: He is there near the reception desk.'],
               ['B:', 'he the tall man in the red shirt?', 'Is', ['Is', 'Are', 'Am'], None, 'B: Is he the tall man in the red shirt?'],
               ['A: Yes,', '. Let me introduce you to him.', 'he is', ['he is', 'he isn’t', 'I am'], None, 'A: Yes, he is. Let me introduce you to him.']], page=4, h='A. Complete the conversation with the verb be or short answers.', ar='أكملِ المحادثة بالفعل be'),
        match(['Are you Dr. Philips?', 'Let me introduce you to my sister, Amina.', 'How are you doing?', 'I’m Lee. What’s your name?', 'I’m so sorry.', 'Thank you so much.'], ['No, I’m Luke Robbins.', 'Nice to meet you.', 'Fine, thanks.', 'William. But my friends call me Bill.', 'That’s all right.', 'You’re welcome.'], page=5, h='C. Match the responses to the situations.', ar='صِلِ الموقفَ بالردِّ المناسب', sayL=['Are you Dr. Philips?', 'Let me introduce you to my sister, Amina.', 'How are you doing?', 'I’m Lee. What’s your name?', 'I’m so sorry.', 'Thank you so much.']),
        mcq([['Which question has a rising intonation?', ['Are you a student?', 'What’s her name?', 'Where is she from?'], 0], ['Which question has a falling intonation?', ['Who are they?', 'Is he on vacation?', 'Are they from Jordan?'], 0]], page=5, h='Pronunciation: rising and falling intonation', ar='النغمة الصاعدة والهابطة'),
        write(prompt='B. Interview a classmate. Ask for: name · spelling of first and last names · age and date of birth · nationality · address · telephone number · email address · occupation.', ideas=['What’s your name?', 'How do you spell your last name?', 'How old are you?', 'What’s your nationality?', 'What’s your email address?', 'What’s your occupation?'], page=4, h='B. Interview a classmate.', ar='أجرِ مقابلةً مع زميلك'),
    ]),
    les(1, 'c', 'Conversation · About You · Reading', 'المحادثة · عنك · القراءة', (6, 7), ut=UT, badge='🏨', learn=[
        dialog(D('''Desk clerk: Can I help you?
Ibrahim: Yes, please. I have a reservation. My name’s Ibrahim Ghazali.
Desk clerk: Are you here for the conference?
Ibrahim: No, I’m here on vacation with my family.
Desk clerk: How do you spell your last name?
Ibrahim: G-H-A-Z-A-L-I.
Desk clerk: Yes, Mr. Ghazali. How long are you staying with us?
Ibrahim: Four days.
Desk clerk: Please fill in this form. May I have your credit card, please?
Ibrahim: Here you are.
Desk clerk: Thank you. Room seven-oh-five. Here’s your key card. Have a nice stay.
Ibrahim: Thank you. Oh, excuse me. Where can I find out about city tours?
Desk clerk: With the concierge. He’s at the desk to the right.'''), page=6, h='Conversation', ar='المحادثة: تسجيل الدخول في الفندق', title='Checking into a hotel'),
        words(W('Here you are.|تفضّل (عند تقديم شيء)|🤲; Have a nice stay.|أتمنى لك إقامة طيبة|🛎️; reservation|حجز|📅; credit card|بطاقة ائتمان|💳; key card|بطاقة المفتاح|🗝️; concierge|موظف الخدمات (كونسيرج)|🧑‍💼'), page=6, h='Real Talk', ar='عبارات من الواقع'),
        text('<p>Imagine you are checking into a hotel and talking to the desk clerk. Role-play the conversation with a partner. Then change roles.</p>', h='Your Turn', ar='دورك', page=6),
        read('The Place to Stay', ['Many young people traveling around the world are backpackers or students on a low budget. They want to see the world, but they can’t afford to pay for regular hotels. So youth hostels are the perfect solution for travelers without a lot of money to spend. Today there are more than 4000 hostels in over 80 countries, and the Saudi Arabian Youth Hostels Association (S.A.Y.H.A) offers accommodations in 21 cities across the Kingdom.', 'The accommodations in hostels are inexpensive because guests usually share rooms and bathrooms. Most hostels have a laundry room, telephones, Internet connection, and a restaurant. Some hostels also offer cooking facilities, such as a kitchen with pots and dishes. Youth hostels are usually in interesting places where young people can learn about the local monuments, history, and culture. Some hostels are even inside old historic buildings, castles, and on boats.', 'Hostels are definitely the place for socializing. The guests, who are from different cities or countries, have the opportunity to meet other young people and share experiences. Many hostels organize tours and fun activities. For example, S.A.Y.H.A. holds sports and painting competitions, and there are also prizes for the best community projects. So when traveling, youth hostels are the best place to stay and make new friends.'], page=7, h='Before Reading: What do you know about youth hostels? What do you know about S.A.Y.H.A.?', ar='القراءة: بيوت الشباب'),
    ], practice=[
        mcq([['1. What’s Ibrahim’s last name?', ['Ghazali', 'Ibrahim', 'Fournier'], 0], ['2. Is Ibrahim at the hotel on business?', ['No, he isn’t. He’s on vacation.', 'Yes, he is.', 'Yes, he is at the conference.'], 0], ['3. How is he paying for the hotel?', ['With a credit card.', 'With cash.', 'With a key card.'], 0], ['4. How long is he staying in the hotel?', ['Four days.', 'Two days.', 'A week.'], 0], ['5. What’s his room number?', ['705', '507', '750'], 0]], page=6, h='About the Conversation', ar='أسئلة عن المحادثة'),
        tf([['Young tourists are usually rich.', False, 'Many are backpackers or students on a low budget.'], ['The rooms in youth hostels are usually cheap.', True], ['You are allowed to cook in all youth hostels.', False, 'Only some hostels offer cooking facilities.'], ['Hostels are good places for meeting people.', True]], page=7, h='After Reading. Answer yes or no.', ar='بعد القراءة: صحيحة أم خطأ؟'),
        write(prompt='About You: Role-play with a partner. Imagine you are on a trip. Answer the questions for an immigration officer.', ideas=['What’s the purpose of your trip?', 'How long are you staying?', 'What’s your address in this country?', 'Do you have any family here?', 'What’s their address?'], model='I’m here on vacation. I’m staying for four days.', page=6, h='7. About You', ar='عنك: أجبْ عن أسئلة ضابط الجوازات'),
        write(prompt='Discussion: Where do you stay when you travel? Describe the places where you stay.', ideas=['When I travel, I stay in', 'It is', 'It has'], page=7, h='Discussion', ar='نقاش'),
    ]),
    les(1, 'd', 'Writing · Project · Form & Function', 'الكتابة · المشروع · الصيغة والوظيفة', (8, 9), ut=UT, badge='✍️', learn=[
        grammar(['I want to make a reservation. → I’d like to make a reservation.', 'Do you want breakfast? → Would you like breakfast?', 'Spell your last name. → Could you spell your last name?', 'Give me your passport. → May I see your passport, please?'], page=8, note='Writing Corner: في المواقف الرسمية (كالفندق) استخدم لغة مهذّبة: would like بدل want، وCan / Could / May لطرح الطلب بأدب.'),
        grammar(['across from · The park is across from the school.', 'between · The bank is between the post office and the restaurant.', 'next to · The pharmacy is next to the bookstore.', 'on · The bus stop is on the corner.', 'near · The museum is near the hotel.', 'far from · The airport is far from town.'], page=9, note='حروف الجرّ للمكان: across from (مقابل)، between (بين)، next to (بجانب)، on (على)، near (قرب)، far from (بعيد عن).'),
        grammar(['Can you tell me where [the nearest bank] is?', 'Excuse me. Where is [the Art Museum]?', 'Is this the right way to [the subway station]?', 'How can I get to [the post office]?', 'Turn right onto Park Avenue.', 'Turn left at the next corner.', 'Go straight ahead for two blocks.', 'Go east on Second Street.'], page=9, note='طلب الاتجاهات وإعطاؤها.'),
        text('<p>Project: Find out about youth hostels in your country. Present the information to the class.</p>', h='10. Project', ar='المشروع: ابحث عن بيوت الشباب في بلدك وقدّمها للصف', page=8),
    ], practice=[
        mcq([['1. Which is more polite?', ['Can I help you, sir?', 'What do you want?'], 0], ['2. Which is more polite?', ['I would like to make a reservation.', 'I want to make a reservation.'], 0], ['3. Which is more polite?', ['Excuse me. Where is the restaurant?', 'Tell me where the restaurant is.'], 0], ['4. Which is more polite?', ['May I have your credit card?', 'Give me your credit card.'], 0], ['5. Which is more polite?', ['Could you repeat that, please?', 'Say that again.'], 0]], page=8, h='A. Choose the phrase that is more polite.', ar='اختر العبارة الأكثر تهذيبًا'),
        match(['What is your name, please?', 'Could you spell your last name?', 'What is your address and telephone number?', 'How many guests is the room for?', 'May I have your passport, please?', 'How are you paying for the room?'], ['name', 'spelling of last name', 'address and telephone number', 'number of guests', 'passport (ID)', 'method of payment'], page=8, h='B. Decide what information is being asked for.', ar='صِلِ السؤالَ بالمعلومة المطلوبة'),
        match(['Is there a restaurant in the mall?', 'Is the airport near the city?', 'Excuse me. Where’s the bus stop?', 'Is the university north of here?', 'Is this the right way to the hotel?', 'Is the post office next to the park?'], ['Yes, there is. It’s across from the bookstore.', 'No, it isn’t. It’s far from the city.', 'It’s on the corner of First and Main.', 'No, it isn’t. It’s to the south.', 'Yes. Go straight ahead for one more block.', 'No. It’s between the bank and the health club.'], page=9, h='A. Match the questions with the answers.', ar='صِلِ الأسئلةَ بالإجابات', sayL=['Is there a restaurant in the mall?', 'Is the airport near the city?', 'Excuse me. Where’s the bus stop?', 'Is the university north of here?', 'Is this the right way to the hotel?', 'Is the post office next to the park?']),
        blank([['The park is', 'the school.', 'across from', ['across from', 'between', 'far from']], ['The bank is', 'the post office and the restaurant.', 'between', ['between', 'on', 'near']], ['The pharmacy is', 'the bookstore.', 'next to', ['next to', 'far from', 'across from']], ['The airport is', 'town.', 'far from', ['far from', 'near', 'between']]], page=9, h='Prepositions of place (from the pictures)', ar='أكملْ بحرف الجرّ المناسب'),
        write(prompt='C. Create a hotel or hostel registration form. Give your hotel a name and design a logo. Then practice asking for information with a partner.', ideas=['What is your name, please?', 'Could you spell your last name?', 'How long are you staying?', 'How are you paying for the room?'], page=8, h='C. Registration form', ar='صمِّم استمارة تسجيل لفندق'),
    ]),
    ]
