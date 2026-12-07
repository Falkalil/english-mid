"""Super Goal 3 — Student's Book — Part 1 (الفصل الدراسي الأول): Units 1–6 + EXPANSION Units 1–3 و 4–6.
النصوص منقولة من صفحات الكتاب. الصفحة في PDF = المطبوعة + 6. لا تسجيلاتَ مرفقة: نطقٌ عصبيٌّ طبيعيّ مولَّد مسبقًا.
ما ليس في الكتاب (معاني المفردات بالعربية، وأسئلة الفهم المضافة) يُوسَمُ «إثراء»."""
from dsl import *

META = dict(
    title='Super Goal 3 – الإنجليزي – الفصل الدراسي الأول', short='Super Goal 3',
    sub='Student’s Book · الفصل الدراسيّ الأوّل · كتابٌ تفاعليّ', tag='Super Goal 3 · الفصل الأوّل',
    name='Super Goal 3', badge='3', off=6, abcId='vocab',
    intro='حواراتُ الكتابِ ونصوصُه بنطقٍ طبيعيٍّ مولَّد (مع التحكّم في السرعة)، ومفرداتُ كلِّ وحدةٍ بمعناها، وقواعدُ وتمارينُ مبنيّةٌ على صفحاتِ الكتاب نفسِها — كلُّ نشاطٍ مرتبطٌ بصفحتِه في الكتاب.',
    botq=['seldom', 'carry-on', 'condiments', 'metropolis', 'delayed', 'invention'],
    creditTop=52, creditColor='#8a5a1a', iconTitle=(140, 120, 1000, 380))

CAST = {
    'A': ['Student A', '#1a74b8', 'b1', '🙋‍♂️'], 'B': ['Student B', '#c03a8a', 'g1', '🙋‍♀️'],
    'Majid': ['Majid', '#1a74b8', 'b1', '👦'], 'Omar': ['Omar', '#c0571a', 'b2', '🧑'],
    'Reporter': ['Reporter', '#2a6f97', 'M', '🎤'], 'Khalid': ['Khalid', '#1a74b8', 'b1', '🏀'],
    'Michael': ['Michael', '#1a74b8', 'b2', '🧳'], 'Mr. Parker': ['Mr. Parker', '#3a5a8a', 'M', '👨‍💼'],
    'Faris': ['Faris', '#1a74b8', 'b1', '👦'], 'Adel': ['Adel', '#c0571a', 'b2', '🧑'],
    'Fadi': ['Fadi', '#1a74b8', 'b1', '🧑‍💼'], 'Adnan': ['Adnan', '#c0571a', 'b2', '🧑'],
    'Father': ['Father', '#3a5a8a', 'M', '👨'], 'Mother': ['Mother', '#b0407a', 'F', '👩'], 'Daughter': ['Daughter', '#e07a1a', 'g1', '👧'],
    'Agent': ['Check-in agent', '#2a6f97', 'M', '🧑‍✈️'], 'Passenger': ['Passenger', '#1a74b8', 'b1', '🧳'], 'Young man': ['Young man', '#1a74b8', 'b2', '🏄'],
    'Backpacker': ['Man with backpack', '#6b5b3e', 'b3', '🎒'], 'Pilot 1': ['Pilot', '#3a5a8a', 'M', '👨‍✈️'], 'Pilot 2': ['Pilot', '#2a9d8f', 'b2', '👨‍✈️'],
    'Parent': ['Parent', '#b0407a', 'F', '👩'], 'Son': ['Son', '#1a74b8', 'b1', '🧒'], 'Officer': ['Security officer', '#3a5a8a', 'M', '👮'],
    'C': ['Student C', '#2a9d8f', 'b2', '🙋'], 'Mona': ['Mona', '#e07a1a', 'g2', '👩'], 'Noura': ['Noura', '#b0407a', 'g1', '👧'],
    'Man': ['Man', '#6b5b3e', 'b3', '👳'], 'Woman': ['Woman', '#b0407a', 'g2', '🧕'],
}


def W(spec):
    """'word|عربي|emoji; ...' ← عناصر words"""
    out = []
    for x in spec.strip().split(';'):
        x = x.strip()
        if not x: continue
        w, a, *e = [y.strip() for y in x.split('|')]
        out.append([w, e[0] if e else '', a])
    return out

def Q(q, right, *wrong): return [q, [right, *wrong], 0]
def B(b, a, ans, *wr): return [b, a, ans, [ans, *wr]]
def MC(items, **kw): return mcq([Q(*x) for x in items], **kw)
def BL(items, **kw): return blank([B(*x) for x in items], **kw)

def gaps(tpl, opts):
    """قالبٌ فيه [ ] لكلّ فراغٍ: كلُّ فراغٍ يصيرُ سؤالَ اختيارٍ وحدَه، والباقي يبقى مكتوبًا.
    الفراغ يُكتب [the] أو [-] أو [a] أو [an]؛ '-' = لا أداة."""
    import re
    parts = re.split(r'(\[[^\]]*\])', tpl); idx = [i for i, p in enumerate(parts) if p.startswith('[')]
    out = []
    for k in idx:
        s = ''
        for i, p in enumerate(parts):
            if i == k: s += '___'
            elif i in idx: s += ('' if p == '[-]' else p[1:-1])
            else: s += p
        s = re.sub(r' +', ' ', s).strip(); ans = parts[k][1:-1]
        ans = 'no article' if ans == '-' else ans
        out.append([s, [ans] + [o for o in opts if o != ans], 0])
    return out

# ─── هيكلُ الوحدة: خمسةُ دروسٍ (٢+٢+٢+٢+٢ صفحات) ───
AR_L = {'a': '🗣️', 'b': '🧩', 'c': '🎧', 'd': '📖', 'e': '✍️'}
SPAN = {'a': (0, 1), 'b': (2, 3), 'c': (4, 5), 'd': (6, 7), 'e': (8, 9)}

def unit(n, s, ut, L):
    items = []
    for k in 'abcde':
        d = L[k]; a, b = SPAN[k]
        items.append(lesson(f'u{n}{k}', d['t'], d['ar'], (s + a, s + b), unit_t=ut, badge=AR_L[k], cast=CAST,
                            learn=d.get('learn', []), practice=d.get('practice', []), auto=d.get('auto', True)))
    return items

PAGE_NOTE = 'تمرينُ استماعٍ في الكتاب: لا يتوفّر تسجيلٌ مرفقٌ في هذه النسخة، فيقرؤه المعلّمُ/ـة أو تُستعمل تسجيلاتُ الكتاب الأصليّة.'

# ═══ المفردات (معانٍ عربية = إثراء) ═══
V = {
 '1a': W('fitness|اللياقة البدنية|🏃; work out|يمارس التمارين|🏋️; rock climbing|تسلّق الصخور|🧗; health food fanatic|مولعٌ بالأغذية الصحية|🥗; vegetarian|نباتيّ|🥦; herbal tea|شاي الأعشاب|🍵; puzzle|لغز|🧩; free time|وقت الفراغ|🕒; Internet addict|مدمن الإنترنت|📱; chat online|يدردش عبر الإنترنت|💬; devoted to|مخلص / مكرَّس لـ|💼; chores|الأعمال المنزلية|🧹; physical exercise|تمرين بدنيّ|💪; vacation|إجازة|🏖️'),
 '1f': W('always|دائمًا|t:100%; all the time|طوال الوقت|t:100%; usually|عادةً|t:50–99%; generally|عمومًا|t:50–99%; normally|في العادة|t:50–99%; frequently|كثيرًا|t:50–99%; often|غالبًا|t:50–99%; regularly|بانتظام|t:50–99%; sometimes|أحيانًا|t:20–49%; occasionally|من حين لآخر|t:20–49%; from time to time|من وقت لآخر|t:20–49%; once in a while|مرّة بعد مرّة|t:1–19%; now and then|بين الحين والآخر|t:1–19%; hardly ever|بالكاد / نادرًا جدًّا|t:1–19%; seldom|نادرًا|t:1–19%; rarely|قلّما|t:1–19%; never|أبدًا|t:0%'),
 '1r': W('exercise freak|شخص مولع بالتمارين|🏋️; turn (someone) off|لا يثير اهتمامه إطلاقًا|👎; anyway|على أيّ حال (لتغيير الموضوع)|➡️; you see|كما ترى (لتقديم شرح)|💡'),
 '1d': W('majority|الغالبية|📊; suffer from|يعاني من|🤕; findings|نتائج البحث|🔎; diet|نظام غذائي|🍽️; fresh produce|الخضار والفواكه الطازجة|🥬; moderate|معتدل|⚖️; protein|بروتين|🍗; grains|حبوب|🌾; fried food|طعام مقلي|🍟; concentration|التركيز|🎯; exam scores|درجات الاختبار|📝; energetic|نشيط|⚡; time management|إدارة الوقت|⏱️'),
 '1br': W('oily fish|سمك دهنيّ|🐟; spinach|سبانخ|🥬; broccoli|بروكلي|🥦; blueberries|توت أزرق|🫐; strawberries|فراولة|🍓; dark chocolate|شوكولاتة داكنة|🍫'),
 '2a': W('donate blood|يتبرّع بالدم|🩸; charity|عمل خيريّ|🤝; appointment|موعد|📅; outstanding|متميّز|🌟; leadership|القيادة|🧭; award|جائزة|🏆; encourage|يشجّع|👏; gather|يجتمع|👥; litter|نفايات متناثرة|🥤; infant|رضيع|👶; newborn|مولود جديد|🍼; captain|قائد الفريق|🧢'),
 '2r': W('to turn up|يظهر فجأة|👀; what about…?|ماذا عن…؟|❓; to be into something|مهتمّ بشيء / يحبّه|❤️; big break|فرصة كبيرة|🚀'),
 '2d': W('abroad|في الخارج|🌍; humanitarian|إنسانيّ / محبّ للإنسانية|🤲; relief|إغاثة / تخفيف|🩹; appoint|يعيّن|📜; metropolis|مدينة كبرى|🏙️; Crown Prince|وليّ العهد|👑; Governor|أمير المنطقة / محافظ|🏛️; honorary doctorate|دكتوراه فخرية|🎓; UNESCO World Heritage Site|موقع تراث عالمي|🏺'),
 '3a': W('flight|رحلة جوّية|✈️; gate|بوّابة الصعود|🚪; boarding|الصعود إلى الطائرة|🛫; ticket|تذكرة|🎫; passport|جواز سفر|🛂; check bags|يشحن الحقائب|🧳; carry-on|حقيبة اليد|🎒; suitcase|حقيبة سفر|🧳; delayed|متأخّرة|⏳; security check|التفتيش الأمنيّ|🛃; departure|المغادرة|🛫; belongings|الأمتعة الشخصية|👜; name tag|بطاقة الاسم|🏷️; boarding pass|بطاقة الصعود|🎟️; visa|تأشيرة|📄; vaccination|تطعيم|💉; travel agent|وكيل سفر|🧑‍💼; credit card|بطاقة ائتمان|💳'),
 '3r': W('kind of|نوعًا ما|〰️; pretty|جدًّا / إلى حدّ كبير|👍; pick up (a language)|يتعلّم (لغة) بسهولة|🗣️; exchange student|طالب تبادل|🎓'),
 '3d': W('unique|فريد|💎; run out of|ينفد منه|📉; dialect|لهجة|🗨️; recite|يتلو / يردّد حفظًا|📖; rich heritage|تراث غنيّ|🏺; buzzing|حيويّ ونابض بالحياة|🎉; atmosphere|الجوّ العامّ|🌆; accommodation|سكن|🏡; destination|وجهة|📍'),
 '4a': W('beef|لحم بقر|🥩; lamb|لحم ضأن|🍖; chicken|دجاج|🍗; sausage|نقانق|🌭; salmon|سلمون|🐟; shrimp|روبيان|🦐; crab|سلطعون|🦀; squid|حبّار|🦑; mango|مانجو|🥭; pineapple|أناناس|🍍; strawberries|فراولة|🍓; papaya|بابايا|🍈; avocado|أفوكادو|🥑; carrots|جزر|🥕; onions|بصل|🧅; peppers|فلفل|🫑; potatoes|بطاطس|🥔; beans|فاصولياء|🫘; butter|زبدة|🧈; cheese|جبن|🧀; milk|حليب|🥛; yogurt|لبن زبادي|🥣; cereal|رقائق الحبوب|🥣; bread|خبز|🍞; rice|أرز|🍚; corn oil|زيت الذرة|🌽; olive oil|زيت الزيتون|🫒; salt|ملح|🧂; pepper|فلفل أسود|🌶️; tea|شاي|🍵; coffee|قهوة|☕; flour|دقيق|🌾; sugar|سكّر|🍬'),
 '4q': W('a dozen|دزينة (١٢)|🥚; a carton|علبة كرتون|🥛; a box|صندوق|📦; a kilogram|كيلوغرام|⚖️; each|للواحد|1️⃣; half price|نصف السعر|🏷️; appetizer|مقبّلات|🥗; main dish|الطبق الرئيسي|🍛; dessert|حلوى|🍰; ingredients|مكوّنات|🧾; parsley|بقدونس|🌿; cucumbers|خيار|🥒; lemons|ليمون|🍋; garlic|ثوم|🧄; dates|تمر|🌴'),
 '4c': W('roast|يشوي في الفرن|🍗; fry|يقلي|🍳; grill|يشوي على الفحم / الشواية|🍔; boil|يسلق|🥘; steam|يطهو بالبخار|♨️; bake|يخبز|🎂'),
 '4r': W('you guys|يا جماعة (غير رسمي)|🧑‍🤝‍🧑; I can’t wait.|لا أطيق الانتظار|🤩; Everything’s under control.|كل شيء تحت السيطرة|✅; I’ve had more than enough.|اكتفيت تمامًا|🙅'),
 '4d': W('native to|موطنه الأصلي|🌎; explorer|مستكشف|🧭; poisonous|سامّ|☠️; diplomat|دبلوماسيّ|🤝; cultivate|يزرع|🌱; ripe|ناضج|🍑; voyage|رحلة بحرية|⛵; treasured|ثمين|💎; mash|يهرس|🥄; chop|يقطّع|🔪'),
 '5a': W('invention|اختراع|💡; printing press|آلة الطباعة|🖨️; high-tech|عالي التقنية|🤖; portable|محمول|👜; resolution|دقّة الصورة|🔍; widespread|منتشر|🌐; commercially|تجاريًّا|🏪; household device|جهاز منزليّ|🏠; microwave oven|فرن ميكروويف|📡; by accident|بالصدفة|🎲; recharge|إعادة الشحن|🔋; clumsy|ثقيل / غير عمليّ|🧱'),
 '5r': W('long time no see|لم أرك منذ زمن|👋; …er|(صوت تردّد)|🤔; what have you been up to?|ماذا كنت تفعل مؤخرًا؟|❓; congratulations|مبروك|🎉; settle down|يستقرّ (يتزوّج)|💍'),
 '5d': W('technique|أسلوب / تقنية|🛠️; sequence|تسلسل|🔢; interrupt|يقاطع|⏸️; miniature|نموذج مصغّر|🧸; innovation|ابتكار|🚀; accomplish|ينجز|✅; special effects|مؤثّرات خاصة|🎬; audience|الجمهور|👥; illusion|وهم بصريّ|🪄; revolutionary|ثوريّ|⚡'),
 '6a': W('quality of life|جودة الحياة|🌿; efficient|فعّال|⚙️; punctual|دقيق في المواعيد|⏰; fare|أجرة السفر|🎫; crime rate|معدّل الجريمة|🚔; commuter|من يتنقّل يوميًّا للعمل|🚆; traffic|الازدحام المروريّ|🚗; cost of living|تكلفة المعيشة|💰; green areas|المساحات الخضراء|🌳; public transportation|المواصلات العامة|🚌'),
 '6r': W('a bit|قليلًا|🤏; run down|متهالك / يحتاج إصلاحًا|🏚️; definitely|بالتأكيد|💯; the only thing is that…|المشكلة الوحيدة أنّ…|☝️; you can’t have it all|لا يمكن أن تحصل على كل شيء|⚖️'),
 '6d': W('consecutive|متتالٍ|🔗; aspect|جانب / وجه|🔷; leading|رائد / الأهمّ|🥇; landmark|معلم بارز|🗼; sculpture|منحوتة|🗿; pedestrian|مشاة|🚶; heritage|تراث|🏺; blend|مزيج|🎨; scuba diver|غوّاص|🤿; coral reef|شعاب مرجانية|🪸'),
 '6w': W('asset|ميزة / رصيد|💎; aim|هدف|🎯; natural resources|موارد طبيعية|⛽; potential|إمكانات|🌱; investors|مستثمرون|💼; telecommunications|الاتصالات|📡; conclusion|خاتمة|🏁; topic sentence|الجملة الرئيسية|📌'),
 'E1': W('endangered species|أنواع مهدّدة بالانقراض|🐯; vulnerable|معرَّض للخطر|⚠️; habitat|موطن طبيعيّ|🌲; conservation|حماية البيئة|🌍; predator|مفترس|🦁'),
 'E2': W('pros and cons|الإيجابيات والسلبيات|⚖️; rapids|منحدرات النهر|🌊; ripcord|حبل فتح المظلة|🪂; altimeter|مقياس الارتفاع|📏; soaked|مبلَّل تمامًا|💦'),
}

# ═══════════════ الوحدة ١ — Lifestyles (٢–١١) ═══════════════
UT1 = 'Unit 1 · Lifestyles'

def U1():
    return unit(1, 2, UT1, {
        'a': dict(t='Listen and Discuss · Pair Work', ar='استمعْ وناقشْ · العملُ الثنائيّ', learn=[
            read('Check Your Lifestyle', [
                'Arthur is really into fitness. He works out at the gym regularly. He runs frequently, and he plays tennis twice a week. From time to time, Arthur goes rock climbing.',
                'Refaa is a health food fanatic. She normally eats vegetarian meals. She hardly ever eats meat. She never drinks coffee, but she loves herbal tea. Sometimes she drinks six cups a day.',
                'John hates any type of physical exercise. He enjoys challenging puzzles like sudoku. He spends most of his free time playing video games or solving puzzles in magazines.',
                'Josh is an Internet addict. He seldom spends less than three hours a day on the computer. While he’s chatting online, he often checks his cell phone for text messages.',
                'Noura wants to be an artist. After school, she always does her homework and helps with the chores. Then she paints for at least two hours every evening. She says it makes her feel happy.',
                'Martin works very hard. He always takes work home from the office, and he rarely takes a vacation. He’s really devoted to his job.'],
                page=2, h='Which of the people are you most like? Why?', ar='أيُّ هذه الشخصياتِ تُشبهُك؟'),
            words(V['1a'], page=2, h='Words from the articles', ar='مفرداتُ المقالات (المعاني: إثراء)'),
            dialog([['A', 'So, Martin, how often do you watch TV?'], ['B', 'I seldom watch TV. I have no time.']], page=3, h='Ask and answer. Role-play the people in the article.', ar='مثِّلْ دورَ إحدى الشخصيات'),
        ], practice=[
            sort(['frequency — تكرار', 'not frequency — ليست تكرارًا'], [['regularly', 0], ['twice a week', 0], ['from time to time', 0], ['hardly ever', 0], ['never', 0], ['frequently', 0], ['seldom', 0], ['gym', 1], ['sudoku', 1], ['herbal tea', 1], ['coffee', 1], ['painting', 1]], page=3, h='Vocabulary: which words tell about frequency (how often)?', ar='أيُّ الكلماتِ تدلُّ على التكرار؟'),
            MC([('How often does Arthur go rock climbing?', 'From time to time.', 'Twice a week.', 'Never.'),
                ('How frequently does John exercise?', 'He never does. He hates exercise.', 'Regularly.', 'Twice a week.'),
                ('How often does Refaa eat meat?', 'Hardly ever.', 'Every day.', 'Normally.'),
                ('How long does Josh spend on the Internet?', 'Seldom less than three hours a day.', 'Twenty minutes a day.', 'Only on weekends.'),
                ('How much time does Noura spend painting?', 'At least two hours every evening.', 'Ten minutes a day.', 'All day long.'),
                ('How often does Martin go on vacation?', 'Rarely.', 'Always.', 'Twice a year.')],
               page=3, h='Comprehension: answer the questions about the people.', ar='أجبْ عن الأسئلة'),
            tf([['Refaa never drinks coffee.', True], ['Josh sometimes checks his cell phone while chatting online.', True, 'He often checks it.'], ['Martin always takes a vacation.', False, 'He rarely takes a vacation.'], ['Noura paints before she does her homework.', False, 'She paints after homework and chores.'], ['Arthur plays tennis twice a month.', False, 'Twice a week.']], page=2, h='إثراء: True or false?', ar='إثراء: صحيحة أم خطأ؟'),
            write(prompt='Answer the questions about your habits and routines (Your Profile). Example: I spend about two hours a day on the Internet.', ideas=['How many hours a day do you watch TV?', 'How often do you exercise?', 'How often do you go shopping?', 'How many hours a day do you sleep?', 'What two activities do you do very often?'], page=3, h='Your Profile', ar='ملفُّك الشخصيّ: عاداتُك وروتينُك'),
        ]),
        'b': dict(t='Grammar', ar='القواعد: المضارعُ البسيط وظروفُ التكرار', learn=[
            grammar(['Do you usually drink coffee? · Does he/she usually drink coffee?', 'I rarely drink coffee. · He/She drinks coffee now and then.', 'Adverbs of frequency usually come BEFORE the verb, but AFTER the verb be: I’m usually a salad-and-fruit person.', 'Expressions such as all the time, now and then, once in a while, twice a week, once a month, every two months usually come at the END of the sentence.', 'Some adverbs and expressions can come at the beginning: Sometimes Hameed works late. From time to time, he brings work to do at home.'], page=4, note='المضارعُ البسيط للعادات. ظرفُ التكرار يأتي قبل الفعل وبعد فعل be، وعباراتُ التكرار (twice a week…) في آخر الجملة.'),
            words(V['1f'], page=4, h='Adverbs/Expressions of Frequency', ar='ظروفُ التكرار (من الأكثر إلى الأقلّ)'),
            grammar(['Q: How often do you use your cell phone?   A: I use it 20 times a day.', 'Q: How much time do you spend in the shower?   A: I spend about 5 minutes.', 'Q: How long do you spend on your homework?   A: I spend about 2 hours every night.'], page=4, note='How often = كم مرّة · How much time / How long = كم من الوقت'),
            dialog([['A', 'What does Adnan normally do in the evening?'], ['B', 'He usually studies.']], page=5, h='Work with a partner. Ask and answer questions about people’s habits.', ar='اسألْ زميلَك وأجِب'),
        ], practice=[
            BL([('Ibrahim', 'talks on the phone.', 'rarely', 'constantly', 'always'),
                ('My brother', 'checks his email.', 'often', 'occasionally', 'never'),
                ('I surf on the Internet', '.', 'once in a while', 'sometimes', 'all the time'),
                ('Qassim', 'arrives at work on time.', 'hardly ever', 'always', 'usually'),
                ('Maha drinks tea instead of coffee', '.', 'from time to time', 'usually', 'often')],
               page=4, h='A. Rewrite the sentences in the opposite. Use the words in parentheses.', ar='اكتبِ الجملةَ بعكسِ المعنى باستعمالِ الكلمةِ المطلوبة'),
            ordr(['How often does Ibrahim talk on the phone?', 'How often does your brother check his email?', 'How often do you surf on the Internet?', 'How often does Qassim arrive at work on time?', 'How often does Maha drink tea instead of coffee?'], page=4, h='B. Now ask questions about the people in exercise A.', ar='رتِّبِ الكلماتِ لتكوِّنَ سؤالًا بـ How often'),
            MC([('Adverbs of frequency usually come ___ the verb.', 'before', 'after', 'at the end of'),
                ('Adverbs of frequency come ___ the verb be.', 'after', 'before', 'instead of'),
                ('“I use it 20 times a day.” Which question?', 'How often do you use your cell phone?', 'How much time do you spend in the shower?', 'How long do you spend on your homework?'),
                ('“I spend about 2 hours every night.” Which question?', 'How long do you spend on your homework?', 'How often do you use your cell phone?', 'How many hours do you sleep?')],
               page=4, h='Check the rules.', ar='تحقّقْ من القواعد'),
            write(prompt='E. Write sentences about things you usually/always do and you seldom/never do. Write at least two false sentences. Read them to your partner. Can your partner guess which are true and which are false?', ideas=['I usually hang out with my friends at the mall.', 'I never watch TV on the weekend.', 'I normally get a haircut every two months.'], page=5, h='True or false? Write sentences.', ar='اكتبْ جملًا صحيحةً وأخرى خاطئةً ودَعْ زميلَك يخمّن'),
        ]),
        'c': dict(t='Language in Context · Pronunciation · Conversation', ar='اللغةُ في السياق · النطق · المحادثة', learn=[
            page(6, note='الصورةُ في الكتاب: غرفةُ Tom. ماذا تعرفُ عن نمطِ حياتِه؟ مثال: He usually does his homework on the computer.', h='Language in Context', ar='انظرْ إلى صورةِ الغرفة'),
            page(6, note=PAGE_NOTE + ' (Listening: Musa, a professional football player — write true or false.)', h='5 Listening', ar='الاستماع'),
            read('Pronunciation: do you', ['Do you have a cell phone?', 'Where do you live?', 'How often do you get a haircut?', 'How much time do you spend on the Internet?'], page=6, h='Listen. Notice how do and you are said together as one word. Then practice.', ar='لاحظْ نطقَ do you كأنها كلمةٌ واحدة'),
            dialog([['Majid', 'How often do you go to the gym?'], ['Omar', 'I work out every day, except weekends. I’m a bit of an exercise freak.'], ['Majid', 'Exercise turns me off.'], ['Omar', 'Anyway, what are you doing now?'], ['Majid', 'I’m checking my email.'], ['Omar', 'How much time do you spend on the Internet?'], ['Majid', 'A lot. I take my smartphone with me wherever I go. My friends say that my smartphone is really my best friend. You see, I can access the Internet almost everywhere.']], page=7, h='Conversation', ar='استمعْ إلى المحادثة', title='At the Gym'),
            words(V['1r'], page=7, h='Real Talk', ar='تعابيرُ من الحياة اليومية'),
        ], practice=[
            MC([('Does Omar exercise a lot?', 'Yes, he does. He works out every day except weekends.', 'No, he doesn’t.', 'Only on weekends.'),
                ('Does exercise turn Majid off?', 'Yes, it does.', 'No, he loves it.', 'Only at the gym.'),
                ('Does Majid spend a lot of time on the Internet?', 'Yes, he does.', 'No, he doesn’t.', 'He doesn’t have a smartphone.'),
                ('Why can Majid check his email frequently?', 'Because he takes his smartphone everywhere and can access the Internet almost everywhere.', 'Because he works at the gym.', 'Because Omar sends him emails all day.')],
               page=7, h='About the Conversation', ar='أسئلةٌ عن المحادثة'),
            match(['exercise freak', 'turn (someone) off', 'Anyway', 'You see'], ['someone who exercises a lot', 'does not interest at all', 'a word to introduce a change in topic', 'a phrase to introduce an explanation'], page=7, h='Real Talk: match.', ar='صِلِ التعبيرَ بمعناه', sayL=['exercise freak', 'turn someone off', 'Anyway', 'You see']),
            write(prompt='Your Turn: Interview your partner about Internet use (frequency, number of hours, purpose, type of connection, where).', ideas=['How often do you …?', 'How many hours a day …?', 'What do you use it for?'], page=7, h='Your Turn', ar='أجرِ مقابلةً مع زميلِك'),
            write(prompt='Work in a group. Talk about your pastimes and routines: How much time do you spend… on your homework? on the phone? on the Internet? in the shower? shopping? exercising? with your family? with your friends?', ideas=['I spend about … on …', 'I hardly ever …'], page=6, h='7 About You', ar='تحدّثْ عن هواياتِك وروتينِك'),
        ]),
        'd': dict(t='Reading: Do College Students Have a Healthy Lifestyle?', ar='القراءة: هل لدى طلابِ الجامعةِ نمطُ حياةٍ صحّيّ؟', learn=[
            read('Do College Students Have a Healthy Lifestyle?', [
                'The majority of college students seem to be quite healthy. They don’t suffer from health issues that older people have because they are still young. However, that doesn’t mean they shouldn’t try to improve their lifestyle. We carried out research at a local college to find the truth about students’ lifestyle: their eating, sleeping, and exercise habits.',
                'Our findings below show that the Average Student Diet differs greatly from that of a Healthy Diet. A healthy diet contains plenty of fresh produce, and moderate amounts of protein and grains. Yet, the diet of most students consists mainly of rice and noodles. It also contains a lot of fried food, which suggests that they eat too much fast food and need to add more fresh fruit and vegetables to their diet.',
                'Getting the required amount of sleep is another important factor in students’ health. Studies have shown that it has a positive effect on memory and concentration. We recorded the sleeping habits of three college students for one semester. The Sleep and Test Scores results in the graph below support this theory: when the students got enough sleep, their exam scores were much higher. On average, however, most of them only get about six hours of sleep every night.',
                'Finally, we interviewed students to find out how much they exercise. The Student Exercise graph below shows that the majority work out for at least 30 minutes a day. This is positive, because students who get enough exercise are usually happier, more energetic, and find it easier to pay attention.',
                'Unfortunately, many college students are so busy focusing on their studies that they don’t take time to look after themselves. All it takes is some good time management. Healthy habits can help them succeed in their classes, so they should try to get enough sleep, eat well, and exercise.'],
                page=8, h='Before Reading: Look at the graphs. What do you think the article will say about college students?', ar='اقرأِ المقال'),
            words(V['1d'], page=8, h='Words from the article', ar='مفرداتُ المقال (المعاني: إثراء)'),
            read('Read and discuss: foods that boost brain power', ['Many studies agree that certain foods can boost brain power and memory. These include oily fish (tuna, salmon, sardines), green vegetables (spinach, kale, broccoli), berries (blueberries, blackberries, strawberries), and dark chocolate. What do you think? What other foods do you know about that are beneficial and in what ways?'], page=9, h='Discussion B', ar='اقرأْ وناقشْ'),
        ], practice=[
            tf([['The writer thinks that most college students have healthy habits.', False, 'The research shows their diet and sleep are not healthy enough.'], ['The diet of most students doesn’t contain enough fruit and vegetables.', True], ['It’s probably not a good idea to stay up late studying before an exam.', True, 'Enough sleep gives higher exam scores.'], ['Most college students don’t get enough daily exercise.', False, 'The majority work out at least 30 minutes a day.'], ['If students manage their time better, they can have a healthier lifestyle.', True]], page=9, h='After Reading: Answer true or false.', ar='صحيحة أم خطأ؟'),
            MC([('The diet of most students consists mainly of …', 'rice and noodles', 'fresh produce', 'fish and vegetables'),
                ('How many hours of sleep do most of the students get on average?', 'about six hours', 'about nine hours', 'about three hours'),
                ('Sleep has a positive effect on …', 'memory and concentration', 'diet', 'fried food'),
                ('Students who get enough exercise are usually …', 'happier, more energetic, and pay attention more easily', 'sleepier', 'heavier')],
               page=8, h='إثراء: Reading check', ar='إثراء: فهمُ المقروء'),
            write(prompt='Discussion: How does your diet compare to the ones shown in the graphs? Do you think you get enough exercise every day? Does the amount of sleep you get affect your test scores?', ideas=['My diet is …', 'I usually sleep …', 'I think I get enough / not enough exercise because …'], page=9, h='Discussion A', ar='ناقشْ وأجِبْ كتابةً'),
            write(prompt='Project: Do a survey in your group about how often and how long members spend on: chores, homework, a hobby/sport, watching TV, the Internet, shopping, using a cell phone.', ideas=['How often do you …?', 'How long do you spend on …?'], page=9, h='10 Project', ar='مشروع: استبيانٌ عن العاداتِ والهوايات'),
        ]),
        'e': dict(t='Writing · All, Both, Neither, None', ar='الكتابة · all / both / neither / none', learn=[
            grammar(['Cohesion means the way sentences link together. Pronouns and possessive adjectives link ideas: Teenagers who play a sport say they often become friends with their teammates.', 'Pronouns help avoid repeating the same word: Football is popular because it is fun. It has simple rules, so it is easy to learn.', 'Pronouns can refer to one word or a group of words: Playing a team sport is beneficial because it keeps young people in shape and teaches them about cooperation.'], page=10, note='الترابطُ (Cohesion): استعملِ الضمائرَ وصفاتِ الملكيةِ لربطِ الجمل وتجنُّبِ التكرار'),
            grammar(['All / Both / Neither / None + of + object pronoun + verb', 'Both / Neither refer to two people or two things: Both of them are teachers. · Neither of them is a math teacher. (singular verb)', 'All / None refer to three or more: All of them are teachers. · None of them are math teachers.', 'All / Both can go after the auxiliary verb and before the main verb: They are both teachers. · They can all speak English. · We both teach science.'], page=11, note='both / neither لاثنين، وall / none لثلاثةٍ فأكثر'),
        ], practice=[
            MC([('they (line 3) refers to …', 'college students', 'older people', 'the researchers'),
                ('their (line 5) refers to …', 'college students', 'the college', 'older people'),
                ('It (line 15) refers to …', 'the diet of most students', 'rice', 'the graph'),
                ('it (line 20) refers to …', 'getting the required amount of sleep', 'memory', 'the semester'),
                ('their (line 22) refers to …', 'the students', 'the researchers', 'the graph'),
                ('them (line 23) refers to …', 'the (college) students', 'exam scores', 'the studies'),
                ('who (line 27) refers to …', 'students', 'graphs', 'the majority'),
                ('themselves (line 30) refers to …', 'college students', 'the writers', 'teachers')],
               page=10, h='B. Look back at the Reading on page 8. What do the pronouns or possessive adjectives refer to?', ar='إلى ماذا يعودُ كلُّ ضمير؟'),
            BL([('Teenagers in my country are obsessed with', 'computers.', 'their', 'them', 'they'),
                ('The majority of', 'spend an average of two to three hours a day on the computer.', 'them', 'they', 'their'),
                ('The majority of them spend an average of two to three hours a day on the computer.', 'regularly surf the Internet to learn about things that interest them.', 'They', 'Them', 'It'),
                ('They regularly surf the Internet to learn about things that interest', '.', 'them', 'they', 'their'),
                ('They sometimes use', 'to do research for school.', 'them', 'their', 'they'),
                ('They say that', 'is a great way to keep in touch with their friends.', 'it', 'they', 'them'),
                ('They say that it is a great way to keep in touch with', 'friends.', 'their', 'them', 'they'),
                ('There are other teenagers', 'just prefer to play video games.', 'who', 'they', 'which'),
                ('But most of all,', 'is simply entertaining.', 'it', 'they', 'them')],
               page=10, h='C. Complete the text with suitable pronouns.', ar='أكملْ بالضميرِ المناسب'),
            MC([('Survey: Noura — no, Maha — no (Are you a vegetarian?). → ___ of them is a vegetarian.', 'Neither', 'Both', 'All'),
                ('Survey: Noura — no, Maha — no (Do you often eat junk food?). → ___ of them often eats junk food.', 'Neither', 'Both', 'All'),
                ('Noura and Maha can cook. → ___ of them can cook.', 'Both', 'Neither', 'None'),
                ('Noura and Maha work out regularly. → ___ of them work out regularly.', 'Both', 'Neither', 'None'),
                ('Noura, Maha, and Badria: no one is a vegetarian. → ___ of them is a vegetarian.', 'None', 'All', 'Both'),
                ('Only Badria often eats junk food. → ___ of them often eat junk food.', 'Not all', 'All', 'Both'),
                ('Noura, Maha, and Badria can cook. → ___ of them can cook.', 'All', 'None', 'Neither'),
                ('Badria doesn’t work out regularly, but the others do. → ___ of them work out regularly.', 'Not all', 'All', 'None')],
               page=11, h='A–B. Look at the survey (Noura, Maha, Badria). Choose the correct word.', ar='انظرْ إلى الاستبيانِ في الصفحة واخترِ الكلمةَ الصحيحة'),
            write(prompt='D. Write a report about one or more of the most common habits and/or pastimes among young people in your country. Use information from your survey. Remember to use adverbs of frequency and pronouns.', ideas=['Most teenagers …', 'They usually …', 'They spend about … a day on …'], page=10, h='Write a report', ar='اكتبْ تقريرًا عن عاداتِ الشباب'),
        ]),
    })

# ═══════════════ الوحدة ٢ — Life Stories (١٢–٢١) ═══════════════
UT2 = 'Unit 2 · Life Stories'

def U2():
    return unit(2, 12, UT2, {
        'a': dict(t='Listen and Discuss · Pair Work', ar='استمعْ وناقشْ: أشخاصٌ في الأخبار', learn=[
            read('People in the News', [
                'THE GIFT OF LIFE. Trent Olsen donated blood for the 100th time on Wednesday, June 23rd. Trent made his first donation at the Red Crescent Mobile Blood Donor Clinic when he was in his 20s. He said, “It started when some colleagues and I saw the mobile clinic parked outside our office. We all decided to give blood. I continued regularly after that because I thought it was the right thing to do. I didn’t have a lot of money for charity, so it was my way of helping others.” Every eight weeks, Trent makes his next appointment to give blood at the Fairview Clinic. One donation can save up to three lives. Thank you, Trent!',
                'ATHLETE OF THE YEAR. Congratulations to Ahmed Jamal who was awarded “Athlete of the Year” for his outstanding leadership in sports. Ahmed, 16, received the award from the school principal in a ceremony at Al Marwah High School on Monday evening.',
                'HIS STORY. Ahmed was born with a crippling disease that made it difficult for him to walk. But that didn’t stop him from playing his favorite sport – football. Ahmed explained, “I used to love watching AFC games, and my older brother, Ali, played football in high school. When I was 12, he taught me to play in the park. My family really encouraged me, so I got in touch with other kids like me and we formed a team.” Ahmed and his team compete in the Special Olympics Junior League. He is team captain and this year’s highest scorer. Ahmed is an example to all young athletes.',
                'BLUE FLAG FOR SUNSET. Over one hundred employees from local hotels and restaurants gathered at Sunset Beach again on Tuesday for a clean-up operation. The employees combed the beach for plastic bottles, bags, cans, and other litter. Last year, hotel and restaurant owners in the community decided to take responsibility for keeping the beach clean. Their efforts are a big success, and Sunset Beach was awarded the Blue Flag by the Foundation for Environmental Education.',
                'NEWBORN. David and Mary Ann Taylor are the proud parents of twins. Linda and Jenny were born at Newton Maternity Hospital on Monday, June 21st. Mother and infants are in good health. We wish the parents and the babies all the best.'],
                page=12, h='Do you have a “People in the News” column in your local newspaper? What kind of information does it include?', ar='أشخاصٌ في الأخبار'),
            words(V['2a'], page=12, h='Words from the news stories', ar='مفرداتٌ من الأخبار (المعاني: إثراء)'),
            dialog([['A', 'What award did Ahmed receive?'], ['B', 'He received “Athlete of the Year.”'], ['A', 'Where were you born?'], ['B', 'I was born in Madinah.']], page=13, h='Ask and answer about the people in the stories. Then about your past.', ar='اسألْ وأجِبْ'),
        ], practice=[
            match(['gave to charity', 'an arrangement to meet', 'excellent', 'supported someone to succeed', 'got together / met', 'a baby'], ['donated', 'appointment', 'outstanding', 'encouraged', 'gathered', 'infant'], page=13, h='A. Vocabulary. Find words in the text that mean:', ar='أوجدِ الكلمةَ في النصِّ التي تعني', sayL=['donated', 'appointment', 'outstanding', 'encouraged', 'gathered', 'infant']),
            MC([('Why did Trent continue to give blood?', 'He thought it was the right thing to do (his way of helping others).', 'He was paid for it.', 'The clinic was near his house.'),
                ('How often does Trent give blood?', 'Every eight weeks.', 'Every day.', 'Once a year.'),
                ('Why was it difficult for Ahmed to walk?', 'He was born with a crippling disease.', 'He broke his leg.', 'He was too young.'),
                ('Who taught Ahmed to play football?', 'His older brother, Ali.', 'The school principal.', 'His team captain.'),
                ('Why did the employees gather at the beach?', 'For a clean-up operation.', 'For a football game.', 'For a ceremony.'),
                ('When were the twins born?', 'On Monday, June 21st.', 'On Wednesday, June 23rd.', 'On Tuesday.')],
               page=13, h='B. Comprehension. Answer the questions.', ar='أجبْ عن الأسئلة'),
        ]),
        'b': dict(t='Grammar', ar='القواعد: الماضي البسيط · used to', learn=[
            grammar(['Did you/he/she/they live in Riyadh? Yes, I/he/she/they did. · No, I/he/she/they didn’t.', 'Where did you live? I lived in Riyadh. · What did you wear? I wore formal clothing. · Where did you work? I didn’t work in an office.'], page=14, note='الماضي البسيط: Did + فاعل + المصدر. الجملةُ المثبتة بالفعلِ في الماضي، والمنفيّة didn’t + المصدر'),
            grammar(['I was born in Syria. · The twins were born on June 21st.', 'Michael was raised in Montreal. · His parents were married in Tabuk. · The team was called The Lions. · He was educated in private schools.', 'Passive in the past: was/were + past participle (to be raised, to be married, to be called, to be educated).'], page=14, note='be born والمبنيّ للمجهول في الماضي: was/were + التصريف الثالث'),
            grammar(['Use used to for past habits and states.', 'When I was little, I used to play with toys. · I didn’t use to play video games.', 'Did you use to play with dolls? Yes, I did. / No, I didn’t.', 'What did you use to play with? I used to play with toy cars.'], page=14, note='used to للعاداتِ والحالاتِ في الماضي. في النفي والسؤال: didn’t use to / Did you use to'),
            dialog([['A', 'When was the first time you rode a bike?'], ['B', 'I first rode a bike when I was four.'], ['A', 'When was the last time you rode a bike?'], ['B', 'I last rode a bike the day before yesterday. I rode it to school.']], page=15, h='Ask and answer about the first and last time you did the activities.', ar='اسألْ وأجِبْ: أوّلُ مرّةٍ وآخرُ مرّة'),
        ], practice=[
            BL([('Let me tell you how I', 'my best friend.', 'met', 'meet', 'was meeting'),
                ('Yousef and I', 'to the same elementary school.', 'went', 'go', 'goed'),
                ('Yousef', 'a new 6th grade student, and the teacher asked me to show him around during his first week.', 'was', 'were', 'is'),
                ('Yousef was a new 6th grade student, and the teacher', 'me to show him around during his first week.', 'asked', 'ask', 'asking'),
                ('I', 'to help out, and we spent every day together.', 'agreed', 'agree', 'agreeing'),
                ('I agreed to help out, and we', 'every day together.', 'spent', 'spend', 'spended'),
                ('Yousef', 'in Abha, and his family moved when his father got a new job in Jeddah.', 'grew up', 'grow up', 'grows up'),
                ('Yousef grew up in Abha, and his family', 'when his father got a new job in Jeddah.', 'moved', 'move', 'moves'),
                ('Yousef grew up in Abha, and his family moved when his father', 'a new job in Jeddah.', 'got', 'get', 'gets'),
                ('He', 'anyone, so I introduced him to my friends and classmates.', 'didn’t know', 'doesn’t know', 'not knew'),
                ('He didn’t know anyone, so I', 'him to my friends and classmates.', 'introduced', 'introduce', 'introducing'),
                ('After school, he', 'with me to football practice.', 'came', 'come', 'comes'),
                ('At first, he just', ', but then he wanted to play.', 'watched', 'watch', 'watches'),
                ('At first, he just watched, but then he', 'to play.', 'wanted', 'want', 'wants'),
                ('He', 'well at first, but he tried very hard.', 'didn’t play', 'doesn’t play', 'not played'),
                ('He didn’t play well at first, but he', 'very hard.', 'tried', 'try', 'trys')],
               page=15, h='C. Complete the paragraph with the past tense form of the verbs.', ar='أكملِ الفقرةَ بالماضي البسيط'),
            MC([('Michael ___ raised in Montreal.', 'was', 'were', 'is'),
                ('His parents ___ married in Tabuk.', 'were', 'was', 'are'),
                ('The twins ___ born on June 21st.', 'were', 'was', 'did'),
                ('When I was little, I ___ play with toys.', 'used to', 'use to', 'am used to'),
                ('I ___ use to play video games.', 'didn’t', 'don’t', 'wasn’t'),
                ('___ you use to play with dolls?', 'Did', 'Do', 'Were'),
                ('Where ___ you live? I lived in Riyadh.', 'did', 'do', 'were')],
               page=14, h='Check the grammar (examples from the page).', ar='تحقّقْ من القواعد'),
            write(prompt='A–B. Make sentences about yourself: be born · say my first word at the age of… · go to school at the age of… · grow up · start walking at the age of… · first use a computer at the age of… Then list things you used to do / didn’t use to do.', ideas=['I was born in …', 'I started walking at the age of …', 'I used to …', 'I didn’t use to …'], page=14, h='About me', ar='اكتبْ عن نفسِك'),
        ]),
        'c': dict(t='Listening · Pronunciation · Conversation', ar='الاستماع · النطق · المحادثة', learn=[
            page(16, note='الصورةُ القديمة (Kano, Nigeria, 1860): خمِّنْ ماذا كان الناسُ يفعلون وما لا يفعلون. مثال: People used to walk or ride donkeys and camels in the city. · People didn’t use to drive cars and trucks in the city.', h='Old photo', ar='انظرْ إلى الصورة'),
            page(16, note=PAGE_NOTE + ' (Listening: the biography of His Royal Highness Prince Sultan bin Salman Al Saud — number the events 1 to 8.)', h='5 Listening', ar='الاستماع'),
            read('Pronunciation: used to', ['I used to play with dolls.', 'He used to live next door to me.', 'Mona used to teach English.', 'They used to work together.'], page=16, h='Listen to the pronunciation of used to. Then practice.', ar='لاحظْ نطقَ used to'),
            dialog([['Reporter', 'Your basketball team, The Falcons, is now leading the Junior League. So, how did the team start?'], ['Khalid', 'Our coach posted a note on the bulletin board at our high school asking for players. The team was formed from the group of hopeful athletes that turned up at the gym.'], ['Reporter', 'Do you still have the original team members?'], ['Khalid', 'Yeah. Charlie and Dave are forwards, Carlos plays shooting guard, and I’m the point guard. But Trevor…'], ['Reporter', 'What about your center forward? When did he join the team?'], ['Khalid', 'Trevor came along a few months later. He used to play on another team, but he wasn’t into the attitude of the players. He said they weren’t serious enough, so he joined our team.'], ['Reporter', 'Where did you practice, and where did you play?'], ['Khalid', 'We used to practice in the school gym, but now we use the sports center. It has better facilities. We started in B Division, but now we’re in A Division.'], ['Reporter', 'When did your first big break come?']], page=17, h='Conversation', ar='استمعْ إلى المقابلة', title='The Falcons'),
            words(V['2r'], page=17, h='Real Talk', ar='تعابيرُ من الحياة اليومية'),
        ], practice=[
            MC([('How and where did the team members meet?', 'They turned up at the gym after the coach posted a note at school.', 'They met at a football stadium.', 'They were friends in elementary school.'),
                ('Were all the players originally on the team?', 'No. Trevor came along a few months later.', 'Yes, all of them.', 'No. Khalid joined last.'),
                ('Where did they use to practice?', 'In the school gym.', 'At the sports center.', 'In the park.'),
                ('Why did Trevor leave the other team?', 'He wasn’t into the attitude of the players; they weren’t serious enough.', 'He was too tall.', 'The coach asked him to.'),
                ('Why did the team change gyms?', 'The sports center has better facilities.', 'The school gym was closed.', 'It was cheaper.')],
               page=17, h='About the Conversation', ar='أسئلةٌ عن المحادثة'),
            match(['to turn up', 'What about…?', 'to be into something', 'big break'], ['to appear unexpectedly', 'used to introduce a new topic', 'to be interested in, to like', 'important opportunity'], page=17, h='Real Talk: match.', ar='صِلِ التعبيرَ بمعناه', sayL=['to turn up', 'What about', 'to be into something', 'big break']),
            write(prompt='Your Ending: What do you think Khalid’s answer was? (1) When Trevor joined our team. (2) When we won an important tournament. (3) When we beat the best team in Division B by 20 points. (4) Your idea.', ideas=['I think Khalid answered …'], page=17, h='Your Ending', ar='ما الذي أجابَ به Khalid برأيك؟'),
            write(prompt='7 About You: Where were you born? Where did you grow up? Did you use to live in a different place? What games did you use to play? Where did you meet your best friend?', ideas=['I was born in …', 'I grew up in …', 'I used to play …', 'I met my best friend …'], page=16, h='About You', ar='عنك أنت'),
        ]),
        'd': dict(t='Reading: The King of Saudi Arabia', ar='القراءة: ملكُ المملكةِ العربيّةِ السعوديّة', learn=[
            read('The King of Saudi Arabia', [
                'The Custodian of the Two Holy Mosques King Salman bin Abdulaziz Al Saud was born in Riyadh on December 31, 1935. He was educated at the Princes’ School in Riyadh where he studied sciences, religion, and the Holy Qur’an. He was appointed Crown Prince of the Kingdom of Saudi Arabia and Deputy Prime Minister by his predecessor, King Abdullah bin Abdulaziz, on June 18, 2012. Crown Prince Salman became the King of Saudi Arabia and the Custodian of the Two Holy Mosques on January 23, 2015.',
                'King Abdulaziz appointed young Prince Salman as the Emir of Riyadh in March 1954, when he was just 19 years old. He served as Deputy Governor of Riyadh for just over a year. Then, he became Governor of Riyadh until 1960 and again from 1963 to 2011, when he became the Minister of Defense. He was also Honorary President of the Friends of the Red Crescent and President of the Higher Committee for the Development of Riyadh. The Prince helped Riyadh develop from a mid-sized town into a major urban metropolis. He attracted a lot of tourism, business, and investment in the Kingdom. Today, Riyadh is one of the richest cities in the world, and it is a major center of travel and trade.',
                'For over 50 years, in his capacity as a prince, His Royal Highness worked with many humanitarian groups that offer relief from natural and human disasters in the Kingdom and abroad. He continued this work as king, founding the King Salman Humanitarian Aid and Relief Centre for global aid. He also supported many cultural projects. He was Chairman of the Riyadh Charity for Sciences and President of the Prince’s Prize for the Memorization of the Holy Qur’an. With support from His Royal Highness, sites such as Al-Ahsa Oasis and the Hima Cultural Area were named UNESCO World Heritage Sites during his reign as king. This ensures they will be preserved for visitors to enjoy for years to come.',
                'The Custodian of the Two Holy Mosques King Salman bin Abdulaziz Al Saud holds many degrees and academic awards, including an honorary doctorate from the Islamic University of Madinah and the Kant Medal from the Berlin-Brandenburg Academy of Sciences and Humanities. He was also awarded an Honorary Doctorate in Literature from the University of Umm Al-Qura in Makkah.'],
                page=18, h='Before Reading: What do you know about the Custodian of the Two Holy Mosques King Salman bin Abdulaziz Al Saud?', ar='اقرأ'),
            words(V['2d'], page=18, h='Words from the reading', ar='مفرداتٌ من النصّ (المعاني: إثراء)'),
        ], practice=[
            match(['abroad', 'humanitarian', 'relief', 'appoint', 'metropolis'], ['in other countries', 'a person who helps others', 'taking away stress and pain', 'name someone for an important position', 'a big city'], page=19, h='A. Match each word with the meaning.', ar='صِلِ الكلمةَ بمعناها', sayL=['abroad', 'humanitarian', 'relief', 'appoint', 'metropolis']),
            MC([('Where did King Salman go to school?', 'At the Princes’ School in Riyadh.', 'In Makkah.', 'In the U.S.'),
                ('When was he appointed as Crown Prince of the Kingdom?', 'On June 18, 2012.', 'On January 23, 2015.', 'In March 1954.'),
                ('How did he help to change Riyadh?', 'He helped it develop from a mid-sized town into a major urban metropolis.', 'He moved the capital.', 'He closed the old market.'),
                ('When did he become the King of Saudi Arabia?', 'On January 23, 2015.', 'On June 18, 2012.', 'On December 31, 1935.')],
               page=19, h='B. Answer the questions about the reading.', ar='أجبْ عن الأسئلةِ حول النصّ'),
            tf([['He was appointed Emir of Riyadh when he was 19 years old.', True], ['He was born in Makkah.', False, 'He was born in Riyadh on December 31, 1935.'], ['Al-Ahsa Oasis was named a UNESCO World Heritage Site during his reign as king.', True], ['He founded the King Salman Humanitarian Aid and Relief Centre.', True]], page=18, h='إثراء: True or false?', ar='إثراء: صحيحة أم خطأ؟'),
            write(prompt='C–D. Write down important events in the life of King Salman and some of his accomplishments. Compare your answers with a partner.', ideas=['He was born in … in …', 'In 1954 he was appointed …', 'He helped Riyadh …', 'He founded …'], page=19, h='Events and accomplishments', ar='أحداثٌ وإنجازات'),
        ]),
        'e': dict(t='Writing · Time Expressions for the Past', ar='الكتابة · تعابيرُ الزمنِ في الماضي', learn=[
            page(20, note='خطٌّ زمنيٌّ لحياةِ الأمير سلطان بن سلمان في الكتاب. الأحداثُ مرتّبةٌ في التمرين أدناه.', h='Timeline', ar='الخطّ الزمنيّ'),
            grammar(['Prepositions of place: in Jeddah · in Saudi Arabia · in the world · on Earth · on an island · at school', 'Prepositions of time: on Monday · on June 3rd · at 8:00 a.m. · at noon · in 2001 · in May · in the winter · from 2007 to 2010', 'Time words: since, ago, then, when, before, after. I was raised in Abha. Then my family moved to Riyadh when I was twelve. I have lived here since I was twelve. We moved here two years ago. I learned to read before I went to school.'], page=20, note='in للمدنِ والدولِ والسنواتِ والشهور · on للأيّامِ والتواريخ · at للساعات'),
            grammar(['Last — last night, last Tuesday, last week, last month, last year, last summer', 'Yesterday — yesterday, yesterday morning, the day before yesterday', 'Ago — six years ago, two days ago, a week ago, five hours ago, ten minutes ago', 'When clauses: They didn’t go to school when they were four years old. · When I was a child, I used to play with my toys all day.', 'Past dates and times: in 1998, in the 20th century, on May 25th 2000, on Monday, this morning, at 6 a.m.'], page=21, note='تعابيرُ الزمنِ في الماضي: last / yesterday / ago / when'),
        ], practice=[
            BL([('His Royal Highness Prince Sultan bin Salman Al Saud was born', 'Riyadh on June 27, 1956.', 'in', 'on', 'at'),
                ('He was born in Riyadh', 'June 27, 1956.', 'on', 'in', 'at'),
                ('He was educated', 'Riyadh.', 'in', 'on', 'at'),
                ('', 'high school, he went to study communications and aviation at the University of Denver in the U.S.', 'After', 'On', 'Since'),
                ('After high school, he went to study communications and aviation', 'the University of Denver in the U.S.', 'at', 'in', 'on'),
                ('After high school, he went to study communications and aviation at the University of Denver', 'the U.S.', 'in', 'on', 'at'),
                ('', 'he was there, he also became a pilot.', 'While', 'Since', 'Ago'),
                ('He started his career', '1982 as a researcher at the Ministry of Information in Saudi Arabia.', 'in', 'on', 'at'),
                ('He started his career in 1982 as a researcher', 'the Ministry of Information in Saudi Arabia.', 'at', 'on', 'since'),
                ('He started his career in 1982 as a researcher at the Ministry of Information', 'Saudi Arabia.', 'in', 'at', 'on')],
               page=20, h='A. Complete the summary with prepositions and time words (1–10).', ar='أكملْ بحرفِ الجرِّ أو كلمةِ الزمنِ المناسبة (١–١٠)'),
            BL([('', '1985, His Royal Highness made history when he became the first Saudi astronaut to travel into space.', 'In', 'On', 'At'),
                ('In 1985, His Royal Highness made history', 'he became the first Saudi astronaut to travel into space.', 'when', 'since', 'ago'),
                ('In 1985, he made history when he became the first Saudi astronaut to travel', 'space.', 'into', 'in', 'at'),
                ('He flew aboard the space shuttle STS-51-G Discovery', 'June 17 to June 24.', 'from', 'since', 'ago'),
                ('He flew aboard the space shuttle STS-51-G Discovery from June 17', 'June 24.', 'to', 'at', 'since'),
                ('', 'he joined the Royal Saudi Air Force as a pilot, and retired in 1996.', 'Then', 'Ago', 'Since'),
                ('Then he joined the Royal Saudi Air Force as a pilot, and retired', '1996.', 'in', 'on', 'at'),
                ('', '2000 to 2008, he was Secretary General of the Saudi Commission for Tourism and Antiquities.', 'From', 'Since', 'On'),
                ('From 2000', '2008, he was Secretary General of the Saudi Commission for Tourism and Antiquities.', 'to', 'since', 'at'),
                ('He was Secretary General from 2000 to 2008, and', '2008 he has served as its President.', 'since', 'ago', 'before')],
               page=20, h='A. Complete the summary (11–20).', ar='أكملْ (١١–٢٠)'),
            match(['1956', '1960', 'college in the U.S.', '1982', 'June 17–24, 1985', '1996', '2000–2008'], ['born in Riyadh', 'education in Riyadh', 'University of Denver', 'researcher at the Ministry of Information', 'flew on space shuttle Discovery', 'retired from the Royal Saudi Air Force', 'Secretary General of SCTA'], page=20, h='Timeline of Prince Sultan bin Salman: match the date with the event.', ar='صِلِ التاريخَ بالحدث (من الخطِّ الزمنيّ في الصفحة)'),
            MC([('I’m in grade 9. ___ year I was in grade 8, and two years ___ I was in grade 7.', 'Last / ago', 'Ago / last', 'Yesterday / last'),
                ('What time did you go to bed ___ night?', 'last', 'ago', 'yesterday'),
                ('What time did you wake up ___ morning?', 'this', 'last', 'ago'),
                ('I was born ___ 2010.', 'in', 'on', 'at'),
                ('I was born ___ May 25th.', 'on', 'in', 'at'),
                ('I woke up ___ 6 a.m. this morning.', 'at', 'in', 'on')],
               page=21, h='A. Complete the sentences with the correct time phrases.', ar='أكملْ بتعبيرِ الزمنِ الصحيح'),
            write(prompt='B–C. Make a timeline about your life. Then write your life story: say where you were born, raised, and educated. Include important events, accomplishments, and influences.', ideas=['I was born in … in …', 'I was raised in …', 'I was educated at …', 'When I was … I used to …'], page=20, h='My life story', ar='قصّةُ حياتي'),
            write(prompt='11 Project: Choose a famous person and research the events and accomplishments in his/her life. Write a biography and present it to the class.', ideas=['… was born in …', 'He/She became …', 'He/She is famous for …'], page=20, h='Project', ar='مشروع: سيرةُ شخصيّةٍ مشهورة'),
        ]),
    })

# ═══════════════ الوحدة ٣ — When Are You Traveling? (٢٢–٣١) ═══════════════
UT3 = 'Unit 3 · When Are You Traveling?'

def U3():
    return unit(3, 22, UT3, {
        'a': dict(t='Listen and Discuss · Pair Work', ar='استمعْ وناقشْ: في المطار', learn=[
            read('At the airport', ['Globe Airlines flight 621 to Abu Dhabi is now boarding. Passengers, please proceed to gate C10.'], page=22, h='What problems do air travelers have nowadays? Discuss with a partner.', ar='إعلانُ المطار'),
            dialog([['Agent', 'May I see your ticket and passport, please?'], ['Passenger', 'Sure.'], ['Agent', 'How many bags are you checking?'], ['Passenger', 'One suitcase. And I have one carry-on.']], page=22, h='At the check-in counter', ar='عند حجزِ الحقائب', title='Check-in'),
            dialog([['Backpacker', 'What are you going to do in Hawaii?'], ['Young man', 'I’m going there to surf.']], page=22, h='In the line', ar='في الطابور', title='Going to Hawaii'),
            dialog([['Pilot 1', 'What are you doing tonight?'], ['Pilot 2', 'Maybe I’ll go to bed early. I’m flying to Japan tomorrow morning.']], page=22, h='Two pilots', ar='طيّاران', title='Pilots'),
            dialog([['Parent', 'Good-bye. We’ll miss you.'], ['Son', 'Don’t worry. I’ll be all right.']], page=22, h='Saying good-bye', ar='وداع', title='Good-bye'),
            dialog([['Officer', 'Take off your shoes and belt. Remove everything from your pockets.'], ['Passenger', 'Do I have to take off my glasses?'], ['Officer', 'That won’t be necessary.']], page=23, h='At the security check', ar='عند التفتيش', title='Security'),
            dialog([['Man', 'What time is our flight leaving?'], ['Woman', 'It’s delayed. It’s leaving at ten.']], page=23, h='At the departures board', ar='أمامَ لوحةِ الرحلات', title='Departures'),
            read('Advice to Travelers', ['Keep your belongings with you at all times to ensure their safety.', 'Put a name tag on your suitcase to identify it.', 'Do not agree to pack any items from strangers.', 'Do not carry containers with liquids. Place liquids in your checked baggage.', 'Always arrive at the airport at least two hours before departure to have extra time in case of long lines.', 'Check that you have your photo identification (passport is required for international travel), ticket, and boarding pass with you to avoid difficulties.', 'Check with your travel agent about visas and vaccinations for the countries you are visiting.', 'Carry a major credit card.'], page=23, h='Advice to Travelers', ar='نصائحُ للمسافرين'),
            words(V['3a'], page=23, h='Airport words', ar='مفرداتُ المطار والسفر (المعاني: إثراء)'),
            dialog([['A', 'What time is the couple’s flight leaving?'], ['B', 'It’s leaving at ten.'], ['A', 'Who will the parents miss?'], ['B', 'They’ll miss their son.'], ['A', 'When are you going to leave on your trip?'], ['B', 'I’m leaving for Paris tomorrow.'], ['A', 'Where will you stay?'], ['B', 'I’ll stay with friends.']], page=23, h='Pair Work: Ask and answer about the pictures and about a trip.', ar='اسألْ وأجِب'),
        ], practice=[
            sort(['needed by passengers — يحتاجها المسافر', 'not in the advice — ليست في النصائح'], [['ticket', 0], ['passport', 0], ['boarding pass', 0], ['photo identification', 0], ['credit card', 0], ['name tag', 0], ['visa', 0], ['a surfboard', 1], ['a football', 1], ['sunglasses', 1]], page=23, h='A. Vocabulary: items airplane passengers need.', ar='أيُّ هذه الأشياءِ يحتاجُها المسافر؟'),
            MC([('How many bags is the man checking?', 'One suitcase (and he has one carry-on).', 'Three suitcases.', 'None.'),
                ('Does the man need to take off his glasses?', 'No, that won’t be necessary.', 'Yes, he does.', 'Yes, and his shoes too.'),
                ('Why is the pilot going to bed early?', 'He’s flying to Japan tomorrow morning.', 'He is sick.', 'The flight is delayed.'),
                ('Why is the young man going to Hawaii?', 'To surf.', 'To visit relatives.', 'On business.'),
                ('Where should you put liquids when you travel?', 'In your checked baggage.', 'In your carry-on.', 'In your pockets.'),
                ('What do you need to have with you before you leave for the airport?', 'Photo identification (passport for international travel), ticket, and boarding pass.', 'A credit card only.', 'A name tag only.')],
               page=23, h='B. Comprehension. Answer the questions.', ar='أجبْ عن الأسئلة'),
            MC([('When must you arrive at the airport?', 'At least two hours before departure.', 'One hour after boarding.', 'Ten minutes before the flight.'),
                ('Why put a name tag on your suitcase?', 'To identify it.', 'To make it heavier.', 'To avoid the security check.')],
               page=23, h='Advice to Travelers: check', ar='نصائحُ المسافرين: تحقّق'),
        ]),
        'b': dict(t='Grammar', ar='القواعد: المستقبلُ والتعبيرُ عن الغرض', learn=[
            grammar(['Use the present progressive for actions happening now or for definite arrangements in the future.', 'My friends are waiting for me at the airport. · My friends are arriving tomorrow.', 'What are you doing now? · What are you doing tonight?', 'Time expressions that indicate the future: tonight, tomorrow, next week.'], page=24, note='المضارعُ المستمرّ للحاضرِ ولترتيباتٍ مؤكَّدةٍ في المستقبل'),
            grammar(['Use (be +) going to to talk about plans. Use will + maybe/probably for uncertain or indefinite plans.', 'What are you going to do on your vacation? · I’m going to travel to Europe. · I’m not going to travel this year.', 'Where will you stay? · Maybe I’ll stay with friends. · I probably won’t stay in a hotel.'], page=24, note='going to للخطط، وwill مع maybe / probably لما هو غير مؤكَّد'),
            grammar(['Use the infinitive to say why people do things.', 'I’m going to KSA to visit relatives. · He got up early to catch the plane.'], page=24, note='to + المصدر لبيانِ الغرض (لماذا)'),
            dialog([['A', 'What time is Flight 720 arriving?'], ['B', 'It’s arriving at 9:45.'], ['A', 'Where is it coming from?'], ['B', 'It’s coming from Dubai.'], ['A', 'What time is Flight 239 leaving?'], ['B', 'It’s leaving at ten o’clock.'], ['A', 'What gate is it going to depart from?'], ['B', 'It’s going to depart from Gate D22.']], page=24, h='A. Ask and answer about flights, times, arrivals, and destinations.', ar='اسألْ وأجِبْ عن الرحلات'),
            dialog([['A', 'Why is Matt going to Colorado?'], ['B', 'He’s going there to ski.'], ['A', 'What are you going to do in Colorado?'], ['B', 'I’m going to ski. / I’ll probably go skiing.']], page=25, h='B–C. Work with a partner. Ask and answer questions.', ar='اسألْ وأجِبْ'),
            dialog([['A', 'What are you doing at two o’clock next Saturday?'], ['B', 'I’m getting a haircut. How about you?'], ['A', 'I’m not doing anything.']], page=25, h='D. Arrange a time to meet and do homework together.', ar='رتِّبْ موعدًا مع زميلِك'),
        ], practice=[
            MC([('My friends ___ tomorrow. (a definite arrangement)', 'are arriving', 'arrive', 'will arrived'),
                ('What are you ___ on your vacation?', 'going to do', 'go to do', 'will going'),
                ('I’m not ___ travel this year.', 'going to', 'will to', 'go to'),
                ('Maybe I’ll stay with friends. I probably ___ stay in a hotel.', 'won’t', 'don’t', 'am not'),
                ('He got up early ___ catch the plane.', 'to', 'for', 'that'),
                ('I’m going to KSA ___ visit relatives.', 'to', 'for visit', 'visiting'),
                ('What time is Flight 720 arriving? — It’s arriving ___ 9:45.', 'at', 'in', 'on')],
               page=24, h='إثراء: Check the grammar (examples from the page)', ar='إثراء: تحقّقْ من القواعد'),
            write(prompt='B. Why are these people going there? Make sentences with to + verb: Sam / Paris · Ali and Maha / airport · Badr / travel agency · Ted and his son / mall · Sabah / bank · Rudy / consulate (see the pictures on page 25).', ideas=['Sam is going to Paris to …', 'Ali and Maha are going to the airport to …', 'Badr is going to the travel agency to …'], page=25, h='Why are they going there?', ar='لماذا يذهبون إلى هناك؟'),
            write(prompt='D. Complete your schedule for next Saturday (morning, afternoon, evening). Then ask your partner and arrange a time to do homework together.', ideas=['I’m … in the morning.', 'What are you doing at … ?', 'I’m not doing anything.'], page=25, h='My schedule', ar='جدولي ليومِ السبت القادم'),
        ]),
        'c': dict(t='Listening · Pronunciation · Conversation', ar='الاستماع · النطق · المحادثة', learn=[
            page(26, note='Yahya lives in Dammam. He’s going to London on vacation next month. 1. List eight items he’s going to need. 2. What do you think he’s going to do in London? (He’s going to take lots of photos.)', h='Yahya’s trip', ar='رحلةُ Yahya إلى لندن'),
            page(26, note=PAGE_NOTE + ' (Listening: Dan and Larry — true or false.)', h='5 Listening', ar='الاستماع'),
            read('Pronunciation: -ing', ['The plane is arriving at two.', 'When are you leaving?', 'Where are you going on vacation?', 'He’s coming tomorrow.'], page=26, h='Listen to the pronunciation of -ing. Then practice.', ar='لاحظْ نطقَ النهايةِ -ing'),
            dialog([['Michael', 'Are you going to Saudi Arabia on business or vacation?'], ['Mr. Parker', 'I’m going on business. My company has a branch in Riyadh. I’m attending a conference tomorrow morning, and then I’ll probably fly back home to London next week. How about you?'], ['Michael', 'I’m going to Saudi Arabia to study Arabic at King Khalid University. I’m an exchange student.'], ['Mr. Parker', 'How long are you staying?'], ['Michael', 'For a year, in Abha. Have you been there?'], ['Mr. Parker', 'Yes, I have. It’s very nice. Wonderful climate, but kind of slow for me, compared to Riyadh.'], ['Michael', 'How’s your Arabic?'], ['Mr. Parker', 'Pretty good. I lived in Dubai for a while.'], ['Michael', 'Well, I still make a lot of mistakes in Arabic, but my Arab friends say I have a good accent.'], ['Mr. Parker', 'I’m sure you’ll pick up the language quickly.']], page=27, h='Conversation', ar='استمعْ إلى المحادثة', title='On the Plane'),
            words(W('kind of|نوعًا ما / إلى حدٍّ ما|〰️; pretty|جدًّا / إلى حدّ كبير|👍; pick up|يتعلّم بسهولة|🗣️'), page=27, h='Real Talk', ar='تعابيرُ من الحياة اليومية'),
        ], practice=[
            MC([('Why is Michael going to Saudi Arabia?', 'To study Arabic at King Khalid University (exchange student).', 'On business.', 'To visit relatives.'),
                ('Why is Mr. Parker going to Saudi Arabia?', 'On business: his company has a branch in Riyadh.', 'To study Arabic.', 'For a vacation.'),
                ('How long is Michael staying?', 'For a year.', 'For a week.', 'For a month.'),
                ('How long is Mr. Parker staying?', 'Until next week: he’ll probably fly back to London next week.', 'For a year.', 'For two years.'),
                ('What’s Michael’s Arabic like?', 'He makes a lot of mistakes, but he has a good accent.', 'Pretty good.', 'Perfect.'),
                ('What’s Mr. Parker’s Arabic like?', 'Pretty good. He lived in Dubai for a while.', 'He doesn’t speak Arabic.', 'He makes a lot of mistakes.'),
                ('In which city is Michael going to stay?', 'Abha.', 'Riyadh.', 'Dubai.'),
                ('In which city is Mr. Parker going to stay?', 'Riyadh.', 'Abha.', 'London.')],
               page=27, h='About the Conversation: Michael and Mr. Parker', ar='أسئلةٌ عن المحادثة'),
            match(['kind of', 'pretty', 'pick up'], ['in some ways / slightly', 'very / quite', 'learn'], page=27, h='Real Talk: match.', ar='صِلِ التعبيرَ بمعناه', sayL=['kind of', 'pretty', 'pick up']),
            write(prompt='Your Turn: Imagine you are traveling and you meet someone on the plane. Role-play with a partner. Cues: Where / stay? Why / go / name of place? How long / stay?', ideas=['Where are you going to stay?', 'Why are you going to …?', 'How long are you staying?'], page=27, h='Your Turn', ar='تخيّلْ أنّك على متنِ طائرةٍ وتحدّثْ مع زميلِك'),
            write(prompt='7 About You: Have you ever traveled by plane? Are you afraid of flying? What do you like/dislike about airports? Have you ever had a bad travel experience? Tell about it.', ideas=['I have / haven’t traveled by plane.', 'I like … but I don’t like …'], page=26, h='About You', ar='عنك أنت'),
        ]),
        'd': dict(t='Reading: Study Arabic in Saudi Arabia', ar='القراءة: تعلُّمُ العربيّةِ في المملكة', learn=[
            read('Study Arabic in Saudi Arabia', [
                'Saudi Arabia is the perfect destination if you want to learn the Arabic language and Islamic culture. Saudi Arabia is unique, with lots of traditions, historic places, and contrasts in scenery.',
                'Why learn Arabic in Saudi Arabia? Because there is so much to see and visit, you can be sure you’ll never run out of things to do before and after your Arabic classes.',
                'Why learn Arabic? Arabic is the language of the Holy Qur’an. It is spoken by more than 400 million people around the world, mainly in the Middle East and North Africa. Like English, there are many different dialects in Arabic, but the majority of speakers in Saudi Arabia, the U.A.E., Oman, Kuwait, Yemen, Bahrain, and Egypt all understand each other. Arabic is commonly spoken in many other places, even where it is not the first language; for example, in the United States and increasingly in European countries.',
                'Why register at the Arabic Language School? Learning the language: At our school, you will study the language and the culture of Islam! You will recite the Holy Qur’an, practice conversation, listen, and learn to read and write Arabic. Soon you will be comfortable speaking and using words and expressions the local people use.',
                'Accommodations: You will live with a family. You will share their delicious food, their experiences, and learn all about everyday life in Saudi Arabia. The family members and local people will be pleased to help you with the language and help you experience the culture.',
                'Why Abha? Abha is the capital of Asir province. It is located in the Asir Mountains, 2,200 meters (7,218 feet) above sea level. Its mild climate makes it a popular tourist destination, with average temperatures between 12° C (54° F) and 24° C (75° F). With a population of over 250,000, Abha is neither big nor small. The town is known for its traditional stone and mud-brick houses, but it also has modern hospitals and universities.',
                'Abha has a rich heritage and a buzzing marketplace with regional foods and crafts. It attracts a great number of visitors, especially in summer, who come to relax and to take part in the lively atmosphere at the local summer festivals. Some even enjoy paragliding!'],
                page=28, h='Before Reading: What do you know about student exchange or language study programs abroad? Would you like to go on one?', ar='اقرأ'),
            words(V['3d'], page=28, h='Words from the brochure', ar='مفرداتٌ من النشرة (المعاني: إثراء)'),
        ], practice=[
            MC([('unique (1st paragraph)', 'special', 'strange', 'to be chosen'),
                ('to run out (2nd paragraph)', 'to come to an end, be left without', 'to go out the door', 'to use up everything'),
                ('dialects (3rd paragraph)', 'local varieties of language', 'spelling differences', 'different accents'),
                ('recite (4th paragraph)', 'repeat from memory', 'tell a story', 'answer a question'),
                ('rich (last paragraph)', 'have a lot of good things', 'wealthy', 'have a lot of sugar'),
                ('heritage (last paragraph)', 'traditions', 'money from relatives', 'a preserved building'),
                ('buzzing (last paragraph)', 'busy and lively', 'chaotic', 'very hot'),
                ('atmosphere (last paragraph)', 'the way a place or situation makes you feel', 'traffic', 'gases surrounding Earth')],
               page=29, h='A. Circle the correct meaning of the words as used in the brochure.', ar='اخترِ المعنى الصحيحَ للكلمةِ في النصّ'),
            MC([('What are the advantages of learning Arabic?', 'It is the language of the Holy Qur’an and is spoken by more than 400 million people.', 'It has only one dialect.', 'It is spoken only in Saudi Arabia.'),
                ('How will students learn Arabic at the Arabic Language School?', 'They will study the language and Islamic culture, recite the Qur’an, practice conversation, listen, read and write.', 'Only by listening to songs.', 'By living alone in a hotel.'),
                ('Where will students live during their stay in Abha?', 'With a family.', 'In a hotel.', 'In a university dorm.'),
                ('What’s the weather like in Abha?', 'Mild: between 12° C and 24° C.', 'Very hot all year.', 'Freezing all year.'),
                ('Why is the town so popular with visitors?', 'Mild climate, rich heritage, a buzzing marketplace and lively summer festivals.', 'It is the biggest city in the world.', 'It has an airport only.')],
               page=29, h='B. Answer the questions.', ar='أجبْ عن الأسئلة'),
            write(prompt='10 Project: Work in groups. Plan a study program for foreign students in your country. Include information about the classes, the accommodations, the location, and entertainment.', ideas=['The classes are …', 'Students will live …', 'The location is …', 'For entertainment, …'], page=29, h='Project', ar='مشروع: برنامجٌ دراسيٌّ للطلابِ الأجانب'),
        ]),
        'e': dict(t='Writing · Time Clauses', ar='الكتابة · جملُ الزمن وحروفُ الحركة', learn=[
            read('An e-mail from Toronto', [
                'Dear Mom and Dad,',
                'It was so nice to hear from you. I think of you all the time, too. You don’t need to worry about me because I’m doing fine.',
                'It was a little difficult for me to adjust at first because everything here is so different. The weather in Toronto is quite cold. It’s about 14°C right now, but they say it can get really cold in the winter. The food is strange, too. The meals at the cafeteria are pretty good, but nothing like Mom’s cooking. This afternoon, we had vegetarian pizza and salad.',
                'The university has quite a large campus. I got lost on the first day, but I managed to ask for directions and made it to class on time. As for my classes, they are really interesting and the teachers are extremely helpful. I have four hours of English every day, so I’m learning quite fast. I still can’t speak very well, but my teachers and classmates usually understand me. By the way, my classmates are very friendly, and I’ve made some new friends. We study together and hang out in the evenings.',
                'Next week, our class is going to visit Niagara Falls. They’ve arranged for a tour guide to show us around. I’m sure it’s going to be fantastic. I’ll send you some photos.',
                'I’m going to the library to study now. So, let’s talk on Skype this Saturday. I miss you!',
                'Love, Adnan'], page=30, h='A. Read the email. Do you think Adnan is having a good time in Toronto?', ar='اقرأِ الرسالة'),
            grammar(['Intensifiers such as very, quite, really, pretty, so, and extremely make adjectives and adverbs stronger. They go before the adjective or adverb: The people are really friendly. · I’m learning quite fast. · My teachers are extremely helpful.', 'With a singular noun, quite is placed before the article: It has a very large campus. · It has quite a large campus.'], page=30, note='ظروفُ التقوية (very, quite, really…) قبل الصفةِ أو الظرف، وquite تسبقُ أداةَ النكرة a'),
            grammar(['Time clauses are introduced by after, as soon as, before, until, when, while. We do not use future forms in a time clause; we use the present.', 'They’ll probably go skiing when they are on vacation. (future) · They went skiing when they were on vacation. (past)', 'I’ll go shopping while you cook dinner. (future) · He went shopping while his wife cooked dinner. (past)', 'We place a comma after the time clause when it begins the sentence: As soon as we arrive, we’re going straight to the hotel.'], page=31, note='جملُ الزمن: لا نستعملُ المستقبلَ بعد when / before / until…؛ نستعملُ المضارعَ'),
            grammar(['Prepositions of Movement: across · along · around · through · out of · into · away from · to/towards'], page=31, note='حروفُ الحركة'),
        ], practice=[
            MC([('Do you think Adnan is having a good time in Toronto?', 'Yes: his classes and teachers are great and he has made new friends.', 'No: he doesn’t like anything.', 'No: he has no classes.')],
               page=30, h='A. Read the email: check', ar='هل يقضي Adnan وقتًا طيّبًا؟'),
            match(['think of you, don’t worry', 'difficult to adjust: weather, food', 'large campus, interesting classes, helpful teachers, friendly classmates', 'visit Niagara Falls: tour guide, photos', 'library, Skype Saturday, miss you'], ['paragraph 1 — greetings', 'paragraph 2 — differences', 'paragraph 3 — campus / classes', 'paragraph 4 — plans', 'paragraph 5 — closing'], page=30, h='B. Match the notes with the paragraphs of Adnan’s email.', ar='صِلِ الملاحظاتِ بفقراتِ الرسالة'),
            MC([('The people are ___ friendly. (makes the adjective stronger)', 'really', 'quite a', 'a'),
                ('It has ___ large campus. (a singular noun)', 'quite a', 'a quite', 'quite the'),
                ('My teachers are ___ helpful.', 'extremely', 'extreme', 'extremely a')],
               page=30, h='Writing Corner: check', ar='تحقّقْ من القاعدة'),
            match(['Take your ticket and passport with you', 'He’s going to play football with his friends', 'I won’t spend a lot of money', 'They’ll probably visit a museum', 'We’re going to miss you', 'You must go through the security check', 'Passengers should wait by the gate', 'They’re meeting their son at the airport', 'You should arrive at the airport', 'He won’t go out with his friends'], ['before you leave for the airport.', 'after he does his homework.', 'when I go to the shopping mall.', 'when they’re in London.', 'while you’re away at college.', 'before you board the airplane.', 'until they call for boarding.', 'as soon as he arrives.', 'two hours before departure.', 'until he finishes his homework.'], page=31, h='A. Match each phrase with the correct time clause.', ar='صِلِ كلَّ جملةٍ بجملةِ الزمنِ المناسبة'),
            BL([('They’re going to take the London Underground train', 'the center of town.', 'to', 'into', 'across'),
                ('The train travels above ground as it moves', 'the airport.', 'away from', 'into', 'along'),
                ('When it gets near the city, it travels', 'underground tunnels.', 'through', 'around', 'across'),
                ('After they check', 'the hotel, they’ll probably rest and have dinner.', 'into', 'through', 'along'),
                ('The next day, they’re taking a tour', 'the city on a double-decker bus.', 'around', 'out of', 'into'),
                ('The tour includes a short cruise', 'the Thames River.', 'along', 'into', 'out of'),
                ('On their last day, they want to walk', 'Millennium Bridge.', 'across', 'into', 'away from'),
                ('In the evening, they’re going to check', 'the hotel.', 'out of', 'across', 'along'),
                ('…and take the Underground back', 'the airport.', 'to', 'out of', 'through')],
               page=31, h='B. Complete the paragraph with the correct prepositions.', ar='أكملْ بحرفِ الحركةِ المناسب'),
            write(prompt='C. Imagine you are a student studying in a foreign country. Write an email to a friend about your experience: your impressions, how you feel, and what you plan to do while you are there. Use intensifiers.', ideas=['Dear …,', 'The weather is quite …', 'My classes are really …', 'Next week, I’m going to …'], page=30, h='Write an email', ar='اكتبْ رسالةً إلى صديق'),
        ]),
    })

# ═══════════════ EXPANSION Units 1–3 (٣٢–٣٧) ═══════════════
def E1():
    return [
        lesson('e1', 'Language Review', 'مراجعةُ اللغة', (32, 33), unit_t='EXPANSION Units 1–3', badge='🔁', cast=CAST, learn=[
            read('Siberian Tigers', ['What will probably become of the Siberian tiger, an endangered species, in the future? There are now only about 400 to 500 Siberian tigers in the wild. Will authorities be able to protect them? Siberian tigers live in the forests of eastern Asia, northern China, and Manchuria, but the majority survive in the Ussuiland region of Russia. Some tigers are born and raised in zoos. An adult male normally weighs 440 to 660 pounds (200 to 300 kilograms) and measures about 13 feet (4 meters) from head to tail. They are very large animals and consume a lot of food every day because of the cold climate. At one meal, a Siberian tiger can eat up to 95 pounds (45 kilograms) of meat. Like all big cats, they hunt for their food. They sometimes hide some of their catch in trees, so other predators can’t see it or find it. If they can’t eat it all in one meal, they take a nap and finish it off later.'], page=32, h='C. Complete the sentences with the correct verb or verb form.', ar='النصُّ كاملًا (التمرينُ في الأسفل)'),
            read('Pandas', ['The lovable, cuddly-looking panda is one of the world’s most popular animals. Unfortunately, it’s also one of the most vulnerable species. Pandas live only in the dense bamboo areas of the misty, rainy forests of southwestern China. Today only about 1,900 pandas remain in the wild. The Chinese government and various conservation organizations are working to protect pandas in their natural habitat. They want to maintain a “bamboo corridor” through which pandas can move freely. Bamboo shoots and leaves account for 99 percent of a panda’s diet. An adult giant panda eats up to 95 pounds (45 kilograms) of bamboo per day over a period of about 16 hours. So it is important to have a protected place with a lot of bamboo available.'], page=33, h='D. Read the text. Then use the prompts to ask questions about pandas.', ar='اقرأِ النصَّ عن الباندا'),
            words(V['E1'], page=32, h='Words', ar='مفرداتٌ (المعاني: إثراء)'),
        ], practice=[
            write(prompt='A. Complete the information about yourself (Childhood Memories): place and date of birth, earliest memories, favorite toy, favorite teacher, best friend in elementary school, favorite pastime as a child, things you used to do, things you didn’t use to do.', ideas=['I was born in … on …', 'My favorite toy was …', 'I used to …', 'I didn’t use to …'], page=32, h='Childhood Memories', ar='ذكرياتُ الطفولة'),
            BL([('What', 'probably become of the Siberian tiger in the future?', 'will', 'did', 'does'),
                ('There', 'now only about 400 to 500 Siberian tigers in the wild.', 'are', 'is', 'were'),
                ('', 'authorities be able to protect them?', 'Will', 'Do', 'Did'),
                ('Siberian tigers', 'in the forests of eastern Asia, northern China, and Manchuria.', 'live', 'lives', 'lived'),
                ('Some tigers', 'born and raised in zoos.', 'are', 'is', 'was'),
                ('An adult male normally', '440 to 660 pounds.', 'weighs', 'weigh', 'weighed'),
                ('They', 'very large animals and consume a lot of food every day.', 'are', 'is', 'was'),
                ('At one meal, a Siberian tiger can', 'up to 95 pounds of meat.', 'eat', 'eats', 'ate'),
                ('They sometimes', 'some of their catch in trees, so other predators can’t see it.', 'hide', 'hides', 'hid')],
               page=32, h='C. Complete the sentences with the correct verb or verb form.', ar='أكملْ بالفعلِ المناسب'),
            MC([('Where do pandas live?', 'In the dense bamboo areas of the misty, rainy forests of southwestern China.', 'In the deserts of Africa.', 'In zoos only.'),
                ('How many pandas are there in the wild?', 'About 1,900.', 'About 400 to 500.', 'About 99 percent.'),
                ('How are people working to protect pandas?', 'The government and conservation organizations protect their habitat and maintain a “bamboo corridor.”', 'They move all pandas to cities.', 'They stop them from eating.'),
                ('How much does an adult giant panda eat per day?', 'Up to 95 pounds (45 kilograms) of bamboo.', 'About 2 kilograms of meat.', '16 pounds of fruit.'),
                ('How long does a panda eat a day?', 'About 16 hours.', 'About 2 hours.', 'About 99 hours.')],
               page=33, h='D. Ask and answer questions about pandas.', ar='أسئلةٌ وأجوبةٌ عن الباندا'),
            write(prompt='2 Writing: Imagine you belong to an organization that helps to protect endangered or vulnerable animals. You only have funds to help one species. Decide which animal you would like to help protect and write a report about it.', ideas=['I would like to help …', 'It lives in …', 'It is endangered because …', 'We can protect it by …'], page=33, h='Writing', ar='اكتبْ تقريرًا عن حيوانٍ مهدَّد'),
        ], auto=False),
        lesson('e2', 'Reading: Water for Life', 'القراءة: الماءُ للحياة', (34, 35), unit_t='EXPANSION Units 1–3', badge='💧', cast=CAST, learn=[
            read('Water for Life', [
                'Imagine going to get a drink of water and discovering that the faucet is dry; or jumping into the shower to cool off on a steamy hot day and discovering that there’s no water… Most of us simply take water for granted. We think there’s plenty of it—in oceans, lakes, rivers, and streams. But this is not the case. The water we are using now is the very same water that the dinosaurs used millions of years ago. It is simply recycled over and over again. There will never be any more water on Earth than there is now.',
                'Most of the water on our planet (97%) is salt water stored in oceans. The remaining 3 percent is freshwater—and most of that is locked up in ice caps and glaciers. In fact, less than 1 percent of the planet’s water is usable freshwater. It’s alarming that at the projected rate of population growth, humanity will use up more than 70 percent of all accessible freshwater by 2025.',
                'Water is essential to people in more ways than we might think. We need water for cooking, bathing, transportation, and recreation. We eat aquatic plants and fish. We use water to irrigate our crops, to produce hydroelectric power, and to manufacture products. Water is indispensable for human health and well-being. People can live for two months without food, but will die in less than a week without water.',
                'One of the greatest challenges facing the world in the twenty-first century is to preserve our natural reserves and to provide safe drinking water to the 20 percent or more of Earth’s population that currently lacks easy access to it. The United Nations General Assembly proclaimed the years from 2005 to 2015 as the International Decade for Action “Water for Life.”',
                'One of the solutions to the problem of water conservation is to recycle wastewater. Stensund Folk College near Stockholm, Sweden, for example, is putting wastewater to good use. The school treats the wastewater in a greenhouse, where it is then used to provide water to plants and fish in an integrated cultivation system. In Lima, Peru, ponds full of algae and other small organisms clean up the wastewater. After 20 days, it is safe for reuse. Currently many factories, hotel chains, and apartment buildings around the world are installing water recycling systems.',
                'We all need to be part of the solution, too. We need to learn how to use our water wisely. So the next time you have a drink or take a shower, think of how fortunate you are, and save water for life.'],
                page=34, h='Before Reading: Look at the photos. What do you think the text is about?', ar='اقرأ'),
        ], practice=[
            MC([('Why do many people take water for granted?', 'It’s easily available.', 'It’s cheap.', 'It cools you down.'),
                ('How much of the water on our planet is freshwater?', 'a small amount', 'a great part', 'a lot'),
                ('How long can human beings live without water?', 'less than one week', 'two weeks', 'one month'),
                ('What is one of the world’s greatest challenges in the 21st century?', 'to provide freshwater', 'to recycle seawater', 'to find water'),
                ('What do people use to clean up wastewater in Peru?', 'algae', 'fish', 'sun')],
               page=35, h='A. Choose the correct answer.', ar='اخترِ الإجابةَ الصحيحة'),
            tf([['There is more freshwater today on Earth than at the time of the dinosaurs.', False, 'It is the very same water, recycled over and over.'], ['By 2025, we’ll use up 1 percent of all existing freshwater.', False, 'More than 70 percent of accessible freshwater.'], ['At least one-fifth of the world’s population does not have easy access to safe drinking water.', True], ['The main goal of “Water for Life” is to recycle wastewater.', False, 'Recycling is one solution, not the main goal.'], ['At Stensund Folk College, Sweden, fish live in recycled water.', True]], page=35, h='B. Answer true or false.', ar='صحيحة أم خطأ؟'),
            write(prompt='4 Project: Work in a group. Research ways to save water in our everyday lives. Prepare a campaign to persuade people to save water: 1. Find a title. 2. List everyday suggestions. 3. Present to the class.', ideas=['Title: Water — Use It Wisely', 'Turn off the tap when …', 'Fix leaking …'], page=35, h='Project', ar='مشروع: حملةٌ لترشيدِ المياه'),
        ], auto=False),
        lesson('e3', 'Chant Along: What Have They Done to You?', 'الأنشودة: ماذا فعلوا بك؟', (36, 37), unit_t='EXPANSION Units 1–3', badge='🎵', cast=CAST, learn=[
            chant('What Have They Done to You?', ['Parrot, parrot, what have they done to you?', 'Parrot, parrot, what have they done to you?', 'They put you in a cage and made you talk.', 'They cut your wings and made you walk.', 'Look what they’ve done to you.', 'Just look what they’ve done to you!', 'River, river, what have they done to you?', 'River, river, what have they done to you?', 'Your crystal waters no longer flow.', 'The fish and the lilies no longer grow.', 'Look what they’ve done to you.', 'Just look what they’ve done to you!', 'Forest, forest, what have they done to you?', 'Forest, forest, what have they done to you?', 'They cut your trunks and cut your branches.', 'They said they needed you for ranches.', 'Look what they’ve done to you.', 'Just look what they’ve done to you!', 'But we can save the birds and bees,', 'Mountains, rivers, flowers, and trees.', 'It’s a problem that we all must face.', 'If we all just do our share.', 'Save the water, clean the air.', 'We can make the world a better place.', 'We can make the world a better place.', 'We can make the world a better place.'], page=36, h='Chant Along', ar='استمعْ وأنشِدْ'),
        ], practice=[
            match(['a kind of farm', 'move, like water in a river', 'a kind of flower', 'a kind of insect'], ['ranches', 'flow', 'lilies', 'bees'], page=37, h='Vocabulary: find words in the song that mean:', ar='أوجدِ الكلمةَ في الأنشودة', sayL=['ranches', 'flow', 'lilies', 'bees']),
            MC([('What happened to the parrot?', 'They put it in a cage and cut its wings.', 'It flew away.', 'It learned to sing.'),
                ('Is the water in the river clean?', 'No. The crystal waters no longer flow.', 'Yes, it is crystal clear.', 'The song doesn’t say anything.'),
                ('Do fish live in the water now?', 'No. The fish and the lilies no longer grow.', 'Yes, many fish.', 'Only parrots.'),
                ('Why did they cut the trees down?', 'They said they needed them for ranches.', 'To make a river.', 'To clean the air.'),
                ('Who are “they” in the song?', 'People who harm nature.', 'The birds and bees.', 'The fish.')],
               page=37, h='A. Answer the questions about the song.', ar='أجبْ عن الأسئلةِ حول الأنشودة'),
            MC([('“It’s a problem that we all must face” means …', 'It is a problem that concerns everyone.', 'Only some people have the problem.', 'It is not a problem.'),
                ('“If we all just do our share” means …', 'If everyone does his or her part.', 'If we share our food.', 'If we all stay silent.')],
               page=37, h='B. What do you understand by the following?', ar='ماذا تفهمُ من العبارتين؟'),
            write(prompt='Discussion: How can people clean up pollution? How can people prevent forests from being cut down? Project: Research environmental organizations in your country and discuss your findings with the class.', ideas=['People can …', 'We should not …', 'An environmental organization in my country is …'], page=37, h='Discussion · Project', ar='ناقشْ وابحثْ'),
        ]),
    ]

# ═══════════════ الوحدة ٤ — What Do I Need to Buy? (٣٨–٤٧) ═══════════════
UT4 = 'Unit 4 · What Do I Need to Buy?'

def U4():
    return unit(4, 38, UT4, {
        'a': dict(t='Listen and Discuss · Pair Work', ar='استمعْ وناقشْ: في السوبرماركت', learn=[
            words(V['4a'], page=38, h='Best Price Supermarket — Special Offers!', ar='أقسامُ السوبرماركت (المعاني: إثراء)'),
            words(V['4q'], page=38, h='Prices and quantities', ar='الأسعارُ والكمّيّات'),
            grammar(['grapes — 7.45 a kilogram · milk — 7.50 a carton · eggs — 8.40 a dozen · mushrooms — 13.45 a box · watermelons — 18.65 each', 'This Week Only: Buy one and get the second for half price!'], page=38, note='عروضُ الأسبوع: الأسعارُ من الصفحة'),
            read('Let me see what I need for dinner', ['First, for the appetizer, maybe I’ll make a salad. I’ll get a few tomatoes, peppers, and onions. I have enough parsley and cucumbers for a salad. I have to get some olive oil. I only have a little left, and I don’t have any lemons at all.', 'Then for the main dish, I’m going to make chicken and rice. I’ll need a whole chicken and some garlic. I think I have the other ingredients.', 'I have nothing for dessert. Maybe I’ll bake some date cakes. I’ll need some dates for that.', 'Now, I think that’s everything.'], page=39, h='What does the woman need to buy for dinner at the supermarket?', ar='ماذا تحتاجُ أن تشتري؟'),
            dialog([['A', 'Did you get any coffee?'], ['B', 'I got a little.'], ['A', 'How about lemons?'], ['B', 'I got a few.'], ['A', 'How much chocolate did you buy?'], ['B', 'I bought two bars.'], ['A', 'And how many eggs?'], ['B', 'I got a dozen.'], ['A', 'How much are oranges in your country?'], ['B', 'They’re 2 euros a kilo.']], page=39, h='Pair Work: Ask and answer about your last trip to the supermarket and about prices.', ar='اسألْ وأجِب'),
        ], practice=[
            sort(['Meat', 'Seafood', 'Fruit', 'Vegetables', 'Condiments', 'Grains'], [['turkey', 0], ['tuna', 1], ['apples', 2], ['dates', 2], ['garlic', 3], ['ketchup', 4], ['couscous', 5]], page=39, h='A. Use the groups on page 38 to classify these foods.', ar='صنِّفِ الأطعمةَ بحسبِ أقسامِ الصفحة ٣٨'),
            MC([('What does the woman need to buy for the appetizer (a salad)?', 'tomatoes, peppers, onions, olive oil, and lemons', 'a whole chicken and garlic', 'dates'),
                ('What does she need to buy for the main dish (chicken and rice)?', 'a whole chicken and some garlic', 'tomatoes, peppers, and onions', 'dates'),
                ('What does she need to buy for the dessert (date cakes)?', 'dates', 'lemons', 'a whole chicken')],
               page=39, h='B. Comprehension. Complete the chart: what does the woman need to buy?', ar='ماذا تشتري لكلِّ طبق؟'),
            MC([('How much are the grapes?', '7.45 a kilogram', '7.50 a carton', '8.40 a dozen'),
                ('How much are the eggs?', '8.40 a dozen', '13.45 a box', '18.65 each'),
                ('How much are the mushrooms?', '13.45 a box', '7.45 a kilogram', '18.65 each'),
                ('How much is the milk?', '7.50 a carton', '8.40 a dozen', '18.65 each'),
                ('How much are the watermelons?', '18.65 each', '13.45 a box', '7.50 a carton')],
               page=38, h='إثراء: Read the special offers', ar='إثراء: اقرأِ العروض'),
        ]),
        'b': dict(t='Grammar', ar='القواعد: التعابيرُ الكمّيّة · something / anything / nothing', learn=[
            grammar(['Count: I eat a few carrots. · I eat many vegetables. · How many bananas do you eat?', 'Noncount: I eat a little seafood. · I don’t eat much bread. · How much milk do you drink?', 'Use a lot of and enough for both count and noncount nouns: I eat a lot of eggs, but I don’t eat a lot of bread. I don’t eat enough fruit.'], page=40, note='few / many للمعدود، وlittle / much لغير المعدود، وa lot of / enough لكليهما'),
            grammar(['I have something for lunch. · I don’t have anything for lunch. · I have nothing for lunch.'], page=40, note='something في المثبت، anything في المنفي والسؤال، nothing = لا شيء'),
            grammar(['First, you mix the flour and the eggs. Then you add a little butter. After that, you put in a teaspoon of baking powder. Finally, you let it rise.'], page=40, note='كلماتُ التسلسل: First · Then · After that · Finally'),
            dialog([['A', 'How many onions are there?'], ['B', 'There are a few.'], ['A', 'How much cheese is there?'], ['B', 'There is a little.']], page=40, h='B. Ask and answer questions with How many and How much.', ar='اسألْ وأجِب'),
            dialog([['Noura', 'Do you need help?'], ['Mona', 'Yes. I’m going to make a cake. Please check the refrigerator. Are there any eggs?'], ['Noura', 'Yes, there are.'], ['Mona', 'How many?'], ['Noura', 'There are only a few left.'], ['Mona', 'How much butter is there?'], ['Noura', 'There’s only a little left. There isn’t enough for a cake.'], ['Mona', 'Can you please go to the store and get a package of butter, and a dozen eggs?']], page=41, h='C. The completed conversation', ar='المحادثةُ بعدَ إكمالِها'),
        ], practice=[
            BL([('You’re a good cook. You always have', 'delicious for dinner.', 'something', 'anything', 'nothing'),
                ('The refrigerator is empty. There is', 'to eat in here.', 'nothing', 'something', 'anything'),
                ('I haven’t made', 'special for supper. Make yourself a sandwich.', 'anything', 'something', 'nothing'),
                ('There’s', 'better than a nice cup of coffee after a meal.', 'nothing', 'something', 'anything'),
                ('Aren’t you having', 'for breakfast?', 'anything', 'nothing', 'something'),
                ('You should eat', 'in the morning. It isn’t good to go out on an empty stomach.', 'something', 'nothing', 'anything')],
               page=40, h='A. Complete the sentences with something, anything, and nothing.', ar='أكملْ بـ something / anything / nothing'),
            BL([('Are there', 'eggs?', 'any', 'a few', 'much'),
                ('How', '?', 'many', 'much', 'any'),
                ('There are only', 'left.', 'a few', 'a little', 'dozen'),
                ('How', 'butter is there?', 'much', 'many', 'few'),
                ('There’s only', 'left.', 'a little', 'a few', 'many'),
                ('There isn’t', 'for a cake.', 'enough', 'a few', 'many'),
                ('Can you please get a', 'of butter?', 'package', 'dozen', 'enough'),
                ('…and a', 'eggs?', 'dozen', 'package', 'much')],
               page=41, h='C. Complete the conversation with any, a little, a few, dozen, package, enough, many, and much.', ar='أكملِ المحادثة'),
            BL([('', 'you start, check that you have all the ingredients.', 'Before', 'After', 'Finally'),
                ('', ', put three cups of flour, one teaspoon of salt, and three teaspoons of baking powder into a bowl.', 'First', 'Finally', 'After'),
                ('', 'add half a cup of milk, one tablespoon of margarine, and one egg to the ingredients in the bowl, and mix them well to make the dough.', 'Then', 'Before', 'Finally'),
                ('', 'you have made the dough, let it stand for about 30 minutes.', 'After', 'Before', 'First'),
                ('', 'you spread the dough, make sure it has risen enough.', 'Before', 'After', 'Finally'),
                ('', 'spread it evenly on the pan using your fingers.', 'Then', 'First', 'After'),
                ('', ', you cover it with cheese and tomato sauce and let it bake in a very hot oven for about 30 minutes.', 'Finally', 'First', 'Before')],
               page=41, h='D. HOW TO MAKE A PIZZA: complete the recipe with after, before (twice), first, finally, and then (twice).', ar='أكملْ وصفةَ البيتزا بكلماتِ التسلسل'),
        ]),
        'c': dict(t='Listening · Pronunciation · Conversation', ar='الاستماع · النطق · المحادثة', learn=[
            dialog([['A', 'How should I cook the chicken?'], ['B', 'Why don’t you roast it in the oven?'], ['C', 'I usually fry it.'], ['A', 'I think I prefer to grill it.']], page=42, h='Give advice about cooking. Role-play with two other students.', ar='نصائحُ الطهي'),
            words(V['4c'], page=42, h='Cooking methods (from the pictures: chicken / roast · eggs / fry · artichokes / steam · vegetables / boil · burgers / grill · cake / bake)', ar='طرقُ الطهي (المعاني: إثراء)'),
            page(42, note=PAGE_NOTE + ' (Listening: Asma and Mrs. Hassan — write down the things Asma has in her shopping cart.)', h='5 Listening', ar='الاستماع'),
            words(W('shrimp|روبيان|🦐; fish|سمك|🐟; sugar|سكّر|🍬; cheese|جبن|🧀; chocolate|شوكولاتة|🍫; chips|رقائق البطاطس|🍟; jam|مربّى|🍓; juice|عصير|🧃; orange|برتقال|🍊'), page=42, h='6 Pronunciation: three sounds — sh, ch, j', ar='النطق: الأصواتُ الثلاثة'),
            dialog([['Father', 'Mmm! Smells good.'], ['Mother', 'Well, I have a real international menu today. I hope you guys like it. First, I have a Mexican dip—tortilla chips and guacamole. Then for the appetizer I have a shrimp cocktail, New Orleans style. After that, we’ll have Moroccan style chicken tagine and couscous, with Brazilian passion fruit mousse for dessert. And finally, Colombian coffee.'], ['Father', 'Sounds great. I can’t wait.'], ['Daughter', 'Do you need any help?'], ['Mother', 'No, thanks. Everything’s under control. Let’s sit down and have some guacamole.'], ['Father', 'The guacamole was great!'], ['Daughter', 'How do you make it?'], ['Mother', 'It’s easy. You just follow the recipe.'], ['Father', 'This chicken is absolutely delicious, too!'], ['Mother', 'Would you like some more?'], ['Father', 'No, thank you. I’ve had more than enough.'], ['Daughter', 'You should start your own restaurant. You’re an excellent cook.'], ['Father', 'Yeah. I totally agree, but let’s keep Mom’s cooking for us.'], ['Daughter', 'I have to learn how to cook.'], ['Mother', 'I can teach you. It’s lots of fun, and it’s relaxing.'], ['Father', 'And it’s much cheaper and healthier than eating out.']], page=43, h='Conversation', ar='استمعْ إلى المحادثة', title='An International Menu'),
            words(V['4r'], page=43, h='Real Talk', ar='تعابيرُ من الحياة اليومية'),
        ], practice=[
            sort(['sh', 'ch', 'j'], [['shrimp', 0], ['fish', 0], ['sugar', 0], ['cheese', 1], ['chocolate', 1], ['chips', 1], ['jam', 2], ['juice', 2], ['orange', 2]], page=42, h='6 Pronunciation: which sound?', ar='أيُّ صوتٍ في كلِّ كلمة؟'),
            match(['Mexican dip', 'shrimp cocktail', 'chicken tagine and couscous', 'passion fruit mousse', 'coffee'], ['tortilla chips and guacamole', 'New Orleans style', 'Moroccan style', 'Brazilian', 'Colombian'], page=43, h='The international menu: match the dish with its origin or description.', ar='صِلِ الطبقَ بأصلِه أو وصفِه'),
            MC([('What kind of meal did the mother prepare?', 'An international menu.', 'A fast-food meal.', 'A breakfast.'),
                ('Does she need any help in the kitchen?', 'No, everything’s under control.', 'Yes, a lot.', 'Yes, with the dessert.'),
                ('What suggestion does the daughter make over dinner?', 'You should start your own restaurant.', 'Let’s eat out.', 'Let’s keep the food for tomorrow.'),
                ('What does the mother suggest to her daughter?', 'She can teach her to cook.', 'To buy a cookbook.', 'To order pizza.'),
                ('What does the father say about eating at home?', 'It’s much cheaper and healthier than eating out.', 'It’s slower than eating out.', 'It’s boring.')],
               page=43, h='About the Conversation', ar='أسئلةٌ عن المحادثة'),
            match(['you guys', 'I can’t wait.', 'Everything’s under control.', 'I’ve had more than enough.'], ['an informal way to address two or more people', 'I am very eager for something.', 'Everything is organized.', 'I can’t eat any more.'], page=43, h='Real Talk: match.', ar='صِلِ التعبيرَ بمعناه', sayL=['you guys', 'I can’t wait', 'Everything’s under control', 'I’ve had more than enough']),
            write(prompt='Your Turn: Role-play a conversation. Imagine you have invited someone for a meal. Discuss the food and the recipes you are preparing. Then switch roles.', ideas=['First, I’m going to make …', 'Then for the main dish …', 'Would you like some more?'], page=43, h='Your Turn', ar='تخيّلْ أنّك دعوتَ ضيفًا إلى وجبة'),
        ]),
        'd': dict(t='Reading: Foods from the Americas', ar='القراءة: أطعمةٌ من الأمريكتين', learn=[
            read('Foods from the Americas', [
                'Tomatoes. Tomatoes are native to Mexico and Central America, and the Aztecs grew them back in the eighth century. In the sixteenth century, Spanish explorers introduced tomatoes to Spain, and the tomato’s popularity spread quickly through Europe. The French, Germans, and Italians absolutely loved them. But the British thought they were poisonous at first. In the nineteenth century, a British diplomat introduced tomatoes to the Middle East, and now Egypt is among the world’s top tomato producers.',
                'Avocado. The Aztecs also cultivated the avocado (they called it ahuactl). The avocado is an oily fruit, rich in vitamins A, B, and C. The fruit does not get ripe on the tree. People need to pick it from the tree before it develops its flavor and full maturity. Sailors used to call avocados “seaman’s butter,” because the fruit lasts for a long time, and it was good for sea voyages.',
                'Chocolate. Chocolate (chocolatl in the Aztec language) was the treasured drink of the Aztecs. When the Spaniard Hernán Cortés arrived in Mexico in 1519, the Aztecs gave him chocolate as part of a royal welcome. It is said that the Aztec Emperor, Moctezuma, used to drink 50 cups of chocolate a day out of a gold cup. The Spanish introduced chocolate to Europe. However, it was only in the nineteenth century that Henri Nestlé, in Switzerland, created the first bar of chocolate. Nowadays, very few people can resist the sweet food—once only for kings.'],
                page=44, h='Before Reading: What do you know about the foods on these pages?', ar='اقرأ'),
            read('Pasta with Tomato Sauce', ['INGREDIENTS: 5 cloves garlic · 3 cups chopped tomatoes · 5 tablespoons olive oil · salt and pepper to taste · fresh basil to taste · 1 package pasta.', 'DIRECTIONS: Pasta: Cook separately according to package directions. Sauce: First, chop the garlic into tiny pieces. Then put the tomatoes, olive oil, and garlic in a saucepan with salt and pepper, and cook on moderate to low heat for 20 minutes. After the sauce is thick, remove the pan from the heat. Tear fresh basil into pieces and add it to the sauce. Pour the sauce over the pasta.'], page=45, h='Recipe', ar='وصفة'),
            read('Brownies', ['INGREDIENTS: ¾ cup margarine · 1 ½ cups sugar · 1 ½ teaspoons vanilla · 3 eggs · ¾ cup flour · ½ cup dark cocoa (powdered chocolate) · ½ teaspoon baking powder · ½ teaspoon salt.', 'DIRECTIONS: Mix the margarine, sugar, and vanilla in a bowl. Add the eggs, and mix well. After that, add the flour, cocoa, baking powder, and salt. Put the mixture into a baking pan, and bake it in a hot oven at 180° C (350° F) for 40 to 45 minutes.'], page=45, h='Recipe', ar='وصفة'),
            read('Guacamole', ['INGREDIENTS: 2 ripe avocados · 2 tablespoons lemon juice · 1 small onion, chopped · ½ teaspoon salt · hot sauce (Tabasco or chili) to taste.', 'DIRECTIONS: Before you cut the avocados, make sure that they are ripe. Mash them in a bowl with the lemon juice. After that, add the chopped onion and the salt. Finally, add the hot sauce to taste, and mix the ingredients well. Serve the guacamole with tortilla chips.'], page=45, h='Recipe', ar='وصفة'),
            words(V['4d'], page=44, h='Words from the reading', ar='مفرداتٌ من النصّ (المعاني: إثراء)'),
        ], practice=[
            tf([['The Spanish introduced tomatoes to Europe.', True], ['Tomatoes are not grown in the Middle East.', False, 'Egypt is among the world’s top tomato producers.'], ['Early sailors used avocados because they tasted like butter.', False, 'Because the fruit lasts a long time and was good for sea voyages.'], ['Moctezuma sent the king of Spain a gold cup to drink chocolate from.', False, 'The Aztecs gave Cortés chocolate as part of a royal welcome.'], ['The first chocolate bars date from the twentieth century.', False, 'Henri Nestlé created the first bar in the nineteenth century.'], ['The main ingredient of guacamole is avocado.', True]], page=45, h='A. Answer true or false.', ar='صحيحة أم خطأ؟'),
            ordr(['First, chop the garlic into tiny pieces.', 'Mash them in a bowl with the lemon juice.', 'Pour the sauce over the pasta.'], page=45, h='Recipes: put the words in order (sentences from the directions).', ar='رتِّبِ الكلماتِ (جملٌ من الوصفات)'),
            MC([('In brownies, what do you do after mixing the margarine, sugar, and vanilla?', 'Add the eggs and mix well.', 'Bake it.', 'Add the baking powder.'),
                ('In guacamole, what do you do before you cut the avocados?', 'Make sure that they are ripe.', 'Add the hot sauce.', 'Serve them with chips.'),
                ('In the pasta sauce, how long do you cook the tomatoes, olive oil, and garlic?', 'For 20 minutes on moderate to low heat.', 'For 40 minutes in a hot oven.', 'For 30 minutes.')],
               page=45, h='B. Choose one of the dishes and describe how to make it (check).', ar='صِفْ طريقةَ تحضيرِ الأطباق'),
            write(prompt='10 Project: Work in a group. Plan a meal with foods from different countries or your own country. Write the recipes and illustrate them. Present your meal to the class.', ideas=['For the appetizer we will make …', 'The ingredients are …', 'First, … Then, … Finally, …'], page=45, h='Project', ar='مشروع: وجبةٌ من دولٍ مختلفة'),
        ]),
        'e': dict(t='Writing · Reflexive Pronouns · Because / So', ar='الكتابة · ضمائرُ الانعكاس · because و so', learn=[
            read('A note to Dad', ['Dad, I’m going to make spinach pasta for dinner. Can you please pick up the following things when you go to the supermarket?', '—some grated Parmesan cheese', '—a package of pasta (spaghetti or linguine)', '—some fresh baby spinach', 'I think we have everything else. Wait… buy a bottle of olive oil since there isn’t much left.', 'Thanks a lot. See you tonight. Maha'], page=46, h='A. Write a note to a family member who is going to the supermarket.', ar='اقرأِ الملاحظةَ'),
            grammar(['Use sequence words to show the order things happen: first, next, then, after that, finally.', 'To boil an egg, first boil the water in a pot. Next, put the egg into the water. Then, wait 3-5 minutes. After that, remove the egg from the water. Finally, serve the egg.', 'Use time words such as when and until: Fry the onion in oil until it is golden brown. · When the water boils, put the spaghetti in the pot.'], page=46, note='كلماتُ التسلسل وكلماتُ الزمن'),
            grammar(['I — myself · you — yourself · he — himself · she — herself · it — itself · we — ourselves · you — yourselves · they — themselves', 'Use the reflexive pronoun when the subject and the object are the same person: He likes to look at himself in the mirror.', 'You can also use it to say that you did something without anyone’s help: I made the cake myself.'], page=47, note='ضمائرُ الانعكاس عندما يكونُ الفاعلُ والمفعولُ الشخصَ نفسَه'),
            grammar(['The subordinate conjunction because introduces a reason—it tells why: You should eat a good breakfast because it gives you energy.', 'The conjunction so introduces a consequence or a result: We didn’t have anything to eat at home, so we went out for dinner.'], page=47, note='because = لأنّ (السبب) · so = لذلك (النتيجة)'),
        ], practice=[
            match(['Step 1', 'Step 2', 'Step 3', 'Step 4', 'Step 5', 'Step 6', 'Step 7', 'Step 8'], ['Start by cooking the pasta according to the package directions.', 'Drain the pasta and put aside 1/2 cup of the cooking water.', 'Next, heat the olive oil in a large frying pan over medium heat.', 'Add the garlic to the hot oil and cook for about 1-2 minutes.', 'After that, slowly add the spinach and gently stir it with the garlic.', 'When the spinach is soft, stir in the cream cheese, the cooking water, and salt.', 'Then add the Parmesan cheese and nutmeg to the sauce and stir it well.', 'Finally, add the pasta and combine it with the sauce.'], page=46, h='B. Spinach Pasta: put the directions in the correct order (steps 1–8).', ar='رتِّبْ خطواتِ الوصفةِ من ١ إلى ٨'),
            BL([('Nawal cut', 'while she was peeling potatoes.', 'herself', 'himself', 'itself'),
                ('The instructions on the box say: “Do it', '.”', 'yourself', 'yourselves', 'itself'),
                ('Welcome everyone! Please help', 'to coffee and snacks.', 'yourselves', 'yourself', 'themselves'),
                ('My father was hungry, so he made', 'a sandwich.', 'himself', 'herself', 'myself'),
                ('When you set the timer, the oven will turn', 'off.', 'itself', 'himself', 'themselves'),
                ('Our refrigerator broke down, so we bought', 'a new one.', 'ourselves', 'ourself', 'themselves'),
                ('The children are old enough to look after', '.', 'themselves', 'themself', 'ourselves'),
                ('I burned', 'when I took the cake out of the oven.', 'myself', 'himself', 'yourself')],
               page=47, h='A. Complete the sentences with the correct reflexive pronouns.', ar='أكملْ بضميرِ الانعكاسِ الصحيح'),
            BL([('The service was excellent,', 'they left the waiter a big tip.', 'so', 'because', 'but'),
                ('She bought four frozen pizzas', 'they were on sale.', 'because', 'so', 'but'),
                ('Avocados are good for you', 'they’re rich in vitamins.', 'because', 'so', 'but'),
                ('Ali didn’t feel well,', 'his mother made him some chicken soup.', 'so', 'because', 'but'),
                ('I can’t make cookies', 'I don’t have all the ingredients.', 'because', 'so', 'but'),
                ('She didn’t remember the recipe,', 'she called her mother.', 'so', 'because', 'but')],
               page=47, h='B. Complete the sentences with so or because.', ar='أكملْ بـ so أو because'),
            MC([('Join: The bread was stale. We threw the bread away.', 'The bread was stale, so we threw it away.', 'The bread was stale because we threw it away.', 'We threw it away, because the bread stale.'),
                ('Join: I can’t cut the steak with this knife. The knife isn’t sharp enough.', 'I can’t cut the steak with this knife because it isn’t sharp enough.', 'I can’t cut the steak with this knife, so it isn’t sharp enough.', 'The knife isn’t sharp enough so I can’t it cut.'),
                ('Join: Maha is on a diet. She avoids eating foods with lots of calories.', 'Maha is on a diet, so she avoids eating foods with lots of calories.', 'Maha is on a diet because she avoids eating foods with lots of calories.', 'Maha avoids calories, so on a diet.'),
                ('Join: I really enjoy cooking. Cooking is fun and relaxing.', 'I really enjoy cooking because it is fun and relaxing.', 'I really enjoy cooking, so it is fun and relaxing.', 'I really enjoy cooking so is fun relaxing.')],
               page=47, h='C. Join the sentences with so and because. Use the pronoun it where necessary.', ar='صِلِ الجملتين بـ so أو because'),
            write(prompt='A–C. Write the ingredients and the directions for your favorite recipe. Use the imperative and sequence words (first, next, then, after that, finally).', ideas=['Ingredients: …', 'First, …', 'Next, …', 'Finally, …'], page=46, h='My favorite recipe', ar='وصفتي المفضّلة'),
        ]),
    })

# ═══════════════ الوحدة ٥ — Since When? (٤٨–٥٧) ═══════════════
UT5 = 'Unit 5 · Since When?'

def U5():
    return unit(5, 48, UT5, {
        'a': dict(t='Listen and Discuss · Pair Work', ar='استمعْ وناقشْ: الاختراعات', learn=[
            read('Inventions', [
                'Many inventions aren’t as old as you think. The following inventions are part of people’s everyday lives, but some haven’t been around for all that long. Read about their history. Does any of the information surprise you?',
                'PRINTERS. Mass printing has been around since Johannes Gutenberg invented movable type and the printing press in 1440 in Germany. Nowadays, small, portable, high-tech printers can be found in offices and homes everywhere.',
                'COMPUTERS. Computers have changed the lives of so many people. The IBM 701 computer produced in 1953 was huge, slow, and took up an entire room. It was the first computer that was successfully sold to businesses. Smaller PCs came into widespread use in the 1980s. Over the last few years, laptop computers have become smaller, faster, and lighter, and they contain a greater number of features.',
                'CAMERAS. Digital photography hasn’t been around for that many years. In 1975, Steven Sasson, an engineer at Eastman Kodak, captured a black-and-white image on a digital cassette tape at a resolution of .01 megapixels. Before that, cameras used rolls of film to produce a photograph. George Eastman introduced rolls of film to the public in 1888 for use in his box camera.',
                'TELEVISIONS. Television has been around for a long time. The television set has become a common household device. It first became commercially available in the late 1930s, and black-and-white TVs became widespread in homes in the 1960s. Nowadays, we have digital color TVs and even mirrors that are also TV screens.',
                'STOVES AND OVENS. The first successful gas stove appeared in 1826, and the first electric stove in 1891. The microwave oven was invented by accident in 1946, when engineer Percy Spencer realized that microwaves could heat and cook foods faster than conventional ovens. The first microwave oven for use in homes was produced in 1967.',
                'CELL PHONES. Portable cellular phones first appeared in the 1970s. The early model was called “the brick.” It weighed 2 pounds (907 grams), offered just a half hour of talk time for every recharge, and sold for $3,995. Even though it was clumsy and expensive, consumers lined up by the hundreds to buy the first cellular phones as soon as they hit the market. Since then, phones have gotten smaller and much lighter, and they have become a necessary part of everyday life.'],
                page=48, h='How long do you think these inventions have been around? Which of them can’t you live without?', ar='اقرأْ عن الاختراعات'),
            words(V['5a'], page=48, h='Words from the article', ar='مفرداتٌ من المقال (المعاني: إثراء)'),
            dialog([['A', 'How long have people used cell phones?'], ['B', 'They’ve used them since the seventies.'], ['A', 'How long have you had a computer?'], ['B', 'I’ve had a computer for a long time.']], page=49, h='Pair Work: Ask and answer about the inventions.', ar='اسألْ وأجِب'),
        ], practice=[
            MC([('How long has IBM produced commercially successful computers?', 'Since 1953.', 'Since 1975.', 'Since the 1980s.'),
                ('Has printing been around for a long time?', 'Yes, since 1440, when Gutenberg invented the printing press.', 'No, only since the 1980s.', 'No, only since 1975.'),
                ('How long have TV sets been common in homes?', 'Since the 1960s.', 'Since 1826.', 'Since the 1970s.'),
                ('How long ago did the first microwave ovens appear in homes?', 'In 1967.', 'In 1946.', 'In 1891.'),
                ('Since when has George Eastman’s box camera used rolls of film?', 'Since 1888.', 'Since 1975.', 'Since 1440.'),
                ('For how many years have people had cell phones?', 'Since the 1970s.', 'Since 1888.', 'Since the 1930s.')],
               page=49, h='B. Comprehension. Answer about the inventions.', ar='أجبْ عن الأسئلةِ حول الاختراعات'),
            tf([['The microwave oven was invented by accident.', True], ['The first electric stove appeared before the first gas stove.', False, 'Gas stove: 1826. Electric stove: 1891.'], ['The early cell phone “the brick” offered only half an hour of talk time.', True], ['The IBM 701 computer was small and fast.', False, 'It was huge, slow, and took up an entire room.']], page=49, h='إثراء: True or false?', ar='إثراء: صحيحة أم خطأ؟'),
        ]),
        'b': dict(t='Grammar', ar='القواعد: المضارعُ التامّ · for و since', learn=[
            grammar(['Use the present perfect to talk about an action that happened in the past when the exact time isn’t known or important. Use the past tense when the exact time is given.', 'A: Have you ever been to France? B: Yes, I’ve been there. A: When were you there? B: I was there two years ago.'], page=50, note='المضارعُ التامّ عندما لا يُعرفُ الوقتُ بالتحديد، والماضي البسيط عند ذكرِ الوقتِ'),
            grammar(['Use the present perfect with for and since to talk about an action that began in the past and continues into the present.', 'For indicates the period of time: for two months, for a year, for a long time.', 'Since indicates when the action began: since yesterday, since last June.', 'I’ve lived here for several years. · I’ve lived here since 2018.'], page=50, note='for + مدّة · since + نقطة بداية'),
            grammar(['I’ve / You’ve / We’ve / They’ve / He’s / She’s studied English for five years. / since third grade.', 'I/You/We/They haven’t · He/She hasn’t received an email for two days. / since Tuesday.', 'How long have you played football? I’ve played football for three years. / since I was 12.'], page=50, note='التركيبُ: have/has + التصريف الثالث. السؤال: How long have you…?'),
            grammar(['People have had credit cards since 1950 / for about 70 years.', 'Inventions: credit card 1950 · canned food the early 1800s · wristwatch 1868 · radio 1901 · toothpaste 1824 · electric lightbulb 1879 · filmmaking 1895 · paper clip 1867 · airplane 1903 · ballpoint pen 1888'], page=51, note='جدولُ الاختراعات للتدرّب على for / since'),
            dialog([['A', 'Do you have a credit card?'], ['B', 'Yes, I do.'], ['A', 'How long have you had it?'], ['B', 'I’ve had it for two years.'], ['A', 'Have you ever been on a plane?'], ['B', 'Yes, I have. I flew on a plane on my vacation.']], page=51, h='C. Ask and answer questions with a partner.', ar='اسألْ وأجِب'),
        ], practice=[
            BL([('Hameed has had the same TV', '15 years.', 'for', 'since', 'ago'),
                ('I’ve had my laptop', 'last June.', 'since', 'for', 'ago'),
                ('We’ve worked on this project', 'a month.', 'for', 'since', 'ago'),
                ('My friends haven’t visited me', 'my graduation.', 'since', 'for', 'ago'),
                ('We haven’t used our car', 'a long time.', 'for', 'since', 'ago'),
                ('I’ve been drinking tea', 'years.', 'for', 'since', 'ago'),
                ('Tariq has worn glasses', 'the age of seven.', 'since', 'for', 'ago'),
                ('', 'when have you had that beautiful watch?', 'Since', 'For', 'Ago')],
               page=50, h='A. Complete the sentences with for or since.', ar='أكملْ بـ for أو since'),
            BL([('People have had credit cards', '1950.', 'since', 'for', 'ago'),
                ('People have used the radio', '1901.', 'since', 'for', 'ago'),
                ('People have had the electric lightbulb', '1879.', 'since', 'for', 'ago'),
                ('People have flown airplanes', '1903.', 'since', 'for', 'ago'),
                ('People have used toothpaste', 'almost 200 years (since 1824).', 'for', 'since', 'ago')],
               page=51, h='B. Make sentences about the inventions.', ar='كوِّنْ جملًا عن الاختراعات'),
            BL([('People', 'to keep cool or keep their food cool for ages.', 'have tried', 'tried', 'try'),
                ('The Chinese', 'ice cream 4,000 years ago.', 'invented', 'have invented', 'invent'),
                ('…and they', 'it in snow in underground chambers.', 'kept', 'have kept', 'keep'),
                ('In Baghdad in the eighth century, a king', 'snow…', 'imported', 'has imported', 'import'),
                ('…and', 'it in the walls of his summer home to cool the home.', 'put', 'has put', 'puts'),
                ('In 1834, Jacob Perkins', 'a machine to make ice in London.', 'built', 'has built', 'builds'),
                ('The first home refrigerators', 'in the early 1920s.', 'appeared', 'have appeared', 'appear'),
                ('Since then, people', 'their food in refrigerators.', 'have preserved', 'preserved', 'preserve'),
                ('About the same time, air conditioning of large spaces', 'possible.', 'became', 'has become', 'becomes'),
                ('Since that time, people', 'themselves with air conditioners in stores, offices, and homes.', 'have cooled', 'cooled', 'cool')],
               page=51, h='D. Keep Cool: complete the paragraph with the present perfect or simple past.', ar='أكملْ بالمضارعِ التامّ أو الماضي البسيط'),
            MC([('___ you ever been to France?', 'Have', 'Did', 'Do'),
                ('When ___ you there? — I was there two years ago.', 'were', 'have been', 'are'),
                ('How long ___ you played football?', 'have', 'did', 'are')],
               page=50, h='Check: present perfect or past?', ar='تحقّقْ: مضارعٌ تامّ أم ماضٍ؟'),
        ]),
        'c': dict(t='Listening · Pronunciation · Conversation', ar='الاستماع · النطق · المحادثة', learn=[
            page(52, note='Discuss with a partner: things you’ve done/haven’t done for months, years, ages · since you were small, last year, the age of 10 · things you’ve never done. Example: I haven’t been rock climbing in a long time. OR I’ve never been rock climbing.', h='Discuss', ar='ناقشْ مع زميلِك'),
            page(52, note=PAGE_NOTE + ' (Listening: Fahad and Saeed — answer the questions.)', h='5 Listening', ar='الاستماع'),
            read('Pronunciation: contractions of have', ['How’ve you been?', 'Where’ve you been?', 'What’ve you done?'], page=52, h='Listen. Notice the contractions of have. Then practice.', ar='لاحظْ اختصارَ have'),
            dialog([['Fadi', 'Hi. This is a surprise.'], ['Adnan', 'Hi there. Long time no see.'], ['Fadi', 'Yeah. We haven’t seen each other for about… er…'], ['Adnan', 'Five years. Since high school.'], ['Fadi', 'Has it been that long?'], ['Adnan', 'Yeah. So, how are you doing?'], ['Fadi', 'Great. I’m working in a bank. I’ve been in the accounting department for a year now. And you haven’t changed at all.'], ['Adnan', 'Well, you have. You’re looking more, well, serious. I suppose you’re happy with your job?'], ['Fadi', 'Yes, very much so.'], ['Adnan', 'This is good, as it is important to like one’s job.'], ['Fadi', 'And what have you been up to?'], ['Adnan', 'I’ve taken over my father’s restaurant. And I got married last year.'], ['Fadi', 'Really? Congratulations! I’m getting married next month. I wanted to finish college and start a career before I settled down.']], page=53, h='Conversation', ar='استمعْ إلى المحادثة', title='Long Time No See'),
            words(V['5r'], page=53, h='Real Talk', ar='تعابيرُ من الحياة اليومية'),
        ], practice=[
            MC([('How long has it been since Adnan and Fadi have seen each other?', 'About five years, since high school.', 'About one year.', 'About ten years.'),
                ('Have they changed a lot?', 'Fadi has changed (he looks more serious); Adnan hasn’t changed at all.', 'Neither has changed.', 'Both have changed a lot.'),
                ('Where is Fadi working?', 'In a bank, in the accounting department.', 'In a restaurant.', 'In a school.'),
                ('How long has Fadi been working in a bank?', 'For a year.', 'For five years.', 'Since high school.'),
                ('How long has Adnan been married?', 'Since last year (about a year).', 'For five years.', 'He isn’t married.')],
               page=53, h='About the Conversation', ar='أسئلةٌ عن المحادثة'),
            match(['Long time no see.', '…er', 'What have you been up to?', 'Congratulations!', 'settle down'], ['I haven’t seen you for a long time.', 'a sound of hesitation, to show that the speaker is thinking', 'What are you doing these days?', 'a response to good news relating to an achievement', 'get married'], page=53, h='Real Talk: match.', ar='صِلِ التعبيرَ بمعناه', sayL=['Long time no see', 'er', 'What have you been up to', 'Congratulations', 'settle down']),
            write(prompt='Your Turn: Role-play a conversation between you and an old friend you haven’t seen for a long time. 1. Say how long you haven’t seen each other. 2. Say where and when you last met. 3. Say what you’re doing now.', ideas=['We haven’t seen each other for …', 'The last time we met was …', 'I’m working / studying …'], page=53, h='Your Turn', ar='حوارٌ مع صديقٍ قديم'),
            write(prompt='7 About You: How long have you studied English? How long have you played a sport or had a hobby? How long have you lived in your house? How long have you known your best friends?', ideas=['I’ve studied English for …', 'I’ve lived in my house since …', 'I’ve known my best friend for …'], page=52, h='About You', ar='عنك أنت'),
        ]),
        'd': dict(t='Reading: A History of Special Effects', ar='القراءة: تاريخُ المؤثّراتِ الخاصّة', learn=[
            read('A History of Special Effects', [
                'Audiences have been fascinated by the moving images in films ever since the Lumière brothers first showed short films in a café in Paris on December 28, 1895. That day, the audience screamed when a train on the film came straight toward them. Since then, filmmakers have used various techniques to amaze viewers. These techniques form the art of special effects—and create the visual illusions on the screen.',
                'One of the first special effects used in motion pictures was discovered by accident. While filming in the streets of Paris in 1896, Georges Méliès’s camera stopped and started again. When he viewed the film later, he found that the “stop trick” had caused a bus to turn into a carriage and pedestrians to disappear or change into different people. Because the film sequence had been interrupted, the picture seemed to mysteriously change before his eyes. Since then, filmmakers have used tricks like this to make people see things that didn’t happen in real life.',
                'Filmmakers today still use other old techniques such as miniatures and the animation of small-scale models. One of the most famous special effects in film history was the title character in King Kong, made in 1933. The huge gorilla on top of the Empire State Building was actually only 18 inches (45 centimeters) high. The film contained many revolutionary technical innovations for its time.',
                'Another classic was Star Wars (1977) and its sequels, created by George Lucas. His ideas for the imagery and action scenes were so fantastic that the special effects crew often had to invent new techniques to accomplish them. They made many improvements in effects technology and developed a computer-controlled camera to create scenes with more realistic motion.',
                'Nowadays, digital technology has given special effects a totally new dimension. Films such as Jurassic Park, Transformers, and Pirates of the Caribbean have become references in the art of visual effects. Imaginary situations and characters that only existed in books and comic books, such as Spiderman, have also been made to look realistic on television thanks to computer-generated images.',
                'The art of filmmaking never stops. What amazing visual effects will filmmakers use in the future? You’ll see them on the screen soon!'],
                page=54, h='Before Reading: What do you know about early film production? What do you know about special effects?', ar='اقرأ'),
            words(V['5d'], page=54, h='Words from the reading', ar='مفرداتٌ من النصّ (المعاني: إثراء)'),
        ], practice=[
            match(['technique', 'sequence', 'interrupt', 'miniature', 'innovation', 'accomplish'], ['a way of doing things', 'actions or events in a particular order', 'stop in the middle', 'a small model', 'a new way of doing things', 'succeed in doing something'], page=55, h='A. Match the words with their meanings.', ar='صِلِ الكلمةَ بمعناها', sayL=['technique', 'sequence', 'interrupt', 'miniature', 'innovation', 'accomplish']),
            MC([('How long have audiences watched films?', 'Since 1895, when the Lumière brothers showed short films in Paris.', 'Since 1977.', 'Since 1933.'),
                ('How was the “stop trick” discovered?', 'By accident: Méliès’s camera stopped and started again while he was filming in Paris.', 'A teacher invented it.', 'It was copied from King Kong.'),
                ('What special effect was used for King Kong?', 'A small model of a gorilla, only 18 inches (45 cm) high.', 'A real gorilla.', 'Computer-generated images.'),
                ('How did the special effects crew of Star Wars create realistic motion?', 'They developed a computer-controlled camera.', 'They used a stop trick.', 'They used real spaceships.'),
                ('What films have become references in the art of visual effects?', 'Jurassic Park, Transformers, and Pirates of the Caribbean.', 'King Kong only.', 'Old black and white films.')],
               page=55, h='B. Answer about the article.', ar='أجبْ عن الأسئلة'),
            write(prompt='Discussion: Give examples of special effects in films you’ve seen. Which impressed you the most? Do you like old black and white films? Why, or why not? 10 Project: What is the most important invention of the last century? How has it changed people’s lives?', ideas=['I was impressed by …', 'The most important invention is … because …'], page=55, h='Discussion · Project', ar='ناقشْ واكتبْ'),
        ]),
        'e': dict(t='Writing · The Passive', ar='الكتابة · المبنيّ للمجهول', learn=[
            grammar(['For better cohesion in writing:', '1. Use subject, object, and possessive pronouns or possessive adjectives: I collect stamps. I keep them in albums according to their country and date.', '2. Use demonstrative pronouns and adverbs like: this, that, these, those or then, there: I started collecting stamps five years ago. Since then, I’ve collected over 2,000 of them. This is the oldest stamp that I have. Those are from Argentina.', '3. Use relative pronouns like: who, that, which: The man who gave me this stamp said it is very old.'], page=56, note='الترابطُ في الكتابة: ضمائرُ وأسماءُ إشارةٍ وأسماءٌ موصولة'),
            grammar(['We use the passive to emphasize the action and not who or what does it. To make the passive, we use the verb be and a past participle.', 'Simple Present: Millions of people use the Internet. → The Internet is used by millions of people.', 'Present Perfect: Technology has changed our lives. → Our lives have been changed by technology.', 'Simple Past: Alexander Graham Bell invented the telephone. → The telephone was invented by Alexander Graham Bell.', 'When the agent is not necessary, we leave it out: A thief stole my bike. → My bike was stolen.'], page=57, note='المبنيّ للمجهول: be + التصريف الثالث، ونستعملُ by لذكرِ الفاعلِ عند الحاجة'),
        ], practice=[
            MC([('That (line 3) refers to …', 'the day: December 28, 1895', 'the film', 'the café'),
                ('then (line 5) refers to …', 'the time since 1895 (since the first film show)', 'the future', 'the year 1933'),
                ('These (line 6) refers to …', 'techniques', 'viewers', 'films'),
                ('then (line 15) refers to …', 'since 1896 (the “stop trick”)', 'the year 1977', 'the future'),
                ('this (line 16) refers to …', 'the “stop trick”', 'the bus', 'the camera'),
                ('its (line 20) refers to …', 'the film King Kong', 'the gorilla’s hand', 'the Empire State Building'),
                ('They (line 23) refers to …', 'the special effects crew', 'the audience', 'the films'),
                ('them (line 33) refers to …', 'visual effects', 'filmmakers', 'the audiences')],
               page=56, h='A. Look back at the Reading on page 54. What does each word refer to?', ar='إلى ماذا تعودُ كلُّ كلمة؟'),
            ordr(['The first car was made by Karl Benz in 1886.', 'Cars are produced by companies all over the world today.', 'Many changes have been made in our city.', 'Was penicillin discovered by Alexander Fleming?', 'The documentary was filmed in a desert oasis.', 'Were you invited to the graduation ceremony?', 'English is spoken all over the world.', 'The digital camera was invented by Steven Sasson in 1975.'], page=57, h='A. Change the sentences from active to passive.', ar='حوِّلِ الجملةَ إلى المبنيّ للمجهول (رتِّبِ الكلمات)'),
            MC([('Passive → active: Typewriters have been replaced by word processors.', 'Word processors have replaced typewriters.', 'Word processors are replaced typewriters.', 'Typewriters have replaced word processors.'),
                ('Passive → active: All entrées in this restaurant are served with rice and salad.', 'This restaurant serves all entrées with rice and salad.', 'This restaurant is serving all entrées by rice and salad.', 'Rice and salad served all entrées.'),
                ('Passive → active: Was the first airplane flown by the Wright brothers?', 'Did the Wright brothers fly the first airplane?', 'Was the Wright brothers flying the first airplane?', 'Did the first airplane fly the Wright brothers?'),
                ('Passive → active: Soap has been used by people in the Middle East for nearly 5,000 years.', 'People in the Middle East have used soap for nearly 5,000 years.', 'People in the Middle East used soap since 5,000 years.', 'Soap has used people in the Middle East for nearly 5,000 years.'),
                ('Passive → active: The way we communicate has been changed by cell phones and computers.', 'Cell phones and computers have changed the way we communicate.', 'Cell phones and computers have been changing the way we communicated.', 'We have changed cell phones and computers.'),
                ('Passive → active: Roughly thirteen percent of the world’s oil is produced by Saudi Arabia.', 'Saudi Arabia produces roughly thirteen percent of the world’s oil.', 'Saudi Arabia is produced thirteen percent of the world’s oil.', 'The world’s oil produces Saudi Arabia.'),
                ('Passive → active: An encyclopedia of medical practices was written by Al-Zahrawi in 1000.', 'Al-Zahrawi wrote an encyclopedia of medical practices in 1000.', 'Al-Zahrawi was written an encyclopedia in 1000.', 'An encyclopedia wrote Al-Zahrawi in 1000.'),
                ('Passive → active: Many flying machines were designed by da Vinci, but they were never built.', 'Da Vinci designed many flying machines, but they were never built.', 'Da Vinci was designing many flying machines, but nobody built.', 'Many flying machines designed da Vinci.')],
               page=57, h='B. Change the sentences from passive to active.', ar='حوِّلِ الجملةَ إلى المبنيّ للمعلوم'),
            write(prompt='C. Write about some of your most important possessions. Say how long you’ve had them and why they are special. Use pronouns to link sentences. Project: What is the most important invention of the last century?', ideas=['I’ve had my … for …', 'It is special because …', 'Since then, …'], page=56, h='My important possessions', ar='اكتبْ عن أهمِّ ممتلكاتِك'),
        ]),
    })

# ═══════════════ الوحدة ٦ — Do You Know Where It Is? (٥٨–٦٧) ═══════════════
UT6 = 'Unit 6 · Do You Know Where It Is?'

def U6():
    return unit(6, 58, UT6, {
        'a': dict(t='Listen and Discuss · Pair Work', ar='استمعْ وناقشْ: أيُّ مكانٍ هذا؟', learn=[
            read('Do You Know Where This Place Is?', [
                'Look at each photo, read the text, and guess the name of the city or country. In what ways is it similar to or different from where you live?',
                'A. The public transportation system is the most efficient in the world. The bullet trains can travel at 186 miles (300 kilometers) per hour and are extremely punctual. Fares for the express trains are as expensive as airplane fares, but overall, the time required for the train trip is usually shorter, since there is no need to travel to an airport.',
                'B. The city is known to be one of the safest cities in the world. The overall crime rate is roughly the same as that of Singapore, but lower than that of Tokyo, Toronto, and many other large cities.',
                'C. It is home to one of the oldest universities in the world and one of the largest. Nowadays, the town isn’t as quiet as it used to be, but the quality of life is still just as good. There are lots of green areas, and a quarter of the population cycles around the town: over the bridges, through the parks, and along the narrow streets.',
                'D. Surveys show that the city has the worst traffic in the world. It is worse than Sao Paulo, Brazil. The average commuter spends four hours in traffic per day. There are approximately 6 million cars, taxis, buses, and other vehicles carrying 22 million people.'],
                page=58, h='What do you think people mean when they say a town or neighborhood has a good quality of life?', ar='أيُّ مكانٍ هذا؟'),
            words(V['6a'], page=58, h='Words from the texts', ar='مفرداتٌ من النصوص (المعاني: إثراء)'),
            grammar(['Quality-of-Life Indicators: Cost of living · Cost of housing · Clean air/air quality · Low crime rate · Green areas · Hospitals · Schools · Public transportation · Culture and recreation'], page=59, note='مؤشّراتُ جودةِ الحياة: ما المهمُّ بالنسبةِ إليك؟'),
            dialog([['A', 'Do you know what the cost of living is like in Amman?'], ['B', 'It isn’t as expensive as it is in Abu Dhabi.'], ['A', 'Which do you think is more polluted, Sao Paulo or Mexico City?'], ['B', 'Sao Paulo is just as polluted as Mexico City.']], page=59, h='Pair Work: Ask and answer about the places you know.', ar='اسألْ وأجِب'),
        ], practice=[
            match(['A', 'B', 'C', 'D'], ['Japan', 'Hong Kong', 'Cambridge (England)', 'Mexico City'], page=58, h='Answers: guess the place.', ar='خمِّنِ المكانَ ثم صِلْه (الإجابةُ في أسفلِ الصفحة)'),
            tf([['In Japan, trains are less expensive than planes.', False, 'Express train fares are as expensive as airplane fares.'], ['The trains in Japan travel at a speed faster than sound.', False, 'They travel at 186 miles (300 km) per hour.'], ['The crime rate in Hong Kong is as low as that of Singapore.', True], ['Cambridge has a lot of green areas, but noise is a problem.', False, 'It isn’t as quiet as it used to be, but the quality of life is still just as good.'], ['The traffic in Mexico City is much worse than in Sao Paulo.', True, 'It is worse than Sao Paulo.']], page=59, h='B. Comprehension. Answer true or false.', ar='صحيحة أم خطأ؟'),
            write(prompt='C. Rank the items in the quality-of-life chart from 1–9 (cost of living, cost of housing, clean air, low crime rate, green areas, hospitals, schools, public transportation, culture and recreation). Compare your answers with a partner.', ideas=['For me, the most important is …', 'The least important is …'], page=59, h='Rank the indicators', ar='رتِّبْ مؤشّراتِ جودةِ الحياةِ من ١ إلى ٩'),
        ]),
        'b': dict(t='Grammar', ar='القواعد: المقارنة · as…as · الأسئلةُ غيرُ المباشرة', learn=[
            grammar(['Buses are fast. · Trains are faster than buses. · Planes are the fastest.', 'Bus tickets are expensive. · Train tickets are more expensive. · Plane tickets are the most expensive.', 'Buses are less expensive than taxis. But the subway is the least expensive way to travel.', 'Irregular forms: good / better / the best · bad / worse / the worst'], page=60, note='الصفةُ القصيرة: -er / -est، والطويلة: more / most (أو less / least). الشاذّ: good-better-best · bad-worse-worst'),
            grammar(['Use as…as to say that two things are the same or different. You can use just for emphasis.', 'In Japan, trains are as expensive as planes.', 'This hostel is just as comfortable as the hotel, and it doesn’t cost as much.', 'Our neighborhood isn’t as noisy as our old one, and it isn’t as dangerous.'], page=60, note='as + صفة + as للتشابه، وnot as…as لعدمِ التساوي'),
            grammar(['There is no inversion of the subject and verb in indirect questions.', 'What’s the name of the street? → Do you know what the name of the street is?', 'Where is the nearest bank? → Do you know where the nearest bank is?', 'When does the store open? → Do you know when the store opens?', 'Where can I get good pizza? → Could you tell me where I can get good pizza?', 'How many people live here? → Could you tell me how many people live here?', 'Who planned this town? → Could you tell me who planned this town?'], page=60, note='السؤالُ غيرُ المباشر: ترتيبُ الجملةِ الخبريّةِ بعد كلمةِ الاستفهام (بلا do/does)'),
            dialog([['A', 'In your opinion, what is the best restaurant in town?'], ['B', 'I think it’s Antonio’s.'], ['A', 'I disagree. Antonio’s isn’t as good as Gino’s. Gino’s has better pasta than Antonio’s.'], ['B', 'But Antonio’s is always crowded.'], ['A', 'Of course. It’s the most popular restaurant in town. But it is still not the best place to eat.'], ['B', 'So, can you tell me where the best food in town is?'], ['A', 'In my opinion, it’s at 209 Mulberry Street.'], ['B', 'But that’s where you live.'], ['A', 'Exactly. No one’s cooking is as good as my mom’s.']], page=61, h='D. The completed conversation', ar='المحادثةُ بعد إكمالِها'),
        ], practice=[
            BL([('The downtown area is usually', 'than the suburbs.', 'noisier', 'more noisy', 'noisiest'),
                ('The hospitals in cities are usually', 'than ones in the country.', 'better', 'best', 'gooder'),
                ('Public transportation is', 'at night than during the day.', 'less frequent', 'most frequent', 'more less frequent'),
                ('My hometown has the', 'air of all the towns in this country.', 'cleanest', 'cleaner', 'most clean'),
                ('Many people say that Sao Paulo has the', 'traffic in the world.', 'worst', 'worse', 'baddest'),
                ('The subway is', 'at rush hour than at other times.', 'more crowded', 'most crowded', 'crowdeder'),
                ('Housing is usually', 'in the country than in the city.', 'less expensive', 'the least expensive', 'more less expensive'),
                ('The cost of living in small towns is usually', 'than in big cities.', 'cheaper', 'cheapest', 'more cheap')],
               page=60, h='A. Complete the sentences. Use the correct form of the adjectives.', ar='أكملْ بصيغةِ المقارنةِ أو التفضيل'),
            MC([('The Flash computer is fast. The XYZ model is just as fast.', 'The Flash computer is just as fast as the XYZ model.', 'The Flash computer is just as fast than the XYZ model.', 'The Flash computer is faster as the XYZ model.'),
                ('Majid is a smart young man, and so is his brother Nasr.', 'Majid is just as smart as his brother Nasr.', 'Majid is smarter as his brother Nasr.', 'Majid is just as smart that his brother Nasr.'),
                ('This red car is expensive. The blue car is less expensive.', 'The blue car isn’t as expensive as the red car.', 'The blue car is as expensive as the red car.', 'The blue car isn’t as expensive than the red car.'),
                ('Rome is an amazing city, and so is Paris.', 'Rome is just as amazing as Paris.', 'Rome is more amazing as Paris.', 'Rome is just as amazing like Paris.')],
               page=61, h='B. Write sentences with as…as.', ar='اخترِ الجملةَ الصحيحةَ بـ as…as'),
            ordr(['Do you know where the main post office is?', 'Do you know how often the buses come?', 'Do you know what time the bank opens?', 'Do you know where the nearest pharmacy is?', 'Do you know who can give us directions?', 'Do you know which way the center of town is?', 'Do you know when the gas station closes?', 'Do you know what the name of the highway to town is?'], page=61, h='C. Make indirect questions. Use Do you know…?', ar='حوِّلْ إلى سؤالٍ غيرِ مباشر'),
            BL([('A: In your opinion, what is the', 'restaurant in town?', 'best', 'better', 'good'),
                ('A: Antonio’s isn’t as', 'as Gino’s.', 'good', 'better', 'best'),
                ('Gino’s has', 'pasta than Antonio’s.', 'better', 'best', 'good'),
                ('It’s the', 'restaurant in town.', 'most popular', 'more popular', 'popularest'),
                ('But it is still not the', 'place to eat.', 'best', 'better', 'good'),
                ('So, can you tell me where the', 'food in town is?', 'best', 'better', 'good')],
               page=61, h='D. Complete the conversation. Use comparative and superlative forms.', ar='أكملِ المحادثة'),
        ]),
        'c': dict(t='Listening · Pronunciation · Conversation', ar='الاستماع · النطق · المحادثة', learn=[
            read('Yousef is looking for a place to live', ['Yousef is looking for a place to live. He wants a small, quiet place in a good neighborhood. He doesn’t have a car, but he has a motorcycle. Yousef is a student, and he has a part-time job. He earns about $1,500 a month.', 'Large room near university, fully furnished. Good for single person or student. No parking available. $350 a month.', 'One-bedroom apartment (third floor, no elevator). Good location, near public transportation and park. $700 a month.', 'Small studio apartment. Excellent neighborhood. Lots of green space, quiet, safe, two blocks from shopping mall and train station. Parking available below the building. $450 a month.', 'Small house with a garden in the downtown area. Near restaurants, shopping mall, and sports center. Built-in closets, fully-equipped kitchen. $900 a month.'], page=62, h='1. Work in pairs. Choose the best place for Yousef to live.', ar='اختَرْ أفضلَ مسكنٍ لـ Yousef'),
            page(62, note=PAGE_NOTE + ' (Listening: a news story about garbage and recycling — true or false.)', h='5 Listening', ar='الاستماع'),
            read('Pronunciation: intonation', ['Do you know where the bus stop is?', 'Where is the museum?'], page=62, h='Listen. The indirect question has rising intonation. The information question with Where has falling intonation. Then practice.', ar='لاحظْ نغمةَ الصوت'),
            dialog([['Faris', 'So how long have you lived out here in the suburbs?'], ['Adel', 'Since I started college, about two years ago. The apartment was a bit run down, so I had to renovate it.'], ['Faris', 'Well, you did a good job. It’s really nice and cozy.'], ['Adel', 'I’m glad I moved into this neighborhood. It’s quiet and safe, and I have really nice neighbors.'], ['Faris', 'Are there a lot of stores and green areas in the neighborhood?'], ['Adel', 'Definitely! There are parks and supermarkets and a mall. The only thing is that I spend a lot of time commuting to college. But you can’t have it all. What’s your place like?'], ['Faris', 'Do you know where the Rangers’ stadium is? I live about two blocks away. I often can’t find a place to park, and there’s sometimes a lot of noise because of the games.'], ['Adel', 'Why don’t you find another place and move out?']], page=63, h='Conversation', ar='استمعْ إلى المحادثة', title='The Neighborhood'),
            words(V['6r'], page=63, h='Real Talk', ar='تعابيرُ من الحياة اليومية'),
        ], practice=[
            MC([('Is Adel’s neighborhood dangerous?', 'No, it’s quiet and safe.', 'Yes, it’s very dangerous.', 'Yes, it’s noisy.'),
                ('What did he do to his apartment?', 'He renovated it.', 'He sold it.', 'He painted the stadium.'),
                ('What doesn’t he like about the suburbs?', 'He spends a lot of time commuting to college.', 'There are no stores.', 'The neighbors are noisy.'),
                ('Where does Faris live?', 'About two blocks from the Rangers’ stadium.', 'In the suburbs near the college.', 'Far from the city.'),
                ('What doesn’t Faris like about his place?', 'He often can’t find a place to park, and there’s noise because of the games.', 'The apartment is run down.', 'It is too far from the stadium.')],
               page=63, h='About the Conversation', ar='أسئلةٌ عن المحادثة'),
            match(['a bit', 'run down', 'Definitely!', 'The only thing is that…', 'you can’t have it all'], ['a little', 'in need of fixing / not looked after', 'an expression that shows strong agreement', 'used to introduce a problem / issue', 'everything has something negative'], page=63, h='Real Talk: match.', ar='صِلِ التعبيرَ بمعناه', sayL=['a bit', 'run down', 'Definitely', 'The only thing is that', 'you can’t have it all']),
            write(prompt='Your Turn: Talk with your partner about your neighborhood. 1. Where do you live — in a house or an apartment? 2. What do you like/dislike about your neighborhood? 3. What facilities are in your neighborhood?', ideas=['I live in …', 'I like … but I don’t like …', 'There is / are …'], page=63, h='Your Turn', ar='تحدّثْ عن حيِّك'),
            write(prompt='7 About You: Describe three things in your town that have changed in the last year or two. Talk about something that has become cheaper or more expensive recently. What are the best restaurants, stores, and hangout places in your town?', ideas=['… has changed.', '… has become cheaper / more expensive.'], page=62, h='About You', ar='عنك أنت'),
        ]),
        'd': dict(t='Reading: The Bride of the Red Sea', ar='القراءة: عروسُ البحرِ الأحمر', learn=[
            read('The Bride of the Red Sea', [
                'For 20 consecutive years, Jeddah has been named a “global city” by the GaWC for offering a high quality of life to its citizens. So what makes Jeddah a global city and one of the best places to live in the Middle East? Residents and visitors point out several aspects relating to everyday life, such as the city’s cultural diversity, modern architecture and engineering, rich cultural heritage, and high quality of education.',
                'Jeddah is a leading destination for international students and travelers. It has several public and private universities that provide a very high standard of academics. Jeddah is also the gateway to the Holy City of Makkah and hosts millions of pilgrims from around the world on their way to Hajj every year.',
                'Jeddah has been an example of modern architectural and engineering innovation since the 1980s. One of the city’s major landmarks is King Fahd’s Fountain, the highest fountain in the world. It jets water as high as 312 meters (1024 feet) and can be seen from nearly everywhere in the city. Other landmarks include the NCB Tower, the IDB Tower, and the Jeddah Municipality Tower. There are also plans to build the 1,000-meter high Kingdom Tower, which, when completed, will be the world’s tallest building.',
                'During the 1980’s, many works of art were introduced into Jeddah’s public areas, making it one of the largest open-air galleries in the world. Modern sculptures, ranging from abstract works to traditional coffee pots and airplanes, decorate the pedestrian streets and roundabouts of the city. There are also a number of museums and galleries to visit. Bayt Naseef in Al-Balad was once home to the wealthy merchant family who hosted King Abdulaziz Ibn Saud in 1925. Today, it houses a historic museum and heritage exhibits.',
                'The historic center of Al-Balad is a charming blend of traditional houses and modern glass skyscrapers, and its huge marketplace features a combination of traditional souqs and designer boutiques. Today, huge efforts are being made to preserve its historical architecture.',
                'The city is also famous for its recreation. It is home to many famous football and athletic clubs. A light breeze cools the coast in the Corniche area, where visitors can eat at the many restaurants, relax by the beach, and have fun at the amusement park. And the beautiful coral reefs of the Red Sea are popular with scuba divers. There’s always something interesting to do in Jeddah, the “Bride of the Red Sea.”'],
                page=64, h='Before Reading: Which cities in the Middle East do you think have the best quality of life? What do you base your opinions on?', ar='اقرأ'),
            words(V['6d'], page=64, h='Words from the reading', ar='مفرداتٌ من النصّ (المعاني: إثراء)'),
        ], practice=[
            MC([('for 20 consecutive years (line 1)', 'an unbroken series', 'recent', 'next or future'),
                ('point out several aspects (line 6)', 'features', 'ideas', 'ways'),
                ('a leading destination (line 10)', 'most important', 'popular', 'winning'),
                ('it houses a historic museum (line 39)', 'holds', 'visits', 'protects'),
                ('a combination of traditional souqs (line 44)', 'mixture', 'series of numbers', 'things joined')],
               page=65, h='A. Choose the meaning of the underlined words that best fits the reading context.', ar='اخترِ المعنى الأنسب في السياق'),
            tf([['You can meet people from different cultures in Jeddah.', True], ['You can study at university in Jeddah.', True], ['You can visit the world’s tallest fountain.', True, 'King Fahd’s Fountain is the highest fountain in the world.'], ['You can see modern sculptures at Bayt Naseef.', False, 'The sculptures decorate the streets and roundabouts; Bayt Naseef is a museum.'], ['You can go shopping in Al-Balad.', True], ['You can visit the Kingdom Tower.', False, 'It is only planned; it hasn’t been built yet.']], page=65, h='B. Mark which things a visitor can do in Jeddah, according to the article.', ar='ضعْ ✓ أو ✗ بحسبِ المقال'),
            write(prompt='Discussion: What city would you like to live in? Why? 10 Project: Select a town or city in your country or in the world. Present its features to the class and say why you chose it.', ideas=['I would like to live in … because …', 'It has …'], page=65, h='Discussion · Project', ar='ناقشْ واكتب'),
        ]),
        'e': dict(t='Writing · The Definite Article', ar='الكتابة · أداةُ التعريف the', learn=[
            read('Vision 2030 (adapted)', [
                'Saudi Arabia has many natural resources, such as oil, gold and other valuable minerals. More importantly, it is blessed with the strength and potential of its people. The children of Saudi Arabia will create a great future and the government will support its people and country.',
                'The families of Saudi Arabia are a strong and important part of society. Families will receive all the help they need to raise their children according to Islamic values and help them develop their abilities.',
                'The country is rich in culture. More cultural events and activities will be organized to educate and provide entertainment. The government has a strong commitment to education and recreation. There will be more libraries, galleries and museums as well as sports facilities for everyone.',
                'Health care and education will be available to all citizens making their lives happier and more secure. A healthy economy offers opportunities to large and small businesses. Quality services and facilities will attract investors from different countries. A renewed business environment will provide professional opportunities to all citizens.',
                'A high-quality educational system that meets the needs of the job market will provide Saudi professionals with the necessary knowledge and skills.',
                'Saudi Arabia is also blessed with a good location – in between Africa, Asia and Europe – which helps trade. It also has a beautiful natural environment with a stable climate, which will allow us to develop tourism and attract visitors.',
                'Telecommunications and information technology will be developed in and around cities. This will make it easier for people to communicate across the globe and access information.',
                'Government services will support the growth and development of private and non-profit organizations and help them to operate successfully.'],
                page=66, h='B. Read the extract from the Vision 2030 program. Circle each asset and underline each aim.', ar='اقرأْ مقتطفًا من رؤية ٢٠٣٠'),
            grammar(['Most forms of writing are organized in paragraphs.', '1. Essays begin with an introductory paragraph that presents the main idea of the essay.', '2. The main body of an essay may have one or many paragraphs. Each paragraph focuses on a specific topic; there is usually a topic sentence.', '3. At the end, there is a conclusion that sums up the main idea of the essay.'], page=66, note='بنيةُ المقال: مقدّمة، ثم فقراتُ العرض (لكلٍّ جملةٌ رئيسية)، ثم خاتمة'),
            words(V['6w'], page=66, h='Words for the writing task', ar='مفرداتُ الكتابة (المعاني: إثراء)'),
            grammar(['The definite article the comes before singular and plural nouns: the car, the cars.', 'Use the for specific objects or people that were introduced before or that are known: He is a tourist. The tourist is in Jeddah.', 'Do not use the with plural or noncount nouns when talking in general: Technology is used in classrooms.', 'Use the with the superlative: Planes are the fastest means of transport.', 'Use the for objects that are one of a kind: the Earth · the sun · the moon · the stars · the sky · the sea', 'Use the with the names of oceans, seas, rivers, mountain ranges, deserts, groups of states, and monuments: the Red Sea · the Amazon · the Eiffel Tower · the National Museum · the Arabian Desert · the Alps · the United States · the Pacific Ocean', 'Do not use the with proper names, possessive adjectives, months, days of the week, meals, games, sports, or with the words home, school, work, business, and vacation when used for their purpose: Fahd is my brother. · He is in Dubai on business. · Let’s play tennis after lunch.'], page=67, note='the مع المعروفِ والفريدِ وصيغةِ التفضيلِ والبحارِ والأنهارِ والصحارى، وبدونها مع الأسماءِ العامّةِ والأعلامِ والوجباتِ والرياضات'),
        ], practice=[
            mcq(gaps('When [the] sun goes down at [-] night, you can see [the] moon and [the] stars.', ['the', 'no article'])
                + gaps('[the] Burj Khalifa in [-] Dubai is [the] tallest building in [the] world.', ['the', 'no article'])
                + gaps('[the] Great Pyramid of [-] Giza is one of [the] Seven Wonders of [the] Ancient World.', ['the', 'no article'])
                + gaps('[-] Calligraphers used [-] Kufic script to write [the] first copies of [the] Holy Qur’an.', ['the', 'no article'])
                + gaps('Last year we went on [-] vacation to [the] island of [-] Penang in [-] Malaysia.', ['the', 'no article']),
                page=67, h='A. Write the definite article the where necessary.', ar='أيُّ فراغٍ يحتاجُ the؟'),
            mcq(gaps('We usually play [-] football in [the] park on [-] Saturday morning. In [the] afternoon, we go for [-] lunch at [-] our favorite restaurant by [the] beach.', ['the', 'a', 'no article'])
                + gaps('What makes [-] Jeddah [a] global city and one of [the] best places to live in [the] Middle East? Is it [the] quality of [-] life?', ['the', 'a', 'no article'])
                + gaps('[-] Cambridge is surrounded by [-] green areas; [a] quarter of [the] population cycles around [the] town, through [the] parks, and along [the] narrow streets.', ['the', 'a', 'no article'])
                + gaps('[the] coral reefs in [the] Red Sea are [a] popular destination for [-] scuba divers.', ['the', 'a', 'no article']),
                page=67, h='B. Write the article a, an, or the where necessary.', ar='اخترِ الأداةَ المناسبة'),
            write(prompt='A. Write about Saudi Arabia: make a chart of its assets and what it can achieve (aims) in the future. Use these themes: Family and Community, Education, Environment and Natural Resources, Culture and Recreation, Transportation, Tourism. C. Then write an essay about the aims of your city or neighborhood and how good citizens can help.', ideas=['Saudi Arabia has …', 'In the future, … will …', 'Good citizens can help by …'], page=66, h='Assets and aims', ar='ميزاتٌ وأهداف'),
        ]),
    })

# ═══════════════ EXPANSION Units 4–6 (٦٨–٧٣) ═══════════════
def E2():
    return [
        lesson('e4', 'Language Review', 'مراجعةُ اللغة', (68, 69), unit_t='EXPANSION Units 4–6', badge='🔁', cast=CAST, learn=[
            words(W('go-kart racing|سباق عربات الكارت|🏎️; exploring a cave|استكشاف كهف|🕳️; mountain climbing|تسلّق الجبال|🧗; white-water rafting|التجديف في المياه البيضاء|🛶; skydiving|القفز المظلّي|🪂; riding a camel|ركوب الجمل|🐪'), page=69, h='D. Adventures', ar='مغامراتٌ (المعاني: إثراء)'),
            dialog([['A', 'Have you been go-kart racing?'], ['B', 'I’ve been go-kart racing. / I’ve never been go-kart racing.'], ['A', 'White-water rafting is less dangerous than skydiving, and it’s just as exciting.']], page=69, h='D–F. Say which adventures you have or haven’t done. Defend your opinions.', ar='تحدّثْ عن المغامرات'),
        ], practice=[
            MC([('We only have ___ olive oil left.', 'a little', 'a few', 'many'),
                ('Tony doesn’t eat ___ seafood at all. He’s allergic to it.', 'any', 'a few', 'many'),
                ('I’m trying to lose weight. Please give me only ___ french fries.', 'a few', 'a little', 'much'),
                ('Many children don’t eat ___ fruit because they don’t like it.', 'enough', 'a few', 'many'),
                ('___ milk do you drink in a day?', 'How much', 'How many', 'How few'),
                ('___ eggs do you eat in a week?', 'How many', 'How much', 'How little'),
                ('Have ___ hot tea. It’ll make you feel better.', 'a little', 'a few', 'many')],
               page=68, h='A. Complete the sentences with expressions of quantity.', ar='اخترِ التعبيرَ الكمّيّ'),
            MC([('The cost of living in Rome is just about the same as in Paris.', 'There isn’t much difference.', 'Rome is cheaper.', 'They’re both expensive.'),
                ('My new air conditioner isn’t as noisy as the old one.', 'The new one is less noisy.', 'The new one is just as noisy.', 'The new one is much noisier.'),
                ('This is the most crowded restaurant I’ve ever been in, but it’s always like this.', 'It’s as crowded as usual.', 'It’s more crowded today than usual.', 'It’s sometimes more crowded than this.'),
                ('The taxis are as slow as the buses during rush hour.', 'Buses are as slow as taxis.', 'Taxis are faster.', 'Rush hour is annoying.'),
                ('Our TV screen is as large as yours, but yours has a higher definition.', 'One has a better definition.', 'They’re not the same size.', 'They’re exactly the same.')],
               page=68, h='B. Choose the sentence that means the same thing.', ar='اخترِ الجملةَ المطابِقةَ في المعنى'),
            BL([('Sahar and Asma', 'friends for 10 years, and they call each other often.', 'have been', 'were', 'are being'),
                ('Qassim', 'as a guide before he started his travel agency.', 'worked', 'has worked', 'works'),
                ('The team', 'all their games so far this season.', 'has won', 'won', 'wins'),
                ('I', 'a good film on TV for a long time.', 'haven’t seen', 'didn’t see', 'don’t see'),
                ('Ashraf', 'in a dorm since he went to college.', 'has lived', 'lived', 'lives'),
                ('Hameed and Adel', 'when they were at school.', 'met', 'have met', 'meet')],
               page=68, h='C. Complete the sentences with the present perfect or the simple past form of the verb.', ar='مضارعٌ تامّ أم ماضٍ بسيط؟'),
            write(prompt='E–F. Complete the chart with your opinions of the adventures: the most exciting, the cheapest, the most dangerous, the shortest, the longest, the most tiring, the craziest. Defend your opinions in a group.', ideas=['… is the most exciting.', 'White-water rafting is less dangerous than skydiving, and it’s just as exciting.'], page=69, h='My opinions', ar='آرائي في المغامرات'),
        ], auto=False),
        lesson('e5', 'Reading: Adventure Trips', 'القراءة: رحلاتُ المغامرات', (70, 71), unit_t='EXPANSION Units 4–6', badge='🧗', cast=CAST, learn=[
            read('Adventure Trips', [
                'Biking in the Alps, Germany. Pedaling through the Bavarian countryside is the way to go for many visitors. You can bike through green valleys and past rivers, including the Danube, while enjoying rural landscapes and experiencing life in German villages. The trail takes you over the Alps and crosses several mountain passes to Garmisch-Partenkirchen. The town is Germany’s most famous winter sports center, close to Zugspitze, Germany’s highest mountain. A mountain railway and cable car can take you to the peak. The trip along this scenic route is a real treat.',
                'Skydiving: Flying High in the Rockies, USA. Have you ever dreamed of flying? We can offer you a unique opportunity. SKYHI is top ranked and is the largest and most reliable skydiving facility in Colorado. Every year, people take more than 35,000 jumps at our facility. Conquer your fear, and get an awesome view of the snowy peaks from about 3,000 feet (900 meters) above the Rockies. For those of you who want to relive your greatest adventure over many years, our camera operator will accompany you and film your own personal jump video, or you can even carry your own camera! Location: 1 hour from Denver, Colorado.',
                'White-Water Rafting, Chile. We invite you to come and explore the best-kept secret of Patagonia, an amazing place where glacial lakes are connected by hundreds of kilometers of rivers. The Futaleufu River offers 40 miles (64 kilometers) of top white-water rafting. Come and experience the turquoise-colored rapids rushing through the Andean mountain range. This is the safest ride there is, even for beginners. We’ve been providing rafting trips for more than 30 years.'],
                page=70, h='Before Reading: Discuss the pros and cons of the following adventure sports.', ar='اقرأْ عن رحلاتِ المغامرات'),
            read('Comments from customers about their experience', [
                'The instructor told me to stand up and walk toward the exit door. I thought, “What if my parachute doesn’t open?” I’ve never been so frightened in my life. My camera operator was ready. I couldn’t back out now. So I let myself go out the plane. Those were the most exciting and enjoyable seconds that I have ever experienced. I saw the ground getting closer and closer, and I heard the wind rushing by. I checked my altimeter and pulled the ripcord of my parachute. There was a strong jerk. Suddenly it was calm, and I watched the beautiful landscape below as I floated peacefully to the landing area. — Mitch Taylor',
                'I’ve ridden cross-country for several years, but this was my first cycling tour—and I’m looking forward to the next one. It was spring, there was still some snow on the slopes, and the countryside was green and full of wildflowers. I could smell the fresh scent of the plants in the air when the breeze blew against my face. Biking is much more fun than being stuck inside a car or on a tour bus. I love to be in contact with nature and hear all the sounds: the birds, the trees, the water in the streams. Going uphill can be tiring sometimes, but the views are worth the effort. — Daniel Garcia',
                'At first, I was scared, but after a while, I got used to going up and down. The bumps, spins, and shakes were the least of my worries. I’ve gone to amusement parks since I was a kid, but this was a different matter. It was the real thing, and it was up to us to control the experience and stay safe. I paddled to get away from the rocks, and heard the sound of the boat hitting the water. It splashed up inside the boat, and I got completely soaked. But I wasn’t worried about the freezing water. My objective was to get to the end of the journey safely. It was a great feeling of accomplishment when it was over. — Neil Davenport'],
                page=71, h='Comments from customers about their experience', ar='تعليقاتُ العملاء'),
            words(V['E2'], page=70, h='Words', ar='مفرداتٌ (المعاني: إثراء)'),
        ], practice=[
            match(['Mitch Taylor', 'Daniel Garcia', 'Neil Davenport'], ['skydiving', 'a cycling (biking) tour', 'white-water rafting'], page=71, h='After Reading: what kind of adventure did each person have?', ar='أيُّ مغامرةٍ خاضَها كلٌّ منهم؟'),
            MC([('Who heard the wind rushing by?', 'Mitch Taylor', 'Daniel Garcia', 'Neil Davenport'),
                ('Who could smell the fresh scent of the plants?', 'Daniel Garcia', 'Mitch Taylor', 'Neil Davenport'),
                ('Who heard the sound of the boat hitting the water?', 'Neil Davenport', 'Mitch Taylor', 'Daniel Garcia'),
                ('Who felt frightened, thinking “What if my parachute doesn’t open?”', 'Mitch Taylor', 'Daniel Garcia', 'Neil Davenport'),
                ('Who saw green countryside full of wildflowers?', 'Daniel Garcia', 'Neil Davenport', 'Mitch Taylor'),
                ('Who felt a great feeling of accomplishment at the end?', 'Neil Davenport', 'Mitch Taylor', 'Daniel Garcia')],
               page=71, h='After Reading: fill in the information (Feel · Hear · See · Smell).', ar='أكملِ المعلوماتِ من النصوص'),
            write(prompt='3 Writing: Work with a partner. Write a brochure for an adventure trip in your country. Present it to the class. Discussion: What adventure trips do people take in your country?', ideas=['Come and explore …', 'You can …', 'This is the best way to …'], page=71, h='Brochure', ar='اكتبْ نشرةً لرحلةِ مغامرة'),
        ], auto=False),
        lesson('e6', 'Chant Along: I’ve Missed You!', 'الأنشودة: اشتقتُ إليكم', (72, 73), unit_t='EXPANSION Units 4–6', badge='🎵', cast=CAST, learn=[
            chant('I’ve Missed You!', ['Hello, Mom! Hello, Dad!', 'It’s been a long, long time', 'Since I’ve made a call.', 'It’s been a long, long time', 'Since I’ve seen you all.', 'You have always been in my heart.', 'Listen, son! We’ve thought about you', 'All this time.', 'You’ve been constantly on our mind.', 'We’ve been so far, far apart.', 'Been so busy. Had exams.', 'Have I missed you? Yes, I have.', 'Have I studied? Yes, night and day.', 'I have worked hard', 'To make you proud.', 'I can’t wait to come home.', 'Little brother, is that you?', 'You have grown an inch or two!', 'Little sister, how are you?', 'I have wondered what is new.', 'I’ve missed you all so terribly.', 'Have you thought about how much', 'You mean to me?'], page=72, h='Chant Along', ar='استمعْ وأنشِدْ'),
        ], practice=[
            MC([('constantly', 'all the time', 'forever', 'occasionally'),
                ('proud', 'pleased', 'disappointed', 'worried'),
                ('wonder', 'ask oneself', 'be amazed', 'dream'),
                ('terribly', 'very much', 'not well', 'just a little')],
               page=73, h='Vocabulary: what do the following words mean in the chant?', ar='ما معنى الكلماتِ في الأنشودة؟'),
            tf([['The student hasn’t seen his family for a long time.', True], ['He’s in a distant place.', True], ['He hasn’t studied very hard.', False, 'He studied night and day.'], ['The parents want to know if their son has missed them.', True], ['The student doesn’t want to come home.', False, 'He can’t wait to come home.']], page=73, h='Comprehension: answer true or false.', ar='صحيحة أم خطأ؟'),
            write(prompt='Writing: Imagine you are the student. Write an email to your family. Say what you have been doing, why you miss them, and so on. Project: Do a survey in your class: who communicates long-distance, and what methods are the most popular?', ideas=['Dear Mom and Dad,', 'I’ve been …', 'I miss you because …'], page=73, h='Write an email', ar='اكتبْ رسالةً إلى أسرتِك'),
        ]),
    ]

def VOCAB():
    return [lesson('vocab', 'Vocabulary — Part 1', 'مفرداتُ الفصلِ الأوّل', (-2, -2), badge='📚', cast=CAST, learn=[
        text('<p>مفرداتُ الوحداتِ ١–٦ مجموعةً من نصوصِ الكتاب (المعاني العربيّة: إثراء). اضغطْ أيَّ كلمةٍ لتسمعَ نطقَها.</p>', h='Vocabulary', ar='المفردات', page=4),
        words(V['1a'] + V['1d'], page=2, h='Unit 1 · Lifestyles', ar='الوحدة الأولى'),
        words(V['2a'] + V['2d'], page=12, h='Unit 2 · Life Stories', ar='الوحدة الثانية'),
        words(V['3a'] + V['3d'], page=22, h='Unit 3 · When Are You Traveling?', ar='الوحدة الثالثة'),
        words(V['4a'] + V['4q'] + V['4d'], page=38, h='Unit 4 · What Do I Need to Buy?', ar='الوحدة الرابعة'),
        words(V['5a'] + V['5d'], page=48, h='Unit 5 · Since When?', ar='الوحدة الخامسة'),
        words(V['6a'] + V['6d'], page=58, h='Unit 6 · Do You Know Where It Is?', ar='الوحدة السادسة'),
    ], auto=False)]


UNITS = [
    dict(n=1, t='Lifestyles', ar='أنماطُ الحياة', c='#e0592a', p=[2, 11], items=U1()),
    dict(n=2, t='Life Stories', ar='قصصُ الحياة', c='#1f7ae0', p=[12, 21], items=U2()),
    dict(n=3, t='When Are You Traveling?', ar='متى ستسافر؟', c='#c8102e', p=[22, 31], items=U3()),
    dict(n=0, t='EXPANSION Units 1–3', ar='مراجعةُ الوحداتِ ١–٣', c='#8a3ab8', p=[32, 37], items=E1()),
    dict(n=4, t='What Do I Need to Buy?', ar='ماذا أحتاجُ أن أشتري؟', c='#2f8f4a', p=[38, 47], items=U4()),
    dict(n=5, t='Since When?', ar='منذُ متى؟', c='#0f8b8d', p=[48, 57], items=U5()),
    dict(n=6, t='Do You Know Where It Is?', ar='هل تعرفُ أين هو؟', c='#b8860b', p=[58, 67], items=U6()),
    dict(n=0, t='EXPANSION Units 4–6', ar='مراجعةُ الوحداتِ ٤–٦', c='#6a2c91', p=[68, 73], items=E2()),
    dict(n=0, t='Vocabulary', ar='المفردات', c='#2a6f97', p=[-2, -2], items=VOCAB()),
]
TOC_EXTRA = []
