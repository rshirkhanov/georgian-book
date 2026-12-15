#import "template.typ": *
#show: book
#chapter("2", "თავი 2 · მატარებელი და საზღვარი", "Глава 2 · Поезд и граница")
#sec("Lectio · ღამე")
#align(center, fig("strip0", wd: 100%))
#v(3pt)
#fig("platform_night")
#v(4pt)
#Lp("ღამეა. ბაქოა. ახალი მატარებელი ბაქოშია.")
#Lp("რუსლანი მატარებელშია. ეს ვაგონია.")
#v(GAP)
#v(GAP)
#info[Новый поезд Баку — Тбилиси по расписанию с 1 ноября 2026 года: отправление из Баку в 23:00, прибытие в Тбилиси в 08:41 (APA, report.az). Руслан родом из России, живёт в Баку; узнав про новый поезд, он едет в Тбилиси встретиться с девушкой.]
#scene("icon_wagon", 2.8cm, [
#Lp("ვაგონში კუპეა.")
])
#scene("icon_compartment", 2.8cm, [
#Lp("ეს კუპეა. კუპეში საწოლია.")
#Lp("კუპეში ფანჯარაა. კუპეში კარია.")
])
#align(center, fig("bunks", wd: 80%))
#v(4pt)
#Lp("ღამეა. საწოლი ზემოთაა. საწოლი ქვემოთაა.")
#Lp("ზედა ადგილი ზემოთაა. ქვედა ადგილი ქვემოთაა.")
#Lp("მგზავრი ზედა ადგილზეა. რუსლანი ქვედა ადგილზეა.")
#Lp("ზემოთ მგზავრია. ქვემოთ რუსლანია.")
#v(GAP)
#scene("icon_traveler", 2.2cm, [
#Lp("რუსლანი კუპეშია. რუსლანი მგზავრია.")
#Lp("მატარებელი ბაქოდან მიდის.")
])
#fig("window_night")
#v(4pt)
#Lp("ფანჯარაში ბაქოა. ფანჯარაში ზღვაა.")
#v(GAP)
#align(center, fig("ticket", wd: 7cm))
#v(3pt)
#scene("icon_ticket", 1.9cm, [
#Lp("ეს ბილეთია. ბილეთზე ბაქო → თბილისი.")
#Lp("ბილეთზე ვაგონია. ბილეთზე ადგილია.")
])
#pagebreak(weak: true)
#sec("Lectio · ციფრები")
#grid(columns: (1fr,) * 5, column-gutter: 6pt, row-gutter: 6pt, [#Lp("ერთი")#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[1]], [#Lp("ორი")#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[2]], [#Lp("სამი")#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[3]], [#Lp("ოთხი")#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[4]], [#Lp("ხუთი")#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[5]], [#Lp("ექვსი")#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[6]], [#Lp("შვიდი")#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[7]], [#Lp("რვა")#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[8]], [#Lp("ცხრა")#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[9]], [#Lp("ათი")#v(-4pt)#text(size: HINT, fill: rgb("#7a5a3a"))[10]])
#v(GAP)
#Lp("ბილეთზე ვაგონი ხუთია. ადგილი თორმეტია.")
#Lp("ვაგონი ორია? — არა, ვაგონი ხუთია.")
#v(GAP)
#scene("icon_conductor", 2.2cm, [
#Lp("ეს გამცილებელია. გამცილებელი კარშია.")
#Lp("= გამცილებელი კართანაა.")
#Lp("— გამარჯობა. ბილეთი, გთხოვთ. ბილეთი გაქვთ?")
])
#scene("icon_traveler", 2.2cm, [
#Lp("— გამარჯობა. დიახ, ბილეთი მაქვს.")
])
#scene("icon_tea", 1.9cm, [
#Lp("ეს ჩაია. — ჩაი გინდათ?")
#Lp("— დიახ, ჩაი მინდა.")
#Lp("— ჩაი, ინებეთ.")
#Lp("— გმადლობთ.")
])
#v(GAP)
#info[Вежливость: на #g("გმადლობთ") («спасибо») отвечают #g("არაფრის") («не за что»). #g("ინებეთ") говорят, когда протягивают что-то человеку: «возьмите, пожалуйста». Источники: Wikivoyage, Викисловарь.]
#pagebreak(weak: true)
#sec("Lectio · საზღვარი")
#align(center, fig("strip1", wd: 100%))
#v(3pt)
#align(center, fig("sign_border", wd: 8.2cm))
#v(4pt)
#scene("icon_border", 2.4cm, [
#Lp("ეს საზღვარია. აქ აზერბაიჯანია.")
#Lp("იქ საქართველოა.")
])
#fig("map_route")
#v(4pt)
#Lp("მატარებელი ბაქოდან თბილისში მიდის. საზღვარი აქ არის.")
#Lp("აზერბაიჯანი ქვეყანაა. საქართველო ქვეყანაა.")
#Lp("აქ ბაქოა. იქ გარდაბანია. იქ თბილისია.")
#v(GAP)
#scene("icon_guard", 2.2cm, [
#Lp("ღამეა. საზღვარია. ეს მესაზღვრეა.")
#Lp("მესაზღვრე კარშია. მგზავრი კუპეშია.")
#Lp("— გამარჯობა. პასპორტი, გთხოვთ.")
#Lp("— პასპორტი გაქვთ?")
])
#scene("icon_passport", 1.9cm, [
#Lp("ეს პასპორტია. — დიახ, პასპორტი მაქვს.")
])
#scene("icon_from", 2.2cm, [
#Lp("— საიდან ხართ?")
#Lp("— მე რუსეთიდან ვარ.")
#Lp("— სად მიდიხართ?")
#Lp("— თბილისში მივდივარ.")
])
#scene("icon_stamp", 2cm, [
#Lp("ეს ბეჭედია. პასპორტში ბეჭედია.")
#Lp("ბილეთზე ბეჭედი არ არის.")
#Lp("მესაზღვრე: — ინებეთ.")
#Lp("— გმადლობთ.")
])
#hint[Да или нет?]
#v(4pt)
#Lp("1. საზღვარი ბაქოშია?")
#Lp("2. მესაზღვრე კარშია?")
#Lp("3. პასპორტი მაქვს?")
#Lp("4. ბეჭედი პასპორტშია?")
#v(2pt)
#tiny[Ответы: 1. არა; 2. დიახ; 3. დიახ; 4. დიახ.]
#v(GAP)
#Lp("— ბეჭედი გაქვთ?")
#Lp("— დიახ, პასპორტში ბეჭედი მაქვს.")
#Lp("— გმადლობთ. — არაფრის.")
#v(GAP)
#pagebreak(weak: true)
#sec("Lectio · დილა")
#align(center, fig("window_morning", wd: 76%))
#v(4pt)
#Lp("დილაა. მატარებელი საქართველოშია.")
#Lp("ფანჯარაში ზღვა არ არის. ფანჯარაში მთაა. ფანჯარაში მდინარეა.")
#Lp("= ფანჯრიდან ზღვა არ ჩანს. ფანჯრიდან მთა ჩანს. ფანჯრიდან მდინარე ჩანს.")
#v(GAP)
#scene("icon_tea", 1.9cm, [
#Lp("დილაა. გამცილებელი: — ჩაი გინდათ?")
#Lp("— დიახ, ჩაი მინდა.")
])
#scene("icon_conductor", 2.2cm, [
#Lp("გამცილებელი: — საიდან ხართ? სად მიდიხართ?")
#Lp("— მე რუსეთიდან ვარ. თბილისში მივდივარ.")
])
#pagebreak(weak: true)
#sec("Lectio · გარდაბანი")
#align(center, fig("strip2", wd: 100%))
#v(3pt)
#scene("mini_gardabani", 2.8cm, [
#Lp("ახალი მატარებელი გარდაბანშია.")
#Lp("გარდაბანი ქალაქია. გარდაბანი საქართველოშია.")
#Lp("გარდაბანი თბილისში არ არის.")
])
#Lp("მატარებელი თბილისში მიდის.")
#v(GAP)
#info[Гардабани — город в Грузии, примерно в 34 км к юго-востоку от Тбилиси (Википедия). В задании он указан как остановка нового поезда перед Тбилиси; в расписании это не подтверждено — см. review-needed.md.]
#hint[Да или нет?]
#v(4pt)
#Lp("1. გარდაბანი ქალაქია?")
#Lp("2. გარდაბანი თბილისშია?")
#Lp("3. მატარებელი გარდაბანშია?")
#Lp("4. გარდაბანი საქართველოშია?")
#Lp("5. გარდაბანი აზერბაიჯანშია?")
#Lp("6. მესაზღვრე გარდაბანშია?")
#v(2pt)
#tiny[Ответы: 1. დიახ; 2. არა; 3. დიახ; 4. დიახ; 5. არა; 6. არა.]
#v(GAP)
#pagebreak(weak: true)
#sec("Lectio · თბილისი")
#align(center, fig("strip3", wd: 100%))
#v(3pt)
#scene("mini_tbilisi", 2.8cm, [
#Lp("დილაა. ეს თბილისია. ახალი მატარებელი თბილისშია.")
#Lp("რუსლანი თბილისშია. მე თბილისში ვარ.")
])
#v(GAP)
#info[Тбилиси — столица Грузии. Название связывают со словом #g("თბილი") — «тёплый» (тёплые серные источники). Данные: Википедия.]
#hint[Да или нет?]
#v(4pt)
#Lp("1. თბილისი ქალაქია?")
#Lp("2. თბილისი საქართველოშია?")
#Lp("3. მე ბაქოში ვარ?")
#v(2pt)
#tiny[Ответы: 1. დიახ; 2. დიახ; 3. არა (мы в Тбилиси: მე თბილისში ვარ).]
#v(GAP)
#hint[Где мы? Скажи по-грузински.]
#v(4pt)
#block(below: LINEGAP, text(size: BODY, [1. Руслан в Тбилиси.]))
#block(below: LINEGAP, text(size: BODY, [2. Поезд в Тбилиси.]))
#block(below: LINEGAP, text(size: BODY, [3. Тбилиси — город.]))
#v(2pt)
#tiny[Ответы: 1. რუსლანი თბილისშია. 2. მატარებელი თბილისშია. 3. თბილისი ქალაქია.]
#v(GAP)
#pagebreak(weak: true)
#sec("ქალაქი · Город")
#text(size: NOTE)[Гардабани — первая остановка поезда в Грузии, следующая — Тбилиси (расписание из задания; сверить с сайтом грузинской железной дороги — см. review-needed.md). На границе поезд стоит около часа с каждой стороны: паспортный и таможенный контроль.]
#v(GAP)
#hint[Маршрут по этапам: где — откуда — куда.]
#v(4pt)
#Lp("1. ბაქო → მატარებელი ბაქოდან მიდის.")
#Lp("2. საზღვარი → მატარებელი საზღვარზეა.")
#Lp("3. გარდაბანი → მატარებელი გარდაბანშია.")
#Lp("4. თბილისი → მატარებელი თბილისშია.")
#v(GAP)
#hint[Вопросы по маршруту.]
#v(4pt)
#Lp("მატარებელი სად მიდის?")
#Lp("გარდაბანი თბილისშია? — არა.")
#Lp("საზღვარი ბაქოშია? — არა.")
#tiny[Ответы: в Тбилиси; нет, Гардабани не в Тбилиси; нет, граница не в Баку.]
#v(GAP)
#hint[Рассказ о ночи и утре. Прочитай и ответь на вопросы.]
#v(4pt)
#Lp("ღამეა. მე მატარებელში ვარ. მე კუპეში ვარ.")
#Lp("მატარებელი ბაქოდან მიდის. საზღვარზე მესაზღვრეა.")
#Lp("დილაა. მატარებელი გარდაბანშია. მერე თბილისშია.")
#v(GAP)
#hint[Расставь этапы пути по порядку (1–4): გარდაბანი, ბაქო, თბილისი, საზღვარი.]
#v(4pt)
#Lp("1. გარდაბანი")
#Lp("2. ბაქო")
#Lp("3. თბილისი")
#Lp("4. საზღვარი")
#v(2pt)
#tiny[Ответы: ბაქო 1, საზღვარი 2, გარდაბანი 3, თბილისი 4.]
#v(GAP)
#pagebreak(weak: true)
#sec("Что ты услышишь")
#hint[Фразы, которые говорят вокруг тебя. Читай слева, проверяй справа.]
#v(4pt)
#grid(columns: (1fr, 1fr), row-gutter: 9pt, column-gutter: 8pt, align: horizon, [#Lp("პასპორტი, გთხოვთ.")], [#hint[Паспорт, пожалуйста.]], [#Lp("ბილეთი, გთხოვთ.")], [#hint[Билет, пожалуйста.]], [#Lp("ბილეთი გაქვთ?")], [#hint[У вас есть билет?]], [#Lp("საიდან ხართ?")], [#hint[Откуда вы?]], [#Lp("სად მიდიხართ?")], [#hint[Куда едете?]], [#Lp("ჩაი გინდათ?")], [#hint[Хотите чаю?]], [#Lp("გმადლობთ. — არაფრის.")], [#hint[Спасибо. — Не за что.]])
#v(GAP)
#hint[Кто это говорит? Назови: გამცილებელი, მესაზღვრე или რუსლანი.]
#v(4pt)
#hint[Кто говорит?]
#v(4pt)
#Lp("1. პასპორტი, გთხოვთ.")
#Lp("2. ბილეთი, გთხოვთ.")
#Lp("3. ჩაი გინდათ?")
#Lp("4. ჩაი მინდა.")
#Lp("5. თბილისში მივდივარ.")
#Lp("6. საიდან ხართ?")
#v(2pt)
#tiny[Ответы: 1. მესაზღვრე; 2. გამცილებელი; 3. გამცილებელი; 4. რუსლანი; 5. რუსლანი; 6. მესაზღვრე (или გამცილებელი).]
#v(GAP)
#hint[Что ответить Руслану? Ответь за него.]
#v(4pt)
#Lp("1. საიდან ხართ?")
#Lp("2. სად მიდიხართ?")
#Lp("3. ჩაი გინდათ?")
#v(2pt)
#tiny[Ответы: 1. მე რუსეთიდან ვარ. 2. თბილისში მივდივარ. 3. დიახ, ჩაი მინდა.]
#v(GAP)
#pagebreak(weak: true)
#sec("Что сказать")
#scene("icon_traveler", 2.2cm, [
#Lp("მე რუსლანი ვარ.")
#Lp("მე რუსეთიდან ვარ.")
#Lp("თბილისში მივდივარ.")
])
#hint[Рассказ о себе, версия на 3 предложения — три строки выше.]
#v(4pt)
#Lp("გამარჯობა. ბილეთი მაქვს. პასპორტი მაქვს.")
#Lp("ჩაი მინდა. გმადლობთ.")
#v(GAP)
#hint[Диалог на границе: прочитай по ролям.]
#v(4pt)
#Lp("— გამარჯობა. პასპორტი, გთხოვთ.")
#Lp("— ინებეთ.")
#Lp("— ბილეთი გაქვთ?")
#Lp("— დიახ, ბილეთი მაქვს.")
#Lp("— საიდან ხართ?")
#Lp("— მე რუსეთიდან ვარ.")
#Lp("— სად მიდიხართ?")
#Lp("— თბილისში მივდივარ.")
#Lp("— გმადლობთ. — არაფრის.")
#v(GAP)
#hint[Замени предмет: *ბილეთი* → *პასპორტი* → *ჩაი*.]
#v(4pt)
#Lp("პასპორტი მაქვს. ბილეთი მაქვს. ჩაი მინდა. ბეჭედი მაქვს?")
#hint[Ответь за себя.]
#v(4pt)
#Lp("1. ბილეთი გაქვთ?")
#Lp("2. ჩაი გინდათ?")
#v(2pt)
#tiny[Ответы: 1. დიახ, ბილეთი მაქვს. 2. დიახ, ჩაი მინდა.]
#v(GAP)
#pagebreak(weak: true)
#sec("Grammatica")
#note[
#hint[Где? — Откуда? — Куда?] \
#g("ბაქოშია") · #g("ბაქოდან") · #g("ბაქოში მიდის") \
#g("თბილისშია") · #g("თბილისიდან") · #g("თბილისში მიდის") \
#g("საქართველოშია") · #g("საქართველოდან") · #g("საქართველოში მიდის") \
#hint[После *-ში* глагол движения (#g("მიდის")) значит «в» (куда), без него — «находится в». *-დან* — всегда «из».]
]
#v(GAP)
#note[
#grid(columns: (1.5cm, 1fr), column-gutter: 8pt, align: horizon, image("figures/icon_from.svg", width: 1.5cm),
[#g("რუსეთი-დან") · #g("ბაქო-დან") \ #g("თბილის-ში") · #g("გარდაბან-ში") \
#hint[*-დან* — «из точки», *-ში* — «внутри». Вместе: #g("ბაქოდან თბილისში").]])
]
#v(GAP)
#note[
#g("ზედა") / #g("ქვედა") ადგილი = #g("ზემოთაა") / #g("ქვემოთაა") \
#g("ფანჯარაში მთაა") = #g("ფანჯრიდან მთა ჩანს") \
#g("კარშია") = #g("კართანაა") \
#hint[Знак *=* — «то же самое, но так говорят чаще или точнее». *-თან* — «у, возле»; *ჩანს* — «виден».]
]
#v(GAP)
#note[
#table(columns: (1fr, auto, 1fr), stroke: none, align: (right, center, left), inset: 3pt,
  [#g("ბილეთი გაქვთ?")], [↔], [#g("ბილეთი მაქვს.")],
  [#g("ჩაი გინდათ?")], [↔], [#g("ჩაი მინდა.")],
  [#g("საიდან ხართ?")], [↔], [#g("მე რუსეთიდან ვარ.")],
  [#g("სად მიდიხართ?")], [↔], [#g("თბილისში მივდივარ.")])
#hint[Вопрос к «вам» (#g("გ-…-თ"), #g("-ხართ")) — ответ от «меня» (#g("მ-"), #g("ვარ")). *არ* стоит перед глаголом: #g("არ არის"), #g("არ ვარ").]
]
#pagebreak(weak: true)
#sec("Pensum")
#scene("icon_passport", 1.6cm, [
#Lp("ეს რა არის?")
])
#scene("icon_stamp", 1.6cm, [
#Lp("ეს რა არის?")
])
#scene("icon_tea", 1.6cm, [
#Lp("ეს რა არის?")
])
#text(size: BODY)[
 4. #g("მატარებელი ბაქოდან სად მიდის?") \
 5. #g("გარდაბანი თბილისშია?") \
 6. #g("ბილეთი გაქვთ?") — #g("საიდან ხართ?") — #g("სად მიდიხართ?") #hint[(ответь за Руслана)] \
 #tiny[Ответы: 1. ეს პასპორტია. 2. ეს ბეჭედია. 3. ეს ჩაია. 4. ბაქოდან თბილისში. 5. არა, გარდაბანი თბილისში არ არის. 6. დიახ, ბილეთი მაქვს. — მე რუსეთიდან ვარ. — თბილისში მივდივარ.]
]
#v(GAP)
#hint[Да или нет? Ответь и поправь ложное.]
#v(4pt)
#Lp("1. რუსლანი მატარებელშია?")
#Lp("2. გარდაბანი ბაქოშია?")
#v(2pt)
#tiny[Ответы: 1. დიახ; 2. არა (საქართველოშია).]
#v(GAP)
#hint[Вставь -დან или -ში.]
#v(4pt)
#Lp("1. მატარებელი ბაქო___ მიდის.")
#Lp("2. მე რუსეთი___ ვარ.")
#v(2pt)
#tiny[Ответы: 1. ბაქოდან; 2. რუსეთიდან.]
#v(GAP)
#pagebreak(weak: true)
#sec("Слова главы")
#grid(columns: (1fr,) * 4, column-gutter: 6pt, row-gutter: 14pt, [#text(size: GINL)[ღამე] #h(3pt) #text(size: TINY, fill: grey)[[ʁäme̞]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[ночь]], [#text(size: GINL)[ახალი] #h(3pt) #text(size: TINY, fill: grey)[[äχäli]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[новый]], [#text(size: GINL)[ვაგონი] #h(3pt) #text(size: TINY, fill: grey)[[väɡo̞ni]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[вагон]], [#text(size: GINL)[კუპე] #h(3pt) #text(size: TINY, fill: grey)[[kʼupʼe̞]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[купе]], [#text(size: GINL)[საწოლი] #h(3pt) #text(size: TINY, fill: grey)[[sät͡sʼo̞li]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[койка]], [#text(size: GINL)[ფანჯარა] #h(3pt) #text(size: TINY, fill: grey)[[pʰänd͡ʒäɾä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[окно]], [#text(size: GINL)[კარი] #h(3pt) #text(size: TINY, fill: grey)[[kʼäɾi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[дверь]], [#text(size: GINL)[ზემოთ] #h(3pt) #text(size: TINY, fill: grey)[[ze̞mo̞tʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[наверху]], [#text(size: GINL)[ქვემოთ] #h(3pt) #text(size: TINY, fill: grey)[[kʰʷe̞mo̞tʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[внизу]], [#text(size: GINL)[ზედა] #h(3pt) #text(size: TINY, fill: grey)[[ze̞dä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[верхний]], [#text(size: GINL)[ადგილი] #h(3pt) #text(size: TINY, fill: grey)[[ädɡili]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[место]], [#text(size: GINL)[ქვედა] #h(3pt) #text(size: TINY, fill: grey)[[kʰʷe̞dä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[нижний]], [#text(size: GINL)[მგზავრი] #h(3pt) #text(size: TINY, fill: grey)[[mɡzävɾi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[пассажир]], [#text(size: GINL)[ბილეთი] #h(3pt) #text(size: TINY, fill: grey)[[b̥ile̞tʰi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[билет]], [#text(size: GINL)[გამცილებელი] #h(3pt) #text(size: TINY, fill: grey)[[ɡ̊ämt͡sʰile̞be̞li]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[проводник]], [#text(size: GINL)[გამარჯობა] #h(3pt) #text(size: TINY, fill: grey)[[ɡ̊ämäɾd͡ʒo̞bä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[здравствуйте]], [#text(size: GINL)[გთხოვთ] #h(3pt) #text(size: TINY, fill: grey)[[ɡ̊tʰχo̞ftʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[прошу вас]], [#text(size: GINL)[გაქვთ] #h(3pt) #text(size: TINY, fill: grey)[[ɡ̊äkʰʷtʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[у вас есть]], [#text(size: GINL)[მაქვს] #h(3pt) #text(size: TINY, fill: grey)[[mäkʰʷs]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[у меня есть]], [#text(size: GINL)[ჩაი] #h(3pt) #text(size: TINY, fill: grey)[[t͡ʃʰäi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[чай]], [#text(size: GINL)[გინდათ] #h(3pt) #text(size: TINY, fill: grey)[[ɡ̊indätʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[хотите]], [#text(size: GINL)[მინდა] #h(3pt) #text(size: TINY, fill: grey)[[mindä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[хочу]], [#text(size: GINL)[ინებეთ] #h(3pt) #text(size: TINY, fill: grey)[[ine̞be̞tʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[пожалуйста (держите)]], [#text(size: GINL)[გმადლობთ] #h(3pt) #text(size: TINY, fill: grey)[[ɡ̊mädɫo̞btʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[спасибо]], [#text(size: GINL)[საზღვარი] #h(3pt) #text(size: TINY, fill: grey)[[säzʁʷäɾi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[граница]], [#text(size: GINL)[აქ] #h(3pt) #text(size: TINY, fill: grey)[[äkʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[здесь]], [#text(size: GINL)[იქ] #h(3pt) #text(size: TINY, fill: grey)[[ikʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[там]], [#text(size: GINL)[მესაზღვრე] #h(3pt) #text(size: TINY, fill: grey)[[me̞säzʁʷɾe̞]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[пограничник]], [#text(size: GINL)[პასპორტი] #h(3pt) #text(size: TINY, fill: grey)[[pʼäspʼo̞ɾtʼi]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[паспорт]], [#text(size: GINL)[საიდან] #h(3pt) #text(size: TINY, fill: grey)[[säidän]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[откуда]], [#text(size: GINL)[მიდიხართ] #h(3pt) #text(size: TINY, fill: grey)[[midiχäɾtʰ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[(вы) едете]], [#text(size: GINL)[მივდივარ] #h(3pt) #text(size: TINY, fill: grey)[[mivdiväɾ]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[(я) еду]], [#text(size: GINL)[ბეჭედი] #h(3pt) #text(size: TINY, fill: grey)[[b̥e̞t͡ʃʼe̞di]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[штамп]], [#text(size: GINL)[დილა] #h(3pt) #text(size: TINY, fill: grey)[[d̥iɫä]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[утро]], [#text(size: GINL)[ჩანს] #h(3pt) #text(size: TINY, fill: grey)[[t͡ʃʰäns]] \ #text(size: HINT, fill: rgb("#7a5a3a"))[виден]])

#dbg()
