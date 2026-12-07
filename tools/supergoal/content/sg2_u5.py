from sg2common import *
UT = 'Unit 5 · Is There Any Ice Cream?'
cast('Worker, Customer, Waiter, Omar, Tony, Server, Brandon', '')
CAST['Worker'][2] = 'M'; CAST['Customer'][2] = 'b1'; CAST['Waiter'][2] = 'T'; CAST['Omar'][2] = 'b2'; CAST['Tony'][2] = 'M'; CAST['Server'][2] = 'T'; CAST['Brandon'][2] = 'b3'
MENU = W('shrimp|جمبري|🍤; soup|شوربة|🍲; green salad|سلطة خضراء|🥗; mixed salad|سلطة مشكّلة|🥙; steak|ستيك|🥩; chicken|دجاج|🍗; fish|سمك|🐟; pasta|معكرونة|🍝; baked potato|بطاطس مشوية|🥔; rice|أرز|🍚; apple pie|فطيرة تفاح|🥧; cheesecake|تشيز كيك|🍰; ice cream|آيس كريم|🍨; coffee / tea|قهوة / شاي|☕; chocolate milk|حليب بالشوكولاتة|🥛; fresh fruit juice|عصير فواكه طازج|🧃; water|ماء|💧; soft drinks|مشروبات غازية|🥤')

def U5():
    return [
    les(5, 'a', 'Listen and Discuss · Pair Work', 'استمع وناقش · عمل ثنائي', (40, 41), ut=UT, badge='🍽️', learn=[
        text('<p>Look at the menu. Which of these foods do you like? Which foods don’t you like?</p><p><b>Sarah’s Kitchen Menu</b><br>Appetizers: Shrimp (grilled or fried) · Soup (bean or vegetable)<br>Salads: Green salad (lettuce) · Mixed salad (tomatoes, carrots, cucumbers, onions)<br>Main Courses: Steak (grilled Argentine style) · Chicken (roasted) · Fish (steamed Japanese style) · Pasta (with tomato or meat sauce). All main courses come with baked potato or rice.<br>Desserts: Apple pie · Cheesecake · Ice cream<br>Beverages: Coffee/Tea (cup) · Chocolate milk (glass) · Fresh fruit juice (glass) · Water (bottle) · Soft drinks</p>', h='Listen and Discuss', ar='استمعْ وناقش: قائمة الطعام', page=40),
        words(MENU, page=40, h='Sarah’s Kitchen Menu', ar='مفردات قائمة الطعام'),
        dialog(D('''Worker: May I take your order?
Customer: I’d like the chicken sandwich.
Worker: For here or to go?
Customer: To go, please.'''), page=41, h='1', ar='طلب طعام', title='Ordering'),
        dialog(D('''Waiter: Would you like some dessert?
Customer: Yes, please. Do you have any cheesecake?
Waiter: Sorry, sir. We don’t have any today. How about a piece of apple pie?'''), page=41, h='2', ar='طلب الحلوى', title='Dessert'),
        dialog(D('''A: Is there any pie?
B: Yes, there’s some apple pie.
A: Are there any chocolate cookies?
B: No, there aren’t any.
A: What would you like?
B: I’d like a salad, please.
A: And to drink?
B: Some water, please.
A: Would you like some coffee?
B: Yes, please. / No, thank you.'''), page=41, h='Pair Work: ask and answer about the menu', ar='عمل ثنائي'),
    ], practice=[
        sort(['meat — لحوم', 'seafood — مأكولات بحرية', 'vegetables — خضار', 'dessert — حلويات'], [['steak', 0], ['chicken', 0], ['shrimp', 1], ['fish', 1], ['carrots', 2], ['cucumbers', 2], ['onions', 2], ['tomatoes', 2], ['apple pie', 3], ['cheesecake', 3], ['ice cream', 3]], page=41, h='A. Vocabulary. Put food words on the menu into categories.', ar='صنّفْ كلمات الطعام'),
        mcq([['1. What’s the name of the restaurant on the menu?', ['Sarah’s Kitchen', 'Gino’s', 'Tony’s'], 0], ['2. Is there any ethnic food on the menu? What?', ['Yes: Argentine-style steak and Japanese-style fish.', 'No, there isn’t.', 'Yes: Italian pizza.'], 0], ['4. What take-out food does the man want?', ['A chicken sandwich.', 'A steak.', 'A cheesecake.'], 0], ['5. Does the restaurant have any cheesecake?', ['No, they don’t have any today.', 'Yes, it does.', 'Yes, but only a little.'], 0]], page=41, h='B. Comprehension. Answer about the menu and photos.', ar='أسئلة عن القائمة'),
        ordr(['Is there any pie?', 'Are there any chocolate cookies?', 'Would you like some coffee?', 'May I take your order?'], page=41, h='Order the words to make sentences.', ar='رتِّبِ الكلمات'),
    ]),
    les(5, 'b', 'Grammar · Listening · Pronunciation', 'القواعد · الاستماع · النطق', (42, 43), ut=UT, badge='📗', learn=[
        grammar(['one carrot, two carrots · a burger, two burgers · an egg, three eggs (count)', 'rice, tea (noncount: no a/an, no plural)', 'a salad or some salad; a soup or some soup (count or noncount)'], page=42, note='الأسماء المعدودة لها مفرد وجمع، وغير المعدودة لا تستعمل a/an ولا جمع لها.'),
        grammar(['There is some juice. · There isn’t any juice. · Is there any juice?', 'There are some fries. · There aren’t any fries. · Are there any fries?', 'Do you want some pizza? · How about some coffee? (offers)'], page=42, note='some في الإثبات، وany في النفي والسؤال. وتُستعمل some في الأسئلة عند العرض.'),
        grammar(['What would you like? — I’d like a steak sandwich.', 'Would you like some mustard on it? — Yes, please. / No, thank you.', 'a bottle of juice · a cup of coffee · a glass of water · a piece of cake'], page=42, note='would like للتفضيل والطلب بأدب (I’d = I would). والعبارات: a bottle of, a cup of, a glass of, a piece of.'),
        words(W('drinks|مشروبات|/s/; desserts|حلويات|/s/; cups|أكواب|/s/; eggs|بيض|/z/; vegetables|خضار|/z/; fries|بطاطس مقلية|/z/; juices|عصائر|/ɪz/; sandwiches|شطائر|/ɪz/; dishes|أطباق|/ɪz/'), page=43, h='Pronunciation: plural endings', ar='النطق: نهايات الجمع /s/ و/z/ و/ɪz/'),
    ], practice=[
        sort(['C — معدود', 'N — غير معدود'], [['potatoes', 0], ['eggs', 0], ['vegetables', 0], ['sandwiches', 0], ['tomatoes', 0], ['ice cream', 1], ['cheese', 1], ['chocolate', 1], ['juice', 1]], page=42, h='A. Mark the nouns with C (count) or N (noncount).', ar='معدود أم غير معدود؟'),
        blank([['1. I’d like', 'cheese sandwich', 'a', ['a', 'some']], ['1. …and', 'soft drink.', 'a', ['a', 'some']], ['2. Would you like', 'French fries with your steak?', 'some', ['some', 'a']], ['3. I want', 'burger', 'a', ['a', 'some']], ['3. …with', 'onions.', 'some', ['some', 'a']], ['4. Can I have', 'chicken', 'some', ['some', 'a']], ['4. …and', 'green salad?', 'a', ['a', 'some']], ['5. I’d like', 'piece of cheesecake for dessert.', 'a', ['a', 'some']], ['6. I’d like', 'eggs', 'some', ['some', 'a']], ['6. …and', 'cup of coffee.', 'a', ['a', 'some']], ['7. How about', 'turkey sandwiches for lunch?', 'some', ['some', 'a']], ['8. I’m thirsty. May I have', 'glass of water?', 'a', ['a', 'some']]], page=42, h='B. Complete the sentences. Use a or some.', ar='أكملْ بـ a أو some'),
        blank([['Omar: I want to', 'some food for delivery.', 'order', ['order', 'would like', 'any']], ['Tony: What', 'you like?', 'would', ['would', 'any', 'some']], ['Omar: I’d like', 'minestrone soup and the lasagna bolognese.', 'some', ['some', 'any', 'order']], ['Omar: Do you have', 'apple juice?', 'any', ['any', 'some', 'order']], ['Tony: Sorry, we don’t have', 'juice.', 'any', ['any', 'some', 'would']], ['Tony: Would you like', 'coffee?', 'some', ['some', 'any', 'order']], ['Omar: Don’t forget to include', 'garlic bread.', 'some', ['some', 'any', 'order']]], page=43, h='C. Complete the conversation.', ar='أكملِ المحادثة'),
        sort(['/s/', '/z/', '/ɪz/'], [['drinks', 0], ['desserts', 0], ['cups', 0], ['eggs', 1], ['vegetables', 1], ['fries', 1], ['juices', 2], ['sandwiches', 2], ['dishes', 2]], page=43, h='5. Pronunciation of plural endings', ar='صنّفْ نهايات الجمع'),
    ]),
    les(5, 'c', 'Conversation · About You · Reading', 'المحادثة · عنك · القراءة', (44, 45), ut=UT, badge='🥩', learn=[
        dialog(D('''Server: Are you ready to order?
Brandon: Yes, please. I’d like to start with an appetizer. Do you have any calamari?
Server: I’m afraid we don’t have any, but we have some great grilled shrimp.
Brandon: How big are they?
Server: Oh, they’re giant, sir.
Brandon: OK. I’ll have them.
Server: And what would you like for your main dish?
Brandon: Let me see. I’ll have the steak. What does it come with?
Server: It comes with a baked potato or a salad.
Brandon: The salad, please.
Server: How do you want your steak?
Brandon: Medium rare.
Server: Anything to drink?
Brandon: Some water. No ice, please.
Server: Here are your shrimp, sir. Enjoy!'''), page=44, h='Conversation', ar='المحادثة: في المطعم', title='At a restaurant'),
        words(W('Let me see.|دعني أفكّر|🤔; I’ll have…|سآخذ… (عند الطلب)|🍽️; medium rare|متوسط الاستواء (للستيك)|🥩; calamari|كالاماري (حبّار)|🦑'), page=44, h='Real Talk', ar='عبارات من الواقع'),
        grammar(['These are your large shrimp?', 'If these are giant shrimp, imagine the small ones!', 'How big is my steak?'], page=44, note='Your Ending: ما ردّ Brandon؟ اختر نهاية أو اكتب نهايتك.'),
        read('Globalization of Foods', ['International fast-food chains are becoming more and more popular everywhere! You can have burgers, sandwiches, pizza, ice cream, coffee, and soft drinks in restaurants in the Americas, Europe, and Asia. In general, pizza in New York tastes more or less like a pizza in Italy or Hong Kong. However, there are some changes in the food according to the tastes and culture of the different countries. For example, in Japan, you can get a shrimp burger at McDonald’s, and in KSA, the McArabia sandwich with chicken or beef is very popular.', 'Some famous brands had difficulty when they first entered certain countries. For example, in Peru, the most popular soft drink was and still is Inca Kola. Coca Cola couldn’t compete against Inca Kola, so they bought the factory. Now they produce Coca Cola and Inca Kola. In China, people usually drink tea, but coffee is becoming more and more popular. There are about 4,800 Starbucks coffee shops in the country.', 'In the past, most ethnic foods were just local. Nowadays with globalization, ethnic foods are also becoming popular everywhere. Pizza is originally from Italy, but today there are over 78,000 pizzerias in the U.S., and the number is growing. Asian food is found in food courts everywhere. And one of the most popular Middle Eastern foods around the world is shawarma, which is sometimes also called doner.'], page=45, h='Before Reading: What do you know about international foods? Discuss in a group.', ar='القراءة: عولمة الأطعمة'),
    ], practice=[
        mcq([['1. What does Brandon want as an appetizer?', ['Grilled shrimp.', 'Calamari.', 'Soup.'], 0], ['2. What does he order as a main dish?', ['A steak.', 'Chicken.', 'Pasta.'], 0], ['3. What does he want with his steak?', ['A salad.', 'A baked potato.', 'Rice.'], 0], ['4. What would he like to drink?', ['Some water, with no ice.', 'Coffee.', 'Soda.'], 0], ['5. Does he ask for any dessert?', ['No, he doesn’t.', 'Yes, ice cream.', 'Yes, cheesecake.'], 0]], page=44, h='About the Conversation', ar='أسئلة عن المحادثة'),
        mcq([['1. What are some foods you can have in restaurants all over the world?', ['Burgers, sandwiches, pizza, ice cream, coffee, and soft drinks.', 'Only shawarma.', 'Only tea.'], 0], ['2. Is pizza similar in Italy and New York?', ['Yes, it tastes more or less the same.', 'No, it is completely different.'], 0], ['3. What is the most popular soft drink in Peru?', ['Inca Kola.', 'Coca Cola.', 'Tea.'], 0], ['4. Is Starbucks successful in China?', ['Yes, there are about 4,800 coffee shops.', 'No, there are none.'], 0], ['5. What is another name for shawarma?', ['Doner.', 'Pizza.', 'Calamari.'], 0]], page=45, h='After Reading', ar='بعد القراءة'),
        write(prompt='About You: Do you like to eat out? What ethnic restaurants are there in your town? What foods do you like best? What are the most popular foods in your country?', ideas=['I like to eat out.', 'There are … restaurants in my town.', 'I like … best.', 'The most popular food in my country is'], page=44, h='7. About You', ar='عنك'),
    ]),
    les(5, 'd', 'Writing · Project · Form & Function', 'الكتابة · المشروع · الصيغة والوظيفة', (46, 47), ut=UT, badge='🍳', learn=[
        grammar(['first · next · then · after that · finally', 'To boil an egg, first boil the water in a pot. Next, put the egg into the water. Then, wait 3-5 minutes. After that, remove the egg from the water. Finally, serve the egg.', 'Fry the onion in oil until it is golden brown.', 'When the water boils, put the spaghetti in the pot.'], page=46, note='Writing Corner: كلمات التسلسل (first, next, then, after that, finally) وكلمات الوقت (when, until).'),
        text('<p><b>Cheese and Mushroom Omelet</b><br>Ingredients: 2 large eggs · salt and pepper · 3-4 sliced mushrooms · 1 tablespoon butter · ¼ cup grated cheese</p>', h='B. Recipe', ar='المقادير', page=46),
        grammar(['I don’t like the soup. It’s too salty.', 'There’s too much salt in it. · There are too many carrots in it.', 'Don’t add more salt. The soup is salty enough.', 'We have enough eggs, but we don’t have enough sugar.', 'The soup is too hot to eat. · I have enough vegetables to make a salad.'], page=47, note='too قبل الصفة (مُبالَغ فيها)، وtoo much مع غير المعدود، وtoo many مع المعدود. enough بعد الصفة وقبل الاسم، ويتبعها مصدر بـ to.'),
        text('<p>Project: Make a typical menu from your country. Include food for breakfast, lunch, and dinner.</p>', h='10. Project', ar='المشروع: قائمة طعام نموذجية من بلدك', page=46),
    ], practice=[
        order([[['Next, pour the eggs into the frying pan with the mushrooms.', 'Add a little salt and pepper, and mix the eggs with a fork.', 'Finally, slide the omelet onto a plate.', 'When the eggs start to cook, sprinkle the cheese on top.', 'First, break the eggs into a mixing bowl.', 'Melt the butter, and fry the mushrooms until golden brown.', 'Then, fold the omelet in half.', 'After that, put the butter in a frying pan.'], ' '.join(['First, break the eggs into a mixing bowl.', 'Add a little salt and pepper, and mix the eggs with a fork.', 'After that, put the butter in a frying pan.', 'Melt the butter, and fry the mushrooms until golden brown.', 'Next, pour the eggs into the frying pan with the mushrooms.', 'When the eggs start to cook, sprinkle the cheese on top.', 'Then, fold the omelet in half.', 'Finally, slide the omelet onto a plate.'])]], page=46, h='B. Put the directions for the recipe in the correct order (1–8).', ar='رتِّبْ خطواتِ الوصفة'),
        blank([['1. I don’t have', 'time to cook dinner.', 'enough', ['enough', 'too']], ['2. This restaurant is', 'crowded. Let’s eat somewhere else.', 'too', ['too', 'enough']], ['3. There were', 'many sandwiches,', 'too', ['too', 'enough']], ['3. …but not', 'salad.', 'enough', ['enough', 'too']], ['4. No more, thank you. That’s', 'rice for me.', 'enough', ['enough', 'too']], ['5. It’s', 'hot in here. Can we turn on the air conditioner?', 'too', ['too', 'enough']], ['6. These shoes are', 'big,', 'too', ['too', 'enough']], ['6. …and those shoes aren’t big', '.', 'enough', ['enough', 'too']]], page=47, h='A. Complete the sentences with too or enough.', ar='أكملْ بـ too أو enough'),
        blank([['1. There are', 'people in this restaurant. We can’t find a table.', 'too many', ['too many', 'too much', 'not enough']], ['2. There are', 'desserts to choose from. I want to try them all!', 'too many', ['too many', 'too much', 'not enough']], ['3.', 'sugar', 'Too much', ['Too much', 'Too many', 'Not enough']], ['3. …and', 'sweets aren’t good for you.', 'too many', ['too many', 'too much', 'not enough']], ['4. I can’t eat all this. There’s', 'pasta on my plate.', 'too much', ['too much', 'too many', 'not enough']], ['5. I have', 'work to do', 'too much', ['too much', 'too many', 'not enough']], ['5. …and', 'free time to relax.', 'not enough', ['not enough', 'too much', 'too many']], ['6. He’s still hungry. There was', 'food.', 'not enough', ['not enough', 'too much', 'too many']]], page=47, h='B. Complete the sentences with too much, too many, or not enough.', ar='أكملْ'),
        write(prompt='C. Write a recipe for a dish that you know how to make. Make a list of ingredients. Use the imperative and sequence words.', ideas=['First,', 'Next,', 'Then,', 'After that,', 'Finally,', 'Fry the onion until it is golden brown.'], page=46, h='C. Write a recipe', ar='اكتب وصفةً تعرف إعدادها'),
        write(prompt='C. Complete the sentences with an infinitive phrase: It’s too late … · There isn’t enough time … · He’s too young … · I’m too tired …', ideas=['It’s too late to call him.', 'There isn’t enough time to finish.', 'He’s too young to drive.', 'I’m too tired to study.'], page=47, h='C. Infinitive phrases', ar='أكملْ بعبارة مصدرية'),
    ]),
    ]
