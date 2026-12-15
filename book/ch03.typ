#import "template.typ": *
#show: book
#chapter("3", "თავი 3 · სადგური", "Глава 3 · Вокзал")
#sec("Lectio · ბაქანი")
#align(center, fig("strip2_0", wd: 100%))
#v(3pt)
#align(center, fig("platform_arrival", wd: 42%))
#v(4pt)
#Lp("დილაა. ყურადღება! ჩამოსვლა: ბაქო → თბილისი.")
#Lp("მატარებელი თბილისშია.")
#Lp("ეს ბაქანია. მატარებელი ბაქანზეა.")
#Lp("რუსლანი ბაქანზეა. ბაქანი 1.")
#v(4pt)
#align(center, fig("board", wd: 5cm))
#v(3pt)
#Lp("ჩამოსვლა: 08:41. ბაქანი 1. ბაქო → თბილისი.")
#v(GAP)
#scene("icon_suitcase", 2cm, [
#Lp("ეს ბარგია.")
#Lp("მე ბარგი მაქვს.")
])
#pagebreak(weak: true)
#sec("Lectio · სადგური")
#scene("icon_station", 2.3cm, [
#Lp("ეს სადგურია.")
#Lp("ეს ცენტრალური სადგურია.")
#Lp("სადგური თბილისშია.")
#Lp("ცენტრალური სადგური თბილისშია.")
])
#align(center, fig("route_panels", wd: 52%))
#tiny[Последовательность шагов (не план здания): перрон → вокзал → выход → площадь → метро → отель. Этажи в источниках расходятся и не показаны.]
#v(4pt)
#Lp("ყურადღება! გასასვლელი იქაა. შესასვლელი აქაა.")
#v(4pt)
#scene("sign_exit", 2.4cm, [
#Lp("ეს გასასვლელია.")
#Lp("გასასვლელი იქაა.")
])
#scene("sign_enter", 2.4cm, [
#Lp("ეს შესასვლელია.")
#Lp("აქ შესასვლელია.")
])
#scene("sign_ticket", 2.4cm, [
#Lp("ეს სალაროა.")
#Lp("სალარო სადგურშია.")
#Lp("სალაროში ბილეთებია.")
])
#scene("sign_info", 2.4cm, [
#Lp("ეს ინფორმაციაა.")
#Lp("ინფორმაციაში თანამშრომელია.")
#Lp("ინფორმაცია სადგურშია.")
])
#pagebreak(weak: true)
#sec("Lectio · თანამშრომელი · საიდან?")
#scene("icon_staff", 2cm, [
#Lp("ეს თანამშრომელია.")
#Lp("თანამშრომელი: — გამარჯობა.")
#Lp("საიდან ხართ?")
#Lp("— მე რუსეთიდან ვარ.")
])
#hint[«Откуда?» — *საიდან?*, ответ с *-დან*: страна + *-დან* = «из страны».]
#v(4pt)
#grid(columns: (1fr,) * 2, column-gutter: 8pt, row-gutter: 4pt, [#Lp("რუსეთი → რუსეთიდან")], [#Lp("თურქეთი → თურქეთიდან")], [#Lp("სომხეთი → სომხეთიდან")], [#Lp("აზერბაიჯანი → აზერბაიჯანიდან")], [#Lp("საქართველო → საქართველოდან")], [#Lp("ბაქო → ბაქოდან")])
#v(GAP)
#v(GAP)
#hint[Диалог. Прочитай вслух, потом ответь за себя.]
#v(4pt)
#Lp("— გამარჯობა. საიდან ხართ?")
#Lp("— გამარჯობა. მე რუსეთიდან ვარ.")
#Lp("— მატარებელი საიდან მიდის?")
#Lp("— მატარებელი ბაქოდან მიდის.")
#Lp("— თქვენ თბილისიდან ხართ?")
#Lp("— არა, მე თბილისიდან არ ვარ. მე რუსეთიდან ვარ.")
#v(GAP)
#hint[Вставь -დან: «Я из Баку», «Поезд из Тбилиси», «Они из Турции».]
#v(4pt)
#Lp("1. მე ბაქო___ ვარ.")
#Lp("2. მატარებელი თბილისი___ მიდის.")
#Lp("3. ისინი თურქეთი___ არიან.")
#tiny[Ответы: ბაქოდან; თბილისიდან; თურქეთიდან.]
#pagebreak(weak: true)
#sec("Lectio · გასასვლელი")
#align(center, fig("strip2_1", wd: 100%))
#v(3pt)
#scene("icon_traveler", 2cm, [
#Lp("— უკაცრავად, სად არის გასასვლელი?")
])
#scene("icon_staff", 2cm, [
#Lp("თანამშრომელი: — პირდაპირ.")
#Lp("მერე მარცხნივ.")
#Lp("გასასვლელი შორს არ არის.")
])
#scene("icon_traveler", 2cm, [
#Lp("— გმადლობთ.")
#Lp("— არაფრის.")
])
#scene("icon_stairs", 2.3cm, [
#Lp("ეს კიბეა.")
#Lp("კიბე მარცხნივაა.")
#Lp("რუსლანი: — ბარგი მაქვს.")
#Lp("კიბე არ მინდა.")
])
#scene("icon_lift", 2.3cm, [
#Lp("ეს ლიფტია.")
#Lp("ლიფტი მარჯვნივაა.")
])
#scene("icon_suitcase", 1.9cm, [
#Lp("მე ბარგი მაქვს.")
#Lp("ლიფტი მინდა.")
#Lp("— უკაცრავად, სად არის ლიფტი?")
])
#scene("icon_staff", 2cm, [
#Lp("თანამშრომელი: — პირდაპირ, მერე მარჯვნივ.")
#Lp("— გმადლობთ.")
#Lp("— არაფრის.")
#Lp("სასტუმრო თბილისშია.")
])
#hint[Диалог у лифта. Прочитай по ролям.]
#v(4pt)
#Lp("— უკაცრავად, ლიფტი სად არის?")
#Lp("— ლიფტი მარჯვნივაა.")
#Lp("— კიბე ახლოსაა?")
#Lp("— დიახ, კიბე მარცხნივაა.")
#Lp("— ბარგი მაქვს. ლიფტი მინდა.")
#Lp("— გმადლობთ. — არაფრის.")
#v(GAP)
#hint[Налево или направо? Ответь по тексту.]
#v(4pt)
#Lp("1. ლიფტი მარჯვნივაა?")
#Lp("2. კიბე მარჯვნივაა?")
#Lp("3. გასასვლელი მარცხნივაა?")
#v(2pt)
#tiny[Ответы: 1. დიახ; 2. არა (მარცხნივაა); 3. დიახ.]
#v(GAP)
#hint[Выбери: მარცხნივ, მარჯვნივ или პირდაპირ.]
#v(4pt)
#Lp("1. ლიფტი ___.")
#Lp("2. კიბე ___.")
#Lp("3. გასასვლელი ___, მერე ___.")
#v(2pt)
#tiny[Ответы: 1. მარჯვნივ; 2. მარცხნივ; 3. პირდაპირ, მერე მარცხნივ (по диалогу).]
#v(GAP)
#Lp("— ბარგი გაქვთ?")
#Lp("— დიახ, ბარგი მაქვს.")
#v(GAP)
#pagebreak(weak: true)
#sec("Lectio · მოედანი")
#align(center, fig("strip2_2", wd: 100%))
#v(3pt)
#scene("icon_station", 2cm, [
#Lp("ეს ცენტრალური სადგურია.")
#Lp("ეს გასასვლელია.")
#Lp("რუსლანი სადგურის მოედანზეა.")
])
#scene("sign_metro", 4cm, [
#Lp("ეს მეტროა.")
#Lp("აქ მეტროა.")
])
#Lp("ეს მოედანია. მეტრო მოედანზეა.")
#v(GAP)
#hint[Диалог на площади. Прочитай по ролям.]
#v(4pt)
#Lp("— უკაცრავად, მეტრო სად არის?")
#Lp("— მეტრო მოედანზეა. ახლოსაა.")
#Lp("— სასტუმრო შორსაა?")
#Lp("— არა, სასტუმრო შორს არ არის.")
#Lp("— გმადლობთ. — არაფრის.")
#v(GAP)
#hint[Близко или далеко? Скажи по-грузински: ახლოსაა или შორსაა.]
#v(4pt)
#block(below: LINEGAP, text(size: BODY, [1. метро на площади]))
#block(below: LINEGAP, text(size: BODY, [2. выход слева]))
#block(below: LINEGAP, text(size: BODY, [3. отель не далеко]))
#v(2pt)
#tiny[Ответы: 1. მეტრო ახლოსაა; 2. გასასვლელი ახლოსაა; 3. სასტუმრო ახლოსაა.]
#v(GAP)
#pagebreak(weak: true)
#sec("Lectio · მეტრო · რუკა")
#fig("strip2_3")
#v(3pt)
#Lp("ეს რუკაა. რუკაზე მეტროა.")
#Lp("რუკაზე წითელი ხაზია. რუკაზე მწვანე ხაზია.")
#Lp("ეს წითელი ხაზია. ეს მწვანე ხაზია. ეს ხაზია.")
#Lp("სადგურის მოედანი 1: წითელი ხაზი. სადგურის მოედანი 2: მწვანე ხაზი.")
#Lp("სადგური რუკაზეა. სადგური სადგურის მოედანზეა.")
#v(GAP)
#scene("icon_traveler", 2cm, [
#Lp("— უკაცრავად, მეტრო ახლოსაა?")
])
#scene("icon_staff", 2cm, [
#Lp("თანამშრომელი: — დიახ, ახლოსაა.")
#Lp("მეტრო შორს არ არის.")
#Lp("— პირდაპირ.")
#Lp("მერე მეტრო.")
#Lp("მეტრო მოედანზეა.")
#Lp("— გმადლობთ.")
#Lp("— არაფრის.")
])
#scene("icon_hotel", 2.1cm, [
#Lp("მე სასტუმროში მივდივარ.")
#Lp("მე მეტროსკენ მივდივარ. = მე მეტროთი მივდივარ.")
])
#scene("icon_traveler", 2cm, [
#Lp("რუსლანი მოედანზეა.")
#Lp("მეტრო ახლოსაა.")
#Lp("რუსლანი მეტროსკენ მიდის.")
])
#pagebreak(weak: true)
#align(center, fig("metro_geo", wd: 69%))
#tiny[Карта Тбилиси с метро: цифры — станции, буквы — места (вокзал и аэропорт тоже). Положение по координатам Wikipedia / Wikidata; часть ориентиров приблизительна.]
#v(GAP)
#v(GAP)
#info[Метро Тбилиси открылось 11 января 1966 года; сейчас в нём две линии и 23 станции. Станция #g("სადგურის მოედანი") до 2011 года называлась #g("ვაგზლის მოედანი"). Данные: Википедия.]
#pagebreak(weak: true)
#sec("Lectio · ჩემი · შენი · მისი")
#scene("icon_suitcase", 2cm, [
#Lp("ეს ჩემი ბარგია.")
#Lp("ეს შენი ბარგია?")
#Lp("— არა, ეს მისი ბარგია.")
])
#grid(columns: (1fr,) * 2, column-gutter: 8pt, row-gutter: 4pt, [#Lp("მე ბილეთი მაქვს.")], [#Lp("მე ჩაი მინდა.")], [#Lp("შენ ბილეთი გაქვს.")], [#Lp("შენ ჩაი გინდა.")], [#Lp("მას ბილეთი აქვს.")], [#Lp("მას ჩაი უნდა.")], [#Lp("მე ბილეთი არ მაქვს.")], [#Lp("მე ჩაი არ მინდა.")])
#v(GAP)
#v(GAP)
#hint[Мой — твой — его: прочитай по столбцам.]
#v(4pt)
#grid(columns: (1fr, 1fr, 1fr), row-gutter: 9pt, column-gutter: 8pt, align: horizon, [#Lp("ჩემი ბილეთი")], [#Lp("შენი ბილეთი")], [#Lp("მისი ბილეთი")], [#Lp("ჩემი ბარგი")], [#Lp("შენი ბარგი")], [#Lp("მისი ბარგი")], [#Lp("ჩემი პასპორტი")], [#Lp("შენი პასპორტი")], [#Lp("მისი პასპორტი")], [#Lp("ჩემი ჩაი")], [#Lp("შენი ჩაი")], [#Lp("მისი ჩაი")])
#v(GAP)
#Lp("— ეს შენი ბილეთია? — დიახ, ეს ჩემი ბილეთია.")
#Lp("— ეს შენი პასპორტია? — არა, ეს მისი პასპორტია.")
#Lp("— ეს მისი ბარგია? — არა, ეს ჩემი ბარგია.")
#v(GAP)
#hint[Вставь: ჩემი, შენი или მისი.]
#v(4pt)
#Lp("1. ეს ___ ბილეთია. (мой)")
#Lp("2. ეს ___ ბარგია? (твой)")
#Lp("3. ეს ___ პასპორტია. (его)")
#Lp("4. ეს ___ ჩაია. (мой)")
#v(2pt)
#tiny[Ответы: 1. ჩემი; 2. შენი; 3. მისი; 4. ჩემი.]
#v(GAP)
#pagebreak(weak: true)
#sec("ქალაქი · Город")
#Lp("სადგური თბილისშია. სადგურის მოედანზე მეტროა.")
#Lp("ეს ცენტრალური სადგურია. სადგური მოედანზეა.")
#text(size: NOTE)[Тбилисский центральный вокзал — это и торговый центр Tbilisi Central. Рядом станция метро «Площадь вокзала» (სადგურის მოედანი): пересадка между красной и зелёной линиями; под вокзалом, по Википедии. Станций «Площадь вокзала» две (1 — красная линия, 2 — зелёная). К какому району относится вокзал (Дидубе или Чугурети) — не подтверждено источниками. Знаки двуязычные, но найти выход на перрон бывает непросто, этажи в источниках расходятся — сверить на месте (см. review-needed.md).]
#v(GAP)
#hint[Диалог у вокзала: прочитай по ролям.]
#v(4pt)
#Lp("— უკაცრავად, სადგური სად არის?")
#Lp("— სადგური თბილისშია. აი, პირდაპირ.")
#Lp("— მეტრო ახლოსაა?")
#Lp("— დიახ, მეტრო მოედანზეა.")
#Lp("— გმადლობთ. — არაფრის.")
#v(GAP)
#hint[Подставь вместо *მეტრო*: *ლიფტი*, *გასასვლელი*, *სასტუმრო* и ответь *მარცხნივ* или *მარჯვნივ*.]
#v(4pt)
#Lp("ლიფტი ახლოსაა? — დიახ, მარჯვნივაა.")
#Lp("გასასვლელი შორს არის? — არა, მარცხნივაა.")
#hint[Переведи на грузинский.]
#v(4pt)
#block(below: LINEGAP, text(size: BODY, [1. Вокзал в Тбилиси.]))
#block(below: LINEGAP, text(size: BODY, [2. Лифт справа.]))
#block(below: LINEGAP, text(size: BODY, [3. Выход далеко?]))
#v(2pt)
#tiny[Ответы: 1. სადგური თბილისშია. 2. ლიფტი მარჯვნივაა. 3. გასასვლელი შორსაა?]
#v(GAP)
#pagebreak(weak: true)
#sec("Что ты услышишь")
#hint[Фразы, которые говорят вокруг тебя. Читай слева, проверяй справа.]
#v(4pt)
#grid(columns: (1fr, 1fr), row-gutter: 9pt, column-gutter: 8pt, align: horizon, [#Lp("უკაცრავად.")], [#hint[Простите (чтобы обратиться).]], [#Lp("პირდაპირ და მარცხნივ.")], [#hint[Прямо и налево.]], [#Lp("მარჯვნივ.")], [#hint[Направо.]], [#Lp("მარცხნივ.")], [#hint[Налево.]], [#Lp("ბარგი მაქვს.")], [#hint[У меня есть багаж.]], [#Lp("მეტრო ახლოსაა.")], [#hint[Метро близко.]], [#Lp("გასასვლელი იქაა.")], [#hint[Выход там.]], [#Lp("ყურადღება!")], [#hint[Внимание! (объявление)]], [#Lp("მეტრო შორს არ არის.")], [#hint[Метро недалеко.]], [#Lp("ბარგი გაქვთ?")], [#hint[У вас есть багаж?]])
#v(GAP)
#hint[Куда идти? Скажи по-русски: прямо, налево или направо.]
#v(4pt)
#Lp("1. პირდაპირ.")
#Lp("2. მარცხნივ.")
#Lp("3. მარჯვნივ.")
#Lp("4. პირდაპირ, მერე მარცხნივ.")
#v(2pt)
#tiny[Ответы: 1. прямо; 2. налево; 3. направо; 4. прямо, потом налево.]
#v(GAP)
#hint[Близко или далеко?]
#v(4pt)
#Lp("1. მეტრო ახლოსაა.")
#Lp("2. გასასვლელი შორს არ არის.")
#Lp("3. სასტუმრო შორსაა.")
#v(2pt)
#tiny[Ответы: 1. близко; 2. близко (не далеко); 3. далеко.]
#v(GAP)
#pagebreak(weak: true)
#sec("Что сказать")
#scene("icon_traveler", 2.1cm, [
#Lp("უკაცრავად, სად არის გასასვლელი?")
#Lp("უკაცრავად, სად არის მეტრო?")
#Lp("უკაცრავად, სად არის ლიფტი?")
])
#Lp("მე ბარგი მაქვს. გმადლობთ.")
#v(4pt)
#hint[Рассказ о себе, строка 4: #text(fill: ink)[«Я иду в отель.»] Короткая версия теперь целиком:]
#v(3pt)
#Lp("მე რუსლანი ვარ. მე რუსეთიდან ვარ.")
#Lp("თბილისში მივდივარ. მე სასტუმროში მივდივარ.")
#v(GAP)
#hint[Диалог у кассы. Прочитай по ролям.]
#v(4pt)
#Lp("— უკაცრავად, სალარო სად არის?")
#Lp("— სალარო სადგურშია. პირდაპირ, მერე მარჯვნივ.")
#Lp("— ბილეთი მინდა.")
#Lp("— გმადლობთ. — არაფრის.")
#v(GAP)
#hint[Ответь за себя.]
#v(4pt)
#Lp("— საიდან ხართ?")
#Lp("— ბარგი გაქვთ?")
#Lp("— სად მიდიხართ?")
#Lp("— ჩაი გინდათ?")
#v(GAP)
#hint[Скажи по-грузински.]
#v(4pt)
#block(below: LINEGAP, text(size: BODY, [1. Я хочу чаю.]))
#block(below: LINEGAP, text(size: BODY, [2. У меня есть билет.]))
#block(below: LINEGAP, text(size: BODY, [3. Где метро?]))
#v(2pt)
#tiny[Ответы: 1. ჩაი მინდა. 2. ბილეთი მაქვს. 3. სად არის მეტრო?]
#v(GAP)
#pagebreak(weak: true)
#sec("Grammatica")
#note[
#hint[Иметь и хотеть: три лица] \
#g("მაქვს") · #g("გაქვს") · #g("აქვს") — у меня · у тебя · у него есть \
#g("მინდა") · #g("გინდა") · #g("უნდა") — я · ты · он хочет \
#hint[Вежливое «вы»: #g("გაქვთ"), #g("გინდათ"). Отрицание: #g("არ") перед глаголом.]
]
#v(GAP)
#note[
#grid(columns: (1.5cm, 1fr), column-gutter: 8pt, align: horizon, image("figures/icon_on.svg", width: 1.5cm),
[#g("რუკა-ზე") · #g("ბაქან-ზე") · #g("მოედან-ზე") \
#hint[*-ზე* — «на поверхности» (как #g("რუკაზე") в главе 1). Помни: *-ში* — внутри (#g("მატარებელშია")), *-ზე* — сверху (#g("ბაქანზეა")).]])
]
#v(GAP)
#note[
#table(columns: (1fr, 1fr, 1fr), stroke: none, align: center, inset: 3pt,
  image("figures/icon_up.svg", height: 0.8cm), image("figures/icon_left.svg", height: 0.8cm), image("figures/icon_right.svg", height: 0.8cm),
  [#g("პირდაპირ")], [#g("მარცხნივ")], [#g("მარჯვნივ")])
#hint[Вопрос: #g("უკაცრავად, სად არის…?") Ответ: направление или место, #g("მერე") — «потом»: #g("პირდაპირ, მერე მარცხნივ"). С *-ა* на конце: #g("ლიფტი მარჯვნივაა").]
]
#v(GAP)
#note[
#g("მეტრო-სკენ") — в сторону метро · #g("მეტრო-თი") — на метро (способом) \
#hint[#g("მე მეტროსკენ მივდივარ.") = #g("მე მეტროთი მივდივარ.")  — «Иду к метро» / «еду на метро»: два варианта, оба понятны; по смыслу чаще #g("-სკენ") — когда спрашиваешь дорогу. #g("ზედა/ქვედა") и #g("ფანჯრიდან … ჩანს") — главы 1, живые синонимы.]
]
#pagebreak(weak: true)
#sec("Pensum")
#scene("sign_exit", 2.4cm, [
#Lp("ეს რა არის?")
])
#scene("sign_ticket", 2.4cm, [
#Lp("ეს რა არის?")
])
#scene("sign_metro", 2.4cm, [
#Lp("ეს რა არის?")
])
#Lp("სად არის გასასვლელი? სად არის მეტრო?")
#Lp("რუსლანი ბაქანზეა? მეტრო შორსაა?")
#Lp("ბარგი გაქვთ? ბილეთი გაქვთ? საიდან ხართ?")
#hint[Ответы: 1. ეს გასასვლელია. 2. ეს სალაროა. 3. ეს მეტროა. 4. გასასვლელი იქაა (по схеме: слева, затем к площади); метро — на площади справа. 5. დიახ. 6. ბარგი, ბილეთი — по вашей ситуации.]
#v(GAP)
#hint[Переведи на грузинский.]
#v(4pt)
#block(below: LINEGAP, text(size: BODY, [1. Где выход?]))
#block(below: LINEGAP, text(size: BODY, [2. У меня есть билет.]))
#block(below: LINEGAP, text(size: BODY, [3. Я хочу чаю.]))
#block(below: LINEGAP, text(size: BODY, [4. У тебя есть багаж?]))
#block(below: LINEGAP, text(size: BODY, [5. Метро близко.]))
#v(2pt)
#tiny[Ответы: 1. სად არის გასასვლელი? 2. ბილეთი მაქვს. 3. ჩაი მინდა. 4. ბარგი გაქვს? 5. მეტრო ახლოსაა.]
#v(GAP)
#hint[Вставь: მაქვს, გაქვს или აქვს.]
#v(4pt)
#Lp("1. მე ბილეთი ___.")
#Lp("2. შენ ბარგი ___?")
#Lp("3. მას პასპორტი ___.")
#v(2pt)
#tiny[Ответы: 1. მაქვს; 2. გაქვს; 3. აქვს.]
#v(GAP)
#pagebreak(weak: true)
#sec("Слова главы")
#grid(columns: (1fr,) * 4, column-gutter: 6pt, row-gutter: 14pt, [#text(size: GINL)[ყურადღება] #h(3pt) #text(size: TINY, fill: grey)[[χʼuɾädʁe̞bä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[внимание]], [#text(size: GINL)[ჩამოსვლა] #h(3pt) #text(size: TINY, fill: grey)[[t͡ʃʰämo̞sʷɫä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[прибытие]], [#text(size: GINL)[ბაქანი] #h(3pt) #text(size: TINY, fill: grey)[[b̥äkʰäni]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[перрон]], [#text(size: GINL)[ბარგი] #h(3pt) #text(size: TINY, fill: grey)[[b̥äɾɡi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[багаж]], [#text(size: GINL)[სადგური] #h(3pt) #text(size: TINY, fill: grey)[[sädɡuɾi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[вокзал]], [#text(size: GINL)[ცენტრალური] #h(3pt) #text(size: TINY, fill: grey)[[t͡sʰe̞ntʼɾäɫuɾi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[центральный]], [#text(size: GINL)[გასასვლელი] #h(3pt) #text(size: TINY, fill: grey)[[ɡ̊äsäsʷle̞li]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[выход]], [#text(size: GINL)[შესასვლელი] #h(3pt) #text(size: TINY, fill: grey)[[ʃe̞säsʷle̞li]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[вход]], [#text(size: GINL)[სალარო] #h(3pt) #text(size: TINY, fill: grey)[[säɫäɾo̞]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[касса]], [#text(size: GINL)[ინფორმაცია] #h(3pt) #text(size: TINY, fill: grey)[[inpʰo̞ɾmät͡sʰiä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[справка]], [#text(size: GINL)[თანამშრომელი] #h(3pt) #text(size: TINY, fill: grey)[[tʰänämʃɾo̞me̞li]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[сотрудник]], [#text(size: GINL)[უკაცრავად] #h(3pt) #text(size: TINY, fill: grey)[[ukʼät͡sʰɾävätʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[простите (чтобы обратиться)]], [#text(size: GINL)[პირდაპირ] #h(3pt) #text(size: TINY, fill: grey)[[pʼiɾdäpʼiɾ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[прямо]], [#text(size: GINL)[მერე] #h(3pt) #text(size: TINY, fill: grey)[[me̞ɾe̞]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[потом]], [#text(size: GINL)[მარცხნივ] #h(3pt) #text(size: TINY, fill: grey)[[mäɾt͡sʰχniv]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[налево]], [#text(size: GINL)[შორს] #h(3pt) #text(size: TINY, fill: grey)[[ʃo̞ɾs]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[далеко]], [#text(size: GINL)[არაფრის] #h(3pt) #text(size: TINY, fill: grey)[[äɾäpʰɾis]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[не за что]], [#text(size: GINL)[კიბე] #h(3pt) #text(size: TINY, fill: grey)[[kʼibe̞]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[лестница]], [#text(size: GINL)[ლიფტი] #h(3pt) #text(size: TINY, fill: grey)[[lipʰtʼi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[лифт]], [#text(size: GINL)[მარჯვნივ] #h(3pt) #text(size: TINY, fill: grey)[[mäɾd͡ʒʷniv]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[направо]], [#text(size: GINL)[სასტუმრო] #h(3pt) #text(size: TINY, fill: grey)[[sästʼumɾo̞]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[гостиница]], [#text(size: GINL)[ახლოს] #h(3pt) #text(size: TINY, fill: grey)[[äχɫo̞s]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[близко]], [#text(size: GINL)[სადგურის] #h(3pt) #text(size: TINY, fill: grey)[[sädɡuɾis]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[вокзала]], [#text(size: GINL)[მოედანი] #h(3pt) #text(size: TINY, fill: grey)[[mo̞e̞däni]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[площадь]], [#text(size: GINL)[მეტრო] #h(3pt) #text(size: TINY, fill: grey)[[me̞tʼɾo̞]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[метро]], [#text(size: GINL)[წითელი] #h(3pt) #text(size: TINY, fill: grey)[[t͡sʼitʰe̞li]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[красный]], [#text(size: GINL)[ხაზი] #h(3pt) #text(size: TINY, fill: grey)[[χäzi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[линия]], [#text(size: GINL)[მწვანე] #h(3pt) #text(size: TINY, fill: grey)[[mt͡sʼʷäne̞]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[зелёный]], [#text(size: GINL)[ჩემი] #h(3pt) #text(size: TINY, fill: grey)[[t͡ʃʰe̞mi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[мой]], [#text(size: GINL)[შენი] #h(3pt) #text(size: TINY, fill: grey)[[ʃe̞ni]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[твой]], [#text(size: GINL)[მისი] #h(3pt) #text(size: TINY, fill: grey)[[misi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[его, её]], [#text(size: GINL)[გაქვს] #h(3pt) #text(size: TINY, fill: grey)[[ɡ̊äkʰʷs]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[у тебя есть]], [#text(size: GINL)[გინდა] #h(3pt) #text(size: TINY, fill: grey)[[ɡ̊indä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[ты хочешь]], [#text(size: GINL)[მას] #h(3pt) #text(size: TINY, fill: grey)[[mäs]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[ему, ей]], [#text(size: GINL)[აქვს] #h(3pt) #text(size: TINY, fill: grey)[[äkʰʷs]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[у него есть]], [#text(size: GINL)[უნდა] #h(3pt) #text(size: TINY, fill: grey)[[undä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[он хочет]])

#dbg()
