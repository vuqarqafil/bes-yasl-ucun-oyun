N="bir iki üç dörd beş altı yeddi səkkiz doqquz on".split()
cap=lambda s:("İ" if s[0]=="i" else s[0].upper())+s[1:]
AN={"cow":("inək","inəyə","ot","İnəkdir"),"sheep":("qoyun","qoyuna","kələm","Qoyundur"),"chicken":("toyuq","toyuğa","qarğıdalı","Toyuqdur"),"duck":("ördək","ördəyə","noxud","Ördəkdir"),
"rabbit":("dovşan","dovşana","kök","Dovşandır"),"dog":("küçük","küçüyə","sümük","Küçükdür"),"cat":("pişik","pişiyə","balıq","Pişikdir"),"horse":("at","ata","alma","Atdır")}
P={"hello":"Salam, Ravin! Fermana xoş gəldin!","tap":"Hara getmək istəyirsən, ora toxun!"}
for i,n in enumerate(N,1):
    if i>2:P[f"eggs_{i}"]=f"Ravin, {n} dənə yumurta yığ!"
for k,(a,d,f,x) in AN.items():P["ask_"+k]=f"{cap(a)} acıb. {cap(d)} nə verək?";P["yes_"+k]=f"Afərin, Ravin! {cap(a)} {f} yeyir!";P["name_"+k]=f"Bu, {x[0].replace('İ','i').lower()+x[1:]}!"
P["name_lamb"]="Bu, balaca quzudur!"
for k,x in dict(grass="otdur",cabbage="kələmdir",corn="qarğıdalıdır",carrot="kökdür",bone="sümükdür",fish="balıqdır",shoe="ayaqqabıdır",ball="topdur",ice="dondurmadır").items():P["no_"+k]=f"Yox, bu {x}! Bir də yoxla!"
P|={"plant_carrot":"Gəl, kök əkək!","plant_tomato":"Gəl, pomidor əkək!","plant_corn":"Gəl, qarğıdalı əkək!","plant_pumpkin":"Gəl, balqabaq əkək!","water":"İndi isə sulayaq!","harvest":"Bax, böyüdülər! Gəl, yığaq!",
"wash":"Küçük palçığa bulaşıb! Gəl, onu çimdirək!","wash2":"Barmağınla küçüyü yu!","washed":"Küçük tərtəmiz oldu! Afərin, Ravin!","hide":"Quzu gizlənib! Gəl, onu tapaq!","found":"Quzunu tapdın! Afərin, Ravin!","drive":"Ravin, gəl traktora minək!","drive2":"Yoldakı bütün ulduzları yığ!",
"bal_red":"Qırmızı şarları partlat!","bal_yellow":"Sarı şarları partlat!","bal_green":"Yaşıl şarları partlat!","bal_blue":"Mavi şarları partlat!","bal_orange":"Narıncı şarları partlat!","bal_purple":"Bənövşəyi şarları partlat!",
"night":"Gecə oldu. Gəl, heyvanları yatızdıraq!","sleep":"Gecəniz xeyrə qalsın. Şirin yuxular!","morning":"Sabahın xeyir, Ravin!","rain":"Bax, yağış yağır!","rainbow":"Bax, göy qurşağı çıxdı!",
"gift":"Ravin, sən hədiyyə qazandın! Qutunu aç!","u_cat":"Fermaya yeni dost gəldi. Pişik!","u_horse":"Fermaya yeni dost gəldi. At!","u_hat":"Sənin yeni papağın var!","u_tractor":"Traktorun rəngi dəyişdi!","u_ducks":"Ördəyin balaları gəldi!","u_fire":"Bax, nə gözəl atəşfəşanlıqdır!",
"p1":"Afərin, Ravin!","p2":"Çox yaxşı!","p3":"Əla oldu, Ravin!","p4":"Sən əsl fermersən!","p5":"Sən çox ağıllısan, Ravin!","p6":"Bravo, Ravin!"}

# ---------- 2-ci versiya
AN2={"goat":("keçi","keçiyə","yarpaq","keçidir"),"calf":("buzov","buzova","süd","buzovdur"),"donkey":("uzunqulaq","uzunqulağa","kök","uzunqulaqdır"),"camel":("dəvə","dəvəyə","ot","dəvədir"),"goose":("qaz","qaza","qarğıdalı","qazdır"),
"turkey":("hinduşka","hinduşkaya","buğda","hinduşkadır"),"rooster":("xoruz","xoruza","buğda","xoruzdur"),"buffalo":("camış","camışa","ot","camışdır"),"peacock":("tovuz quşu","tovuz quşuna","buğda","tovuz quşudur"),"hedgehog":("kirpi","kirpiyə","göbələk","kirpidir"),
"squirrel":("sincab","sincaba","şabalıd","sincabdır"),"fox":("tülkü","tülküyə","balıq","tülküdür"),"bear":("ayı","ayıya","bal","ayıdır"),"turtle":("tısbağa","tısbağaya","kələm","tısbağadır")}
for k,(a,d,f,x) in AN2.items():P["ask_"+k]=f"{cap(a)} acıb. {cap(d)} nə verək?";P["yes_"+k]=f"Afərin, Ravin! {cap(a)} {f} {'içir' if f=='süd' else 'yeyir'}!";P["name_"+k]=f"Bu, {x}!"
P|={"name_foal":"Bu, balaca atdır. Dayça!","name_kid":"Bu, keçinin balasıdır. Çəpiş!","name_chick":"Bu, cücədir!","name_frog":"Bu, qurbağadır!",
"p2":"Çox yaxşı!","p5":"Sən çox ağıllısan, Ravin!","p7":"Əhsən, Ravin!","p8":"Halal olsun!",
"milk":"Gəl, inəyi sağaq!","milk2":"İnəyin altına toxun, süd gəlsin!","milk3":"Vedrə doldu! Afərin, Ravin!","dairy_cheese":"Gəl, süddən pendir düzəldək!","dairy_butter":"Gəl, süddən kərə yağı düzəldək!","dairy_yogurt":"Gəl, süddən qatıq düzəldək!","dairy_ice":"Gəl, süddən dondurma düzəldək!","stir":"Barmağınla südü qarışdır!",
"made_cheese":"Pendir hazırdır!","made_butter":"Kərə yağı hazırdır!","made_yogurt":"Qatıq hazırdır!","made_ice":"Dondurma hazırdır!","shear":"Gəl, qoyunu qırxaq!","shear2":"Barmağınla qoyunun yununu qırx!","shear3":"Qoyun yüngülləşdi! Afərin, Ravin!",
"apples":"Gəl, alma yığaq!","fish":"Gəl, balıq tutaq!","fish2":"Balıq gələndə, ona toxun!","chicks":"Cücələr azıb! Onları anasının yanına apar!","chicks2":"Cücələr analarını tapdı!","honey":"Gəl, arıların balını yığaq!","fence":"Çəpər sınıb! Gəl, onu düzəldək!",
"wood":"Atana odun yığaq!","hay":"Traktorla ot bağlarını yığaq!","home":"Anan səni gözləyir. Gəl, evə gedək!","forest":"Gəl, meşədəki dostlarımızı tapaq!","eat":"Gəl, yemək yeyək!","bed":"Çarpayıya toxun, bir az dincələk!","mom1":"Ravin, xoş gəldin, mənim balam!","mom2":"Sağ ol, Ravin! Sən mənim köməkçimsən!","mom3":"Nuş olsun, balam!","dad1":"Salam, oğlum! Necəsən?","dad2":"Sağ ol, oğlum! Sən əsl fermersən!",
"club":"Oyun klubuna xoş gəldin!","club2":"Hansı oyunu oynayaq?","go_club":"Gəl, oyun klubuna gedək!","q_sound":"Bu, kimin səsidir?","q_mem":"Eyni şəkilləri tap!","q_shadow":"Bu, kimin kölgəsidir?","q_count":"Say görək, neçə dənədir?","q_trace":"Bu hərfi barmağınla yaz!","q_letters":"Hərflərə toxun və qulaq as!","q_nums":"Rəqəmlərə toxun və qulaq as!","exit":"Oyundan çıxmaq istəyirsən?","bye":"Sağ ol, Ravin! Yenə gəl!","retry":"Bir də yoxla!","right":"Düzdür!"}
LET=[("A","A","alma","red-apple"),("B","Be","balıq","fish"),("C","Ce","cücə","baby-chick"),("Ç","Çe","çətir","umbrella"),("D","De","dəvə","camel"),("E","E","ev","house"),("Ə","Ə","əl","raised-hand"),("F","Fe","fil","elephant"),("G","Ge","gül","rose"),("Ğ","Ğe","dağ","snow-capped-mountain"),("H","He","hədiyyə","wrapped-gift"),
("X","Xe","xoruz","rooster"),("I","I","ışıq","light-bulb"),("İ","İ","inək","cow-face"),("J","Je","jaket","coat"),("K","Ke","kəpənək","butterfly"),("Q","Qe","qarpız","watermelon"),("L","Le","limon","lemon"),("M","Me","maşın","automobile"),("N","Ne","nərdivan","ladder"),("O","O","oyuncaq","teddy-bear"),("Ö","Ö","ördək","duck"),("P","Pe","pişik","cat-face"),
("R","Re","raket","rocket"),("S","Se","saat","alarm-clock"),("Ş","Şe","şar","balloon"),("T","Te","top","soccer-ball"),("U","U","ulduz","star"),("Ü","Ü","üzüm","grapes"),("V","Ve","velosiped","bicycle"),("Y","Ye","yumurta","egg"),("Z","Ze","zürafə","giraffe")]
for i,(c,n,wd,_) in enumerate(LET):
    P[f"hf_{i}"]=f"{n} hərfi. {cap(wd)}!"
    if c!="Ğ":P[f"hq_{i}"]=f"{cap(wd)} hansı hərflə başlayır?"
P["hf_9"]="Ğe hərfi. Dağ sözündə!"

for i,w in enumerate('On bir,On iki,On üç,On dörd,On beş,On altı,On yeddi,On səkkiz,On doqquz,İyirmi'.split(','),11):P[f'n{i}']=w+'!'  # 'n20'

for i in(2,14,16,25,27):P[f'hf_{i}']=f'Bu, {LET[i][1]} hərfidir. {LET[i][2][0].upper()+LET[i][2][1:]}!'
# 2.1: at sürmək, cücə böyütmək, dincəlmək
P.update({
"ride":"Gəl, at minək! Atın üstünə toxun!","ride2":"Atla çap, ulduzları yığ!","ride3":"Afərin, Ravin! Sən yaxşı at sürürsən!",
"nest":"Yuvada yumurta var! Gəl, baxaq!","nest2":"Yumurtaya toxun! İçində cücə var!","hatch":"Bax, yumurtadan cücə çıxdı!",
"baby":"Sənin cücən acıb. Ona buğda ver!","grow1":"Bax, sənin cücən böyüyür!","grow2":"Bax, sənin cücən böyüdü! İndi o, toyuqdur!","grow3":"Bax, sənin cücən böyüdü! İndi o, xoruzdur!","full":"Sənin cücən toxdur. Sabah yenə gəl!",
"soon":"Ravin, az qaldı! Sonra dincələcəyik!","rest":"Ravin, indi dincələk! Sonra yenə oynayarıq!"})
for i in(1,3,4,6,11,12,22,23,24,26,28,31):P[f'hf_{i}']=f'Bu, {LET[i][1]} hərfidir. {LET[i][2][0].upper()+LET[i][2][1:]}!'
P.update({"p7":"Yaşa, Ravin!","shear":"Gəl, qoyunun yununu qırxaq!","q_nums":"Rəqəmlərə toxun!","hay":"Traktorla ot yığaq!"})
# 2.2: bütün cümlələri valideyn oxuyub; son mətnlər siyahi.json-dadır
import json as _j,os as _o
_f=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'siyahi.json')
if _o.path.exists(_f):P.update({v[1]:v[2] for v in _j.load(open(_f)).values()})
# 3.0: fəsillər, bazar, klubda yeni oyunlar, geyimlər, dostlar
SYL={"alma":"al-ma","balıq":"ba-lıq","cücə":"cü-cə","çətir":"çə-tir","dəvə":"də-və","inək":"i-nək","limon":"li-mon","maşın":"ma-şın","ördək":"ör-dək","pişik":"pi-şik","xoruz":"xo-ruz","qarpız":"qar-pız","ulduz":"ul-duz","kəpənək":"kə-pə-nək","zürafə":"zü-ra-fə","yumurta":"yu-mur-ta"}
P3={"spring":"Yaz gəldi! Bax, çiçəklər açıldı!","summer":"Yay gəldi! Günəş parlayır!","autumn":"Payız gəldi! Yarpaqlar saraldı!","winter":"Qış gəldi! Bax, qar yağır!",
"flowers":"Gəl, anana çiçək yığaq!","flowers2":"İndi çiçəkləri anana apar!","flowers3":"Sağ ol, balam! Nə gözəl çiçəklərdir!","melon":"Gəl, qarpız yığaq!","leaves":"Gəl, yarpaqların üstünə tullanaq!",
"snowman":"Gəl, qar adamı düzəldək! Qar topuna toxun!","snow3":"İndi ona burun və papaq qoyaq!","snow4":"Qar adamı hazırdır! Afərin, Ravin!",
"market":"Gəl, bazara gedək!","market0":"Bazara xoş gəldin!","buy_egg":"Mənə yumurta ver!","buy_milk":"Mənə süd ver!","buy_carrot":"Mənə kök ver!","buy_tomato":"Mənə pomidor ver!","buy_corn":"Mənə qarğıdalı ver!","buy_pumpkin":"Mənə balqabaq ver!","buy_apple":"Mənə alma ver!","buy_honey":"Mənə bal ver!","buy_fish":"Mənə balıq ver!",
"buy_no":"Yox, mən bunu istəmirəm! Bir də yoxla!","buy_ok":"Çox sağ ol! Bu da sənin pulun!","market2":"Hamısını satdın! Afərin, Ravin!","market3":"Səbətimiz boşdur! Gəl, məhsul yığaq!","shop":"Gəl, fermaya nəsə alaq!","shop_no":"Pulun çatmır! Bir az da sat!","shop_ok":"Bax, fermamız nə gözəl oldu!",
"q_syl":"Hecalardan söz düzəlt!","q_name":"Gəl, öz adını yazaq!","name_ok":"Bu, sənin adındır. Ravin!","q_add":"Gəl, toplayaq!","plus":"Üstəgəl!","equal":"Neçə edir?","q_color":"Şəkli rənglə!","color_ok":"Nə gözəl rənglədin!","q_puz":"Şəkli düzəlt!",
"c_red":"Qırmızı!","c_yellow":"Sarı!","c_green":"Yaşıl!","c_blue":"Mavi!","c_orange":"Narıncı!","c_purple":"Bənövşəyi!","c_pink":"Çəhrayı!","c_brown":"Qəhvəyi!",
"dress":"Nə geyinmək istəyirsən?","dress_new":"Sənin yeni paltarın var!","dress_no":"Bunun üçün daha çox ulduz yığ!","o_farm":"Fermer!","o_foot":"Futbolçu!","o_cook":"Aşpaz!","o_doc":"Həkim!","o_fire":"Yanğınsöndürən!","o_hero":"Super qəhrəman!","o_king":"Şahzadə!","o_astro":"Kosmonavt!",
"friends":"Dostların gəldi! Gəl, onlarla oynayaq!","ball":"Gəl, top oynayaq! Topa toxun!","goal":"Qol! Afərin, Ravin!","seek":"Dostların gizləndi! Gəl, onları tapaq!","found1":"Tapdın!","seek2":"Hamısını tapdın! Afərin, Ravin!"}
for _i,(_w,_s) in enumerate(SYL.items()):P3[f"syl_{_i}"]=". ".join(x[0].replace("i","İ").upper()+x[1:] for x in _s.split("-"))+f". {_w[0].replace('i','İ').upper()+_w[1:]}!"
P.update(P3)
# 4.1: yarış, tülkü, xəzinə, qaçan keçi
P4={"race":"Gəl, yarışaq! Traktora min!","raceh":"Gəl, at yarışına çıxaq! Ata min!","ready":"Hazır ol!","go":"Getdik!","boost":"Daha sürətli! Ekrana toxun!","race1":"Birinci sən oldun! Afərin, Ravin!","race2":"Əla yarış oldu! Bir də yarışarıq!",
"fox":"Tülkü gəlir! Gəl, toyuqları qoruyaq!","fox2":"Tülküyə toxun, qaçsın!","fox3":"Toyuqları qorudun! Afərin, Ravin!","fox4":"Tülkü də acıb! Gəl, ona balıq verək!","fox5":"İndi tülkü bizim dostumuzdur!",
"tre":"Fermada xəzinə gizlənib! Gəl, onu axtaraq!","cold":"Soyuqdur! Başqa yerə get!","warm":"İlıqdır! Yaxınlaşırsan!","hot":"İstidir! Çox yaxındır!","dighere":"Buranı qaz!","tre2":"Xəzinəni tapdın! Afərin, Ravin!",
"catch":"Keçi qaçdı! Gəl, onu tutaq!","catch2":"Keçini tutdun! Afərin, Ravin!"}
P.update(P4)
# 6.0: damlar, əkin sahələri, anbar
P5={"pfeed":"Heyvanlar acdır! Gəl, onları yemləyək!","pwait":"Onlar yeyir. Bir az gözləyək!","pready":"Məhsul hazırdır! Gəl, onu yığaq!","pgot":"Məhsulu anbara yığdıq! Afərin, Ravin!",
"sow":"Gəl, tarlada toxum əkək!","sow2":"Nə əkək? Birini seç!","sow3":"Toxum əkildi! İndi onu sulayaq!","sow4":"Tarla böyüyür. Bir az gözləyək!","reap":"Məhsul yetişib! Gəl, onu yığaq!",
"store":"Gəl, anbara baxaq!","store2":"Bu, sənin anbarındır! Gör nə qədər məhsulun var!","store3":"Anbar boşdur! Gəl, məhsul yığaq!","sell":"Gəl, anbardakı məhsulları sataq!",
"g_egg":"Yumurta!","g_milk":"Süd!","g_wool":"Yun!","g_cheese":"Pendir!","g_feather":"Lələk!","g_honey":"Bal!","g_fish":"Balıq!","g_apple":"Alma!","g_carrot":"Kök!","g_tomato":"Pomidor!","g_corn":"Qarğıdalı!","g_pumpkin":"Balqabaq!","g_wheat":"Buğda!","g_cabbage":"Kələm!",
"buy_wool":"Mənə yun ver!","buy_cheese":"Mənə pendir ver!","buy_feather":"Mənə lələk ver!","buy_wheat":"Mənə buğda ver!","buy_cabbage":"Mənə kələm ver!"}
P.update(P5)
# 7.0: Aylin və Uğur
P6={"sib1":"Aylin və Uğur səni çağırır! Gəl, onların yanına gedək!","sib2":"Aylin və Uğur səni çox sevir! Afərin, Ravin!","aylin":"Aylin!","ugur":"Uğur!","sibplay":"Nə oynayaq? Birini seç!","follow":"Aylin və Uğur səninlə gəlir!",
"friends2":"Gəl, Aylin və Uğurla top oynayaq!","seek_s":"Aylin və Uğur gizləndi! Gəl, onları tapaq!","found_a":"Aylini tapdın!","found_u":"Uğuru tapdın!","tag":"Qaçdı-tutdu oynayaq! Aylini və Uğuru tut!","tag_a":"Aylini tutdun!","tag_u":"Uğuru tutdun!","tag2":"Hamısını tutdun! Afərin, Ravin!",
"team":"Gəl, heyvanları birlikdə yemləyək!","team2":"Birlikdə necə də tez bitdi! Afərin!","help_a":"Bax, Aylin heyvanları yemləyir!","help_u":"Bax, Uğur tarlanı sulayır!"}
P.update(P6)
# 8.0: fermanı özü qurur
P7={"build":"Gəl, fermanı özümüz bəzəyək!","build1":"Nə qoymaq istəyirsən? Birini seç!","build2":"Onu hara qoyaq? Yerə toxun!","build3":"Bura olmaz! Başqa yer seç!","build4":"Nə gözəl oldu! Afərin, Ravin!","build5":"Onu götürdün! İndi yeni yerinə qoy!"}
P.update(P7)
# 9.0: sifarişlər
P8={"ord":"Sifariş gəldi! Gəl, lövhəyə baxaq!","ord1":"Kimə kömək edək? Birini seç!","ord_no":"Anbarda çatmır! Gəl, əvvəl məhsul yığaq!","ord2":"Sifarişi anbardan yığ!","ord_x":"Bu lazım deyil! Bir də bax!","ord3":"Hamısı hazırdır! İndi traktora min!","ord4":"Gəl, sifarişi evə aparaq!","ord5":"Çox sağ ol, Ravin! Sən bizə çox kömək etdin!"}
P.update(P8)
# 10.0: mətbəx
P9={"cook":"Gəl, yemək bişirək!","cook1":"Nə bişirək? Birini seç!","cook_no":"Məhsul çatmır! Gəl, əvvəl yığaq!","k_add":"Məhsulları qaba qoy!","k_grind":"Dəyirmanı fırlat, un üyüdək!","k_knead":"Xəmiri yoğur! Toxun!","k_bake":"Sobaya qoyduq! Qızaranda çıxar!","k_chop":"Gəl, doğrayaq! Toxun!","k_crack":"Yumurtaları sındır!","k_flip":"İndi çevir!","k_pop":"Popkorn partlayır! Tut onları!","k_fill":"Almaları piroqun üstünə düz!","k_done":"Yemək hazırdır! Afərin, Ravin!",
"g_bread":"Çörək!","g_omlet":"Qayğanaq!","g_salad":"Salat!","g_pie":"Alma piroqu!","g_popcorn":"Popkorn!","g_soup":"Şorba!","g_butter":"Kərə yağı!","g_yogurt":"Qatıq!","g_ice":"Dondurma!",
"buy_bread":"Mənə çörək ver!","buy_omlet":"Mənə qayğanaq ver!","buy_salad":"Mənə salat ver!","buy_pie":"Mənə alma piroqu ver!","buy_popcorn":"Mənə popkorn ver!","buy_soup":"Mənə şorba ver!","buy_butter":"Mənə yağ ver!","buy_yogurt":"Mənə qatıq ver!","buy_ice":"Mənə dondurma ver!"}
P.update(P9)
# 11.0: heyvan balaları
P10={"care":"Balalar səni gözləyir! Gəl, onlara baxaq!","care1":"Ona ad qoyaq! Birini seç!","care_m":"O acdır! Ona süd ver!","care_w":"Gəl, onu təmizləyək!","care_p":"O, oynamaq istəyir! Gəl, oynayaq!","care_ok":"Bax, o böyüyür!","care_big":"Bax, o böyüdü! Sən ona çox yaxşı baxdın!","care_new":"Yeni bala doğuldu!","care_no":"O indi razıdır. Bir az sonra gəl!",
"nm_star":"Ulduz!","nm_cloud":"Bulud!","nm_sun":"Günəş!","nm_bolt":"Şimşək!","nm_candy":"Şəkər!","nm_flower":"Çiçək!","nm_snow":"Qar!","nm_moon":"Aypara!","nm_nut":"Fındıq!","nm_wool":"Pambıq!","nm_honey":"Bal!","nm_apple":"Alma!","name_bunny":"Bu, bala dovşandır!","name_puppy":"Bu, balaca küçükdür!"}
P.update(P10)
# 12.0: bayramlar
P11={"ny0":"Yeni iliniz mübarək, Ravin!","ny1":"Gəl, yolkanı bəzəyək!","ny2":"Yolka nə gözəl oldu! Afərin, Ravin!","ny3":"Gəl, hədiyyələri yolkanın altına yığaq!","ny4":"Gəl, qartopu oynayaq! Aylinə və Uğura toxun!","ny5":"Şaxta baba sənə hədiyyə gətirib! Gəl, açaq!",
"nv0":"Novruz bayramın mübarək, Ravin!","nv1":"Gəl, səməni sulayaq!","nv2":"Səməni göyərdi! Ona qırmızı lent bağladıq!","nv3":"Tonqalın üstündən tullanaq! Amma yalnız böyüklərin yanında!","nv4":"Gəl, yumurta boyayaq!","nv5":"Kosa sənə bayram payı gətirib! Gəl, açaq!","nv6":"Nə gözəl yumurta oldu! Afərin, Ravin!",
"bd0":"Ad günün mübarək, Ravin!","bd_a":"Bu gün Aylinin ad günüdür!","bd_u":"Bu gün Uğurun ad günüdür!","bd1":"Gəl, torta şam düzək!","bd2":"İndi şamları söndür!","bd3":"Gəl, hədiyyələri açaq!"}
P.update(P11)
# 13.0: məktəbə hazırlıq
P12={"les":"Dərs vaxtıdır! Gəl, oyun klubuna gedək!","les1":"Gəl, dərsə başlayaq!","les2":"Dərs bitdi! Sən çox ağıllısan, Ravin!","think":"Gəl, düşünək! Birini seç!","q_find":"Bu hərfi tap!","q_odd":"Hansı artıqdır? Onu tap!","q_pat":"Sonra nə gəlir?","q_more":"Harada çoxdur?","q_less":"Harada azdır?","q_miss":"Hansı rəqəm çatmır?","q_size":"Kiçikdən böyüyə düz!","minus":"Çıxaq!","q_rest":"Neçə dənə qaldı?","q_left":"Soldakına toxun!","q_right":"Sağdakına toxun!",
"sh_circle":"Dairəni tap!","sh_square":"Kvadratı tap!","sh_tri":"Üçbucağı tap!","sh_rect":"Düzbucaqlını tap!","sh_star":"Ulduzu tap!","sh_heart":"Ürəyi tap!"}
P.update(P12)
# 13.1: xəritə
P13={"map":"Hara gedək? Birini seç!","go_barn":"Gəl, anbara gedək!","go_kitchen":"Gəl, mətbəxə gedək!","go_home":"Gəl, evə gedək!","go_klub":"Gəl, oyun klubuna gedək!","go_race":"Gəl, yarış meydanına gedək!","go_order":"Gəl, sifariş lövhəsinə gedək!","go_coop":"Gəl, toyuqların yanına gedək!","go_pens":"Gəl, heyvanların yanına gedək!","go_field":"Gəl, tarlaya gedək!","go_pond":"Gəl, gölün yanına gedək!","go_forest":"Gəl, meşəyə gedək!","go_pitch":"Gəl, top meydançasına gedək!","go_party":"Gəl, bayram meydanına gedək!"}
P.update(P13)
# 14.0: nağıl və dərs yolu
P14={
"tale": "Nağıl vaxtıdır! Gəl, evə gedək!",
"tale0": "Hansı nağılı danışaq? Birini seç!",
"tale_q": "Gör, yadında qalıb?",
"tale_end": "Nağıl bitdi! Afərin, Ravin!",
"ls_map": "Dərs yolu! Növbəti dərsi seç!",
"ls_done": "Dərsi keçdin! Yeni dərs açıldı!",
"ls_lock": "Bu dərs hələ bağlıdır. Əvvəlkini keç!",
"ls_star": "Üç ulduz! Heç səhv etmədin!",
"q_num": "Bu rəqəmi tap!",
"q_low": "Kiçik hərfini tap!",
"q_colr": "Bu rəngi tap!",
"q_sylc": "Bu sözdə neçə heca var?",
"q_baby": "Onun balasını tap!",
"q_eat": "O, nə yeyir?",
"q_wat": "Kim suda yaşayır?",
"q_for": "Kim meşədə yaşayır?",
"q_farm": "Kim fermada yaşayır?",
"q_big": "Ən böyüyü tap!",
"q_small": "Ən balacanı tap!",
"q_long": "Ən uzunu tap!",
"q_short": "Ən qısanı tap!",
"q_look": "Yaxşı bax və yadda saxla!",
"q_gone": "Nə yoxa çıxdı?",
"q_rep": "Bax və təkrar et!",
"q_next": "Bundan sonra hansı rəqəm gəlir?",
"q_prev": "Bundan əvvəl hansı rəqəm gəlir?",
"q_win": "Qışı tap!",
"q_spr": "Yazı tap!",
"q_sum": "Yayı tap!",
"q_aut": "Payızı tap!",
"q_same": "Eynisini tap!",
"q_hap": "Kim sevinir?",
"q_sad": "Kim kədərlidir?",
"q_ang": "Kim qəzəblidir?",
"q_scr": "Kim qorxub?",
"q_go": "Yolu hansı işıqda keçmək olar?",
"q_stop": "Hansı işıqda dayanmaq lazımdır?",
"q_fru": "Meyvəni tap!",
"q_veg": "Tərəvəzi tap!",
"q_hvy": "Hansı daha ağırdır?",
"q_lgt": "Hansı daha yüngüldür?",
"q_read": "Sözü oxu və şəklini tap!"
}
P.update(P14)
