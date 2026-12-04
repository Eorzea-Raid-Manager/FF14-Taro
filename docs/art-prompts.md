# 카드 그림 제작 시트 (Leonardo.ai용)

별의 기록원 · 메이저 22장 + 뒷면 1장 = **총 23장**

## 한 번만 하는 설정

1. Image Generation 화면에서 **비율(Aspect Ratio)을 2:3**(세로)으로 고릅니다. 비율은 프롬프트에 쓰지 않고 설정에서 고릅니다.
2. **Style Reference**에 기준 이미지를 올립니다. 프롬프트 입력창 왼쪽 버튼 → Style Reference입니다. 기준 이미지는 `public/img/astrolabe.webp`(랜딩 표지)입니다. Style Reference는 모델마다 지원이 다르고 이미지 개수 제한도 다르니(Flux는 1장), 지원하는 모델을 고르세요.
3. **Negative Prompt**를 켜고 아래 `네거티브` 문장을 넣습니다. 모델이 네거티브를 지원하지 않으면 프롬프트 끝에 `no text, no faces`처럼 덧붙입니다.
4. 한 번에 만드는 장수는 4장으로 두고, 카드마다 4장 중 한 장을 고릅니다. 모델과 Style Reference 강도는 처음 몇 장으로 시험해 정한 뒤 **23장 모두 같은 설정**을 씁니다. 중간에 바꾸면 화풍이 흔들립니다.

## 한 장씩 만드는 순서

1. 카드의 프롬프트를 붙여 넣고 생성합니다.
2. 마음에 드는 한 장을 고르고 파일명(표의 `파일명`)으로 저장합니다. 이상하면 상징 묘사 한 가지만 바꿔서 다시 생성합니다.
3. 800×1200 정도로 줄여 **webp**로 저장하고 `public/img/cards/`에 둡니다.
4. 가장자리에 흐릿한 얼룩이나 글자가 생기면 잘라냅니다. 여백을 8% 남겨 두라고 해 두었습니다.

## 주의

- 프롬프트에는 게임 고유명사와 캐릭터 외형을 쓰지 않았습니다. 얼굴 없이 **상징 물건**만 그립니다. 이름을 넣으면 공식 그림과 비슷해져 곤란합니다.
- 글자·숫자는 AI가 자주 깨뜨리므로 그림에 넣지 않습니다. 이름과 번호는 사이트에서 글자로 얹습니다.
- 프롬프트에서 `tarot`, `card`, `no text` 같은 단어를 뺐습니다. 이런 단어가 있으면 모델이 틀·제목 띠·번호를 그려 넣기 쉽습니다. 글자 금지는 네거티브 프롬프트에만 둡니다.
- 카드 그림은 AI로 만든 이미지입니다. 적용할 때 `/notice/`에 카드 그림도 AI로 만들었다고 고쳐 적어야 합니다.
- Leonardo.ai에서 만든 이미지의 상업적 이용 조건은 요금제에 따라 다릅니다. 이 사이트는 비상업이지만 현재 약관을 한 번 확인하세요.
- 스포일러 단계가 높은 카드의 그림은 공유 미리보기에 쓰지 않습니다.

## 공통 스타일 문장

```
Draw <상징 묘사>. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: <악센트 색>. The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

## 네거티브 프롬프트 (모든 카드 공통)

```
six-pointed star, hexagram, star of david, text, letters, words, typography, numbers, numerals, roman numerals, title, caption, label, banner, signature, logo, watermark, frame, border, outline frame, corner ornaments, face, person, human figure, character, 3D render, glossy, neon, purple, teal background, blurry, low quality
```

## 카드별 프롬프트

### 0 · 바보 (오쉬온)
- 파일명: `fool.webp` / 악센트: wind #8fbf8a

```
Draw a small bundle on a staff and a single open path winding toward a wide horizon, wind-swept grass, one tiny bird beside the path. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: soft sage green (#8fbf8a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### I · 마법사 (비레고)
- 파일명: `magician.webp` / 악센트: lightning #d9c25a

```
Draw an anvil with a hammer above it, a burst of sparks radiating from the anvil face as a small eight-pointed starburst, the hammer striking down onto the anvil. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: pale lightning yellow (#d9c25a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### II · 여사제 (살리아크)
- 파일명: `priestess.webp` / 악센트: water #4f9fb0

```
Draw a still pool seen from above with a large open book resting at its edge, a thin river of ink flowing out of the pages, moon-like ripples. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: sea teal (#4f9fb0). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### III · 여제 (노피카)
- 파일명: `empress.webp` / 악센트: earth #a9895a

```
Draw a large sheaf of wheat and blooming flowers growing from a garden bed, a basket overflowing with fruit, a gentle sun behind. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: warm umber (#a9895a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### IV · 황제 (에메트셀크)
- 파일명: `emperor.webp` / 악센트: none #c8a85a

```
Draw a heavy empty throne with a broken crown on the seat, tall angular columns behind, a faint ring of floating fragments. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: plain brass gold (#c8a85a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### V · 교황 (루이수아)
- 파일명: `hierophant.webp` / 악센트: none #c8a85a

```
Draw a high lectern holding a closed tome, a long staff topped with a ring, three small lights rising from the book. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: plain brass gold (#c8a85a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### VI · 연인 (알피노와 알리제)
- 파일명: `lovers.webp` / 악센트: none #c8a85a

```
Draw two matching crossed keys tied by one ribbon, two small crescent shapes facing each other, a single shared star above. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: plain brass gold (#c8a85a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### VII · 전차 (할로네)
- 파일명: `chariot.webp` / 악센트: ice #8fc3d9

```
Draw a spear planted upright with a frozen banner, a wide chariot wheel half-covered in frost, snowflake-shaped sparks trailing behind. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: pale ice-blue (#8fc3d9). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### VIII · 힘 (빛의 전사)
- 파일명: `strength.webp` / 악센트: none #c8a85a

```
Draw an empty set of crossed weapons and a plain shield, a single beam of light falling on them, a calm lion silhouette made of rays (no face). Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: plain brass gold (#c8a85a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### IX · 은둔자 (위리앙제)
- 파일명: `hermit.webp` / 악센트: none #c8a85a

```
Draw a hooded lantern held on a staff, a narrow path down a dark stair, a tiny constellation reflected inside the lantern glass. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: plain brass gold (#c8a85a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### X · 운명의 수레바퀴 (니메이아)
- 파일명: `wheel.webp` / 악센트: water #4f9fb0

```
Draw a great wheel with twelve spokes and an hourglass at its hub, tide lines circling around it, a thin thread passing through the wheel. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: sea teal (#4f9fb0). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XI · 정의 (라우반)
- 파일명: `justice.webp` / 악센트: none #c8a85a

```
Draw a balanced pair of scales with a sword lying across them, a stone arena gate in the background, a laurel wreath. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: plain brass gold (#c8a85a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XII · 매달린 사람 (오르슈팡)
- 파일명: `hanged.webp` / 악센트: none #c8a85a

```
Draw a heavy shield hanging upside down from a branch by a ribbon, a single drop of light falling from it, calm still air. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: plain brass gold (#c8a85a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XIII · 죽음 (날달)
- 파일명: `death.webp` / 악센트: fire #d9704a

```
Draw a lowered torch whose flame turns into rising embers and small new sprouts, a closed gate with a faint glow behind, scattered ash forming a circle. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: ember orange-red (#d9704a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XIV · 절제 (그라하 티아)
- 파일명: `temperance.webp` / 악센트: none #c8a85a

```
Draw two vessels pouring a thin thread of light from one to the other, a travel cloak folded beside them, three small floating crystals. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: plain brass gold (#c8a85a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XV · 악마 (이프리트)
- 파일명: `devil.webp` / 악센트: fire #d9704a

```
Draw a heavy chain with a broken link, a crescent-horned brazier burning with a bright flame, a crack in the ground glowing from below. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: ember orange-red (#d9704a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XVI · 탑 (랄거)
- 파일명: `tower.webp` / 악센트: lightning #d9c25a

```
Draw a tall stone tower split by a single lightning bolt, falling stones and sparks, a storm sky with a thin ring of light. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: pale lightning yellow (#d9c25a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XVII · 별 (리믈렌)
- 파일명: `star.webp` / 악센트: wind #8fbf8a

```
Draw a large eight-pointed star over open water, a ship with billowing sail small on the horizon, a small compass rose below. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: soft sage green (#8fbf8a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XVIII · 달 (메느피나)
- 파일명: `moon.webp` / 악센트: ice #8fc3d9

```
Draw a large crescent moon over a frozen path, a lantern on a post with a small guiding light, twin pillars of frost on both sides. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: pale ice-blue (#8fc3d9). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XIX · 태양 (아제마)
- 파일명: `sun.webp` / 악센트: fire #d9704a

```
Draw a large radiant sun with alternating straight and wavy rays, a laurel of sunflowers, a single open gate below. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: ember orange-red (#d9704a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XX · 심판 (에울로기아)
- 파일명: `judgement.webp` / 악센트: none #c8a85a

```
Draw a long horn raised toward the sky, a circle of light opening in the clouds, small rising points of light like voices answering. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: plain brass gold (#c8a85a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### XXI · 세계 (알디크)
- 파일명: `world.webp` / 악센트: earth #a9895a

```
Draw a large ring of laurel enclosing a small globe, four small emblems at the corners (a lamp, a leaf, a wave, a flame), a ship anchor at the base. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with delicate stippling and crosshatching on a deep midnight navy background (#101522). One single main symbol centered, with a few small supporting symbols, symmetrical and calm composition. Use only brass gold plus one accent color: warm umber (#a9895a). The artwork bleeds to all four edges of the canvas, nothing is drawn near the edges except dark background, sky or ground. Flat, quiet, high-contrast, matte engraving look. Purely pictorial, a silent image made of symbols only.
```

### 뒷면 · 카드 뒷면
- 파일명: `card-back.webp` / 악센트: none #c8a85a

```
Draw a perfectly symmetrical ornamental pattern plate: a central armillary-sphere star with twelve small points around it, thin concentric rings, and mirrored small stars in the four corners. Wordless full-bleed engraving illustration in the style of an antique copperplate print and astrolabe diagram: fine brass-gold linework with stippling on a deep midnight navy background (#101522). Only brass gold, no accent color. The artwork bleeds to all four edges of the canvas. Purely pictorial, a silent image made of symbols only.
```

## 진행표

- [ ] 0 바보 → `fool.webp`
- [ ] I 마법사 → `magician.webp`
- [ ] II 여사제 → `priestess.webp`
- [ ] III 여제 → `empress.webp`
- [ ] IV 황제 → `emperor.webp`
- [ ] V 교황 → `hierophant.webp`
- [ ] VI 연인 → `lovers.webp`
- [ ] VII 전차 → `chariot.webp`
- [ ] VIII 힘 → `strength.webp`
- [ ] IX 은둔자 → `hermit.webp`
- [ ] X 운명의 수레바퀴 → `wheel.webp`
- [ ] XI 정의 → `justice.webp`
- [ ] XII 매달린 사람 → `hanged.webp`
- [ ] XIII 죽음 → `death.webp`
- [ ] XIV 절제 → `temperance.webp`
- [ ] XV 악마 → `devil.webp`
- [ ] XVI 탑 → `tower.webp`
- [ ] XVII 별 → `star.webp`
- [ ] XVIII 달 → `moon.webp`
- [ ] XIX 태양 → `sun.webp`
- [ ] XX 심판 → `judgement.webp`
- [ ] XXI 세계 → `world.webp`
- [ ] 뒷면 카드 뒷면 → `card-back.webp`
