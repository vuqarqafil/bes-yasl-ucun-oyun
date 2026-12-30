# Ravinin ferması
Ravin üçün 3D ferma oyunu (Android 8+). İnternet və reklam yoxdur. Mikrofon icazəsi yalnız valideyn bölməsində səs yazanda soruşulur; yazılar cihazdan çıxmır.

- `game/src` – oyunun kodu (`models.js` modellər, `world.js` ferma, `main.js` tapşırıqlar, `club.js` oyun klubu və süd evi, `build2.js` yeni tikililər, `build3.js` binalar və bəzəklər, `fun.js` fəsillər, bazar, mağaza, dostlar və geyimlər, `gfx.js` qrafika səviyyələri, `life.js` canlı dünya, `tales.js`/`taledata.js` nağıllar, `map.js` xəritə, `learn.js` məktəbə hazırlıq (uyğunlaşan suallar), `holiday.js` bayramlar, `baby.js` heyvan balaları, `cook.js` mətbəx, `order.js` sifarişlər, `build.js` fermanı qurmaq, `sibs.js` Aylin və Uğur, `farm.js` damlar, əkin sahələri və anbar, `settings.js` parametrlər və çıxış pəncərəsi, `action.js` yarış, tülkü, xəzinə və keçi oyunları, `club2.js` klubun yeni oyunları, `parent.js` valideyn bölməsi, `audio.js` səs); `game/www` – hazır oyun
- `tools/phrases.py` – bütün cümlələr. Səsi dəyişmək üçün `game/www/audio/<ad>.mp3` faylını əvəz edin
- Yığmaq: `cd game && npm i && ./build.sh`, sonra `gradle assembleDebug` və ya Android Studio
- `ravin.keystore` və `imza.properties` – imza açarı və şifrəsi. **Repozitoriyada saxlanmır**, kök qovluğa əl ilə qoyulur. Yeniləmələrin köhnənin üstünə yazılması üçün eyni fayl lazımdır, itirməyin; hər yeniləmədə `versionCode` artırılır

- `art/` – 3D modellərin mənbəyi: `people.py`, `animals.py` (hamar modellər), `house.py`, `props.py` (binalar, əşyalar), `bake2.py` (Blender ilə faktura), `leaf.py` (yarpaq, ot), `pack.py` (oyuna yığır). Lazımdır: `pip install bpy scikit-image scipy pillow`

- `tools/ses` – səs yazılarını bölmək və yoxlamaq, `tools/sinaq` – brauzer sınaqları (Playwright; skriptlərdəki yollar `/opt/tts` və `http://localhost:8123` üçün yazılıb)

## Mənbələr
Şrift: Baloo 2 (OFL, `game/www/font/OFL.txt`). Səs: bütün cümlələri valideyn oxuyub (`ses-orijinal`, siyahı `tools/siyahi.json` və `tools/siyahi2.json`). Heyvan səsləri: Freesound CC0 (`tools/animal_sounds_sources.txt`), ördək, at və dovşan sintezdir. Musiqi: `tools/music.py`, orijinal. Yemək və klub şəkilləri: Google Noto Emoji (Apache-2.0). 3D: three.js (MIT).

Nağıl yazı kitabçası: `node tools/nagil-pdf.mjs ÇIXIŞ.html`. Yazılmış nağıl səsləri `game/www/audio/tNN_S.mp3` (NN nağıl, S sətir nömrəsi); siyahını `build.sh` özü düzəldir.
