#!/usr/bin/env python3
"""生成心情调酒师完整交互式 HTML"""
import base64, os, datetime

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

def b64img(name):
    with open(os.path.join(ASSETS, name), "rb") as f:
        return base64.b64encode(f.read()).decode()

cocktails = {
    "怅然": {"name":"橙红落日","icon":"🌅","desc":"有些感慨，想静静发呆",
        "color":"#D4654A","gFrom":"#2C1810","gTo":"#8B3A2A","accent":"#E8845C",
        "recipe":["金酒（Gin）：30ml","金巴利（Campari）：30ml","甜味美思（Sweet Vermouth）：30ml","冰块：满杯","装饰：干橙片 + 橙皮卷"],
        "degree":"约 28°-30°","volume":"300ml",
        "quote":"「落霞与孤鹜齐飞，秋水共长天一色。」","source":"《滕王阁序》","img":"橙红落日.jpg"},
    "鲜活": {"name":"青柠樱桃海","icon":"🍒","desc":"元气满满，想拥抱世界",
        "color":"#7CB342","gFrom":"#1A2E0A","gTo":"#4A7A1A","accent":"#AED581",
        "recipe":["白朗姆（White Rum）：30ml","青柠汁：20ml","糖浆：10ml","苏打水：补满杯","冰块：满杯","装饰：鲜樱桃 2 颗 + 青柠片"],
        "degree":"约 8°-10°","volume":"350ml",
        "quote":"「夏天的风，永远热烈。」","source":"《海街日记》","img":"青柠樱桃海.jpg"},
    "松弛": {"name":"橙光微醺","icon":"🍊","desc":"什么都不想做，就想躺着",
        "color":"#F4A460","gFrom":"#2E1A0E","gTo":"#8B5E3C","accent":"#FFCC80",
        "recipe":["阿佩罗（Aperol）：45ml","普罗塞克起泡酒（Prosecco）：60ml","苏打水：15ml","冰块：满杯","装饰：橙片 + 橙皮卷 + 橙皮条"],
        "degree":"约 11°-13°","volume":"450ml",
        "quote":"「偷得浮生半日闲。」","source":"《题鹤林寺僧舍》","img":"橙光微醺.jpg"},
    "治愈": {"name":"莓果暖冬","icon":"🫖","desc":"需要一点温暖的抚慰",
        "color":"#C62828","gFrom":"#1A0A0A","gTo":"#6B1A1A","accent":"#EF9A9A",
        "recipe":["红葡萄酒：100ml","白兰地：20ml","莓果糖浆：20ml","橙汁：30ml","冰块：满杯（热饮可替换为热水）","装饰：草莓、树莓、蓝莓 + 肉桂棒 + 迷迭香 + 橙片"],
        "degree":"约 12°-14°","volume":"400ml",
        "quote":"「冬天冷，是为了让我们懂得，周围的温暖多么可贵。」","source":"《海蒂和爷爷》","img":"莓果暖冬.jpg"},
    "浪漫": {"name":"云端梦境","icon":"💫","desc":"想谈恋爱或看星星",
        "color":"#5C6BC0","gFrom":"#0A0E2E","gTo":"#283593","accent":"#9FA8DA",
        "recipe":["蓝柑糖浆：20ml","伏特加：30ml","柠檬汁：10ml","雪碧：补满杯","冰块：满杯","顶饰：淡奶油 + 彩色糖珠 / 蝴蝶结糖"],
        "degree":"约 10°-12°","volume":"350ml",
        "quote":"「你是我的宇宙级浪漫。」","source":"《宇宙探索编辑部》","img":"云端梦境.jpg"},
    "清雅": {"name":"荔香清露","icon":"🌿","desc":"淡淡的，不被打扰就好",
        "color":"#66997A","gFrom":"#0E1F0E","gTo":"#2E5A2E","accent":"#C8E6C9",
        "recipe":["清酒（Sake）：60ml","荔枝糖浆 / 鲜荔枝汁：30ml","苏打水：补满杯","冰块：满杯","装饰：鲜荔枝果肉 + 蕨类叶"],
        "degree":"约 6°-8°","volume":"400ml",
        "quote":"「水晶帘动微风起，满架蔷薇一院香。」","source":"《山亭夏日》","img":"荔香清露.jpg"},
}

# 预加载所有图片 base64
images = {}
for mood, data in cocktails.items():
    images[mood] = b64img(data["img"])

# 生成 JSON 数据
import json
cocktails_js = json.dumps({
    mood: {**{k:v for k,v in data.items() if k != "img"}, "b64": images[mood]}
    for mood, data in cocktails.items()
}, ensure_ascii=False)

html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>心情调酒师 · 今日酒单</title>
<link href="https://fonts.googleapis.com/css2?family=ZCOOL+XiaoWei&family=Noto+Sans+SC:wght@300;400;500&family=Noto+Serif+SC:wght@400;600;700&display=swap" rel="stylesheet">
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:100%; height:100%; overflow:hidden; }}
body {{
  background: #0a0a1a;
  font-family: 'Noto Sans SC', sans-serif;
  color: #e8eaf6;
  display: flex; align-items: center; justify-content: center;
  flex-direction: column;
  position: relative;
  transition: background 1s ease;
}}
canvas#particles {{ position:fixed; top:0; left:0; width:100%; height:100%; pointer-events:none; z-index:0; }}

.date-label {{
  position:fixed; top:28px; left:36px;
  font-size:13px; color:rgba(232,234,246,0.4);
  font-weight:300; letter-spacing:1px; z-index:10;
}}
.footer-label {{
  position:fixed; bottom:24px; right:36px;
  font-size:11px; color:rgba(232,234,246,0.25);
  font-weight:300; letter-spacing:0.5px; z-index:10;
}}

/* ===== 选择页 ===== */
.select-page {{
  z-index:5; display:flex; flex-direction:column; align-items:center;
  animation: fade-up 0.8s ease-out forwards;
}}
.select-title {{
  font-family: 'ZCOOL XiaoWei', 'Noto Serif SC', serif;
  font-size: 36px; letter-spacing: 8px; margin-bottom: 12px;
  background: linear-gradient(135deg, #e8eaf6, #9fa8da);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}}
.select-subtitle {{
  font-size:14px; color:rgba(232,234,246,0.45);
  font-weight:300; letter-spacing:3px; margin-bottom:48px;
}}
.mood-grid {{
  display:grid; grid-template-columns: repeat(3, 1fr);
  gap: 20px; max-width: 660px;
}}
.mood-btn {{
  background: rgba(232,234,246,0.04);
  backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(232,234,246,0.1);
  border-radius: 16px; padding: 28px 24px;
  cursor: pointer; transition: all 0.35s cubic-bezier(0.4,0,0.2,1);
  display:flex; flex-direction:column; align-items:center; gap:10px;
  min-width: 180px;
}}
.mood-btn:hover {{
  background: rgba(232,234,246,0.1);
  border-color: rgba(232,234,246,0.25);
  transform: translateY(-4px);
  box-shadow: 0 12px 40px rgba(0,0,0,0.3);
}}
.mood-btn .emoji {{ font-size:48px; filter:drop-shadow(0 4px 12px rgba(0,0,0,0.3)); }}
.mood-btn .label {{
  font-family:'ZCOOL XiaoWei','Noto Serif SC',serif;
  font-size:20px; letter-spacing:4px; color:#e8eaf6;
}}
.mood-btn .sublabel {{
  font-size:12px; color:rgba(232,234,246,0.45);
  font-weight:300; letter-spacing:1px;
}}

/* ===== 揭晓页 ===== */
.reveal-page {{
  position:absolute; z-index:5;
  display:none; flex-direction:column; align-items:center;
}}
.reveal-page.active {{ display:flex; }}
.reveal-emoji {{
  font-size:140px;
  animation: emoji-bounce 0.8s cubic-bezier(0.34,1.56,0.64,1) forwards;
  filter: drop-shadow(0 0 40px rgba(200,200,255,0.3));
}}
.reveal-text {{
  margin-top:20px;
  font-family:'ZCOOL XiaoWei','Noto Serif SC',serif;
  font-size:28px; letter-spacing:6px;
  opacity:0; animation: fade-up 0.8s 0.4s ease-out forwards;
}}
.reveal-desc {{
  margin-top:10px; font-size:15px; color:rgba(232,234,246,0.6);
  font-weight:300; letter-spacing:2px;
  opacity:0; animation: fade-up 0.6s 0.7s ease-out forwards;
}}

/* ===== 调酒动效 ===== */
canvas#mixCanvas {{
  position:absolute; z-index:4; pointer-events:none; display:none;
}}
.mixing-text {{
  position:absolute; z-index:4;
  font-size:14px; color:rgba(232,234,246,0.5);
  letter-spacing:4px; display:none;
  animation: pulse-text 1.5s ease-in-out infinite;
}}

/* ===== 卡片 ===== */
.card-container {{
  z-index:5; display:none; opacity:0; transform:scale(0.85);
  transition: all 0.8s cubic-bezier(0.34,1.56,0.64,1);
  flex-direction:column; align-items:center;
}}
.card-container.show {{ opacity:1; transform:scale(1); }}

.cocktail-card {{
  width:780px;
  background: rgba(232,234,246,0.06);
  backdrop-filter: blur(28px); -webkit-backdrop-filter: blur(28px);
  border-radius:20px;
  border:1px solid rgba(255,255,255,0.12);
  box-shadow: 0 0 80px rgba(0,0,0,0.2), 0 25px 60px rgba(0,0,0,0.35),
    inset 0 1px 0 rgba(255,255,255,0.06);
  display:flex; overflow:hidden; position:relative;
}}
.cocktail-card::before {{
  content:''; position:absolute; inset:-1px; border-radius:21px;
  background: linear-gradient(135deg, rgba(255,255,255,0.15), transparent 40%, transparent 60%, rgba(255,255,255,0.08));
  z-index:-1; pointer-events:none;
}}

.card-left {{
  width:310px; padding:36px;
  display:flex; flex-direction:column; align-items:center; justify-content:center;
  background:rgba(0,0,0,0.12);
}}
.card-left img {{
  width:230px; height:230px; object-fit:contain; border-radius:16px;
  filter: drop-shadow(0 10px 28px rgba(0,0,0,0.35));
}}
.card-left .meta {{
  margin-top:16px; font-size:12px; color:rgba(232,234,246,0.4);
  font-weight:300; letter-spacing:1px; text-align:center;
}}

.card-right {{
  flex:1; padding:40px 40px 36px 32px;
  display:flex; flex-direction:column; justify-content:center;
}}
.cocktail-name {{
  font-family:'ZCOOL XiaoWei','Noto Serif SC',serif;
  font-size:34px; letter-spacing:4px; margin-bottom:6px;
}}
.cocktail-mood-tag {{
  font-size:12px; color:rgba(232,234,246,0.5); letter-spacing:2px; margin-bottom:18px;
}}
.divider {{
  width:50px; height:1px;
  background:linear-gradient(90deg, var(--accent, #9fa8da), transparent);
  margin-bottom:22px;
}}
.recipe-title {{
  font-size:12px; color:rgba(232,234,246,0.5);
  letter-spacing:3px; margin-bottom:12px;
}}
.recipe-list {{ list-style:none; margin-bottom:24px; }}
.recipe-list li {{
  font-size:13.5px; font-weight:300; line-height:2;
  color:rgba(232,234,246,0.8); padding-left:16px; position:relative;
}}
.recipe-list li::before {{
  content:''; position:absolute; left:0; top:50%;
  width:5px; height:5px; border-radius:50%;
  transform:translateY(-50%);
}}
.quote-section {{
  margin-top:auto; padding-top:16px;
  border-top:1px solid rgba(255,255,255,0.08);
}}
.quote-text {{
  font-family:'Noto Serif SC',serif; font-size:14px;
  color:rgba(232,234,246,0.6); font-style:italic; line-height:1.8;
}}
.quote-source {{
  font-size:12px; color:rgba(232,234,246,0.35);
  text-align:right; margin-top:6px;
}}

/* ===== 按钮 ===== */
.action-bar {{
  margin-top:28px; display:flex; gap:16px;
  opacity:0; transform:translateY(10px);
  transition: all 0.6s ease-out;
}}
.action-bar.show {{ opacity:1; transform:translateY(0); }}

.cal-btn, .retry-btn {{
  background:transparent;
  border:1.5px solid var(--accent, #9fa8da);
  color: var(--accent, #9fa8da);
  font-family:'Noto Sans SC',sans-serif;
  font-size:14px; padding:12px 32px; border-radius:30px;
  cursor:pointer; letter-spacing:2px;
  transition: all 0.3s ease;
}}
.cal-btn:hover, .retry-btn:hover {{
  background: var(--color, #5c6bc0);
  color:#fff; border-color:var(--color, #5c6bc0);
  box-shadow: 0 0 24px rgba(0,0,0,0.3);
}}
.cal-btn:disabled {{
  background:rgba(232,234,246,0.08);
  border-color:rgba(232,234,246,0.15);
  color:rgba(232,234,246,0.35);
  cursor:default; box-shadow:none;
}}

/* ===== 动画 ===== */
@keyframes emoji-bounce {{
  0% {{ transform:scale(0); opacity:0; }}
  60% {{ transform:scale(1.15); }}
  100% {{ transform:scale(1); opacity:1; }}
}}
@keyframes fade-up {{
  0% {{ opacity:0; transform:translateY(15px); }}
  100% {{ opacity:1; transform:translateY(0); }}
}}
@keyframes fade-out {{
  0% {{ opacity:1; transform:scale(1); }}
  100% {{ opacity:0; transform:scale(0.92); }}
}}
@keyframes pulse-text {{
  0%,100% {{ opacity:0.35; }} 50% {{ opacity:0.75; }}
}}
@keyframes select-out {{
  0% {{ opacity:1; transform:scale(1); }}
  100% {{ opacity:0; transform:scale(0.95) translateY(-20px); }}
}}

/* ===== 响应式 ===== */
@media (max-width:860px) {{
  .cocktail-card {{ width:95vw; flex-direction:column; }}
  .card-left {{ width:100%; padding:24px; }}
  .card-left img {{ width:180px; height:180px; }}
  .card-right {{ padding:24px; }}
  .cocktail-name {{ font-size:26px; }}
  .mood-grid {{ grid-template-columns: repeat(2, 1fr); gap:14px; }}
  .mood-btn {{ min-width:140px; padding:20px 16px; }}
  .mood-btn .emoji {{ font-size:36px; }}
  .mood-btn .label {{ font-size:17px; }}
}}
</style>
</head>
<body>

<canvas id="particles"></canvas>
<div class="date-label" id="dateLabel"></div>
<div class="footer-label">心情调酒师 · 用一杯酒记住今天</div>

<!-- 选择页 -->
<div class="select-page" id="selectPage">
  <div class="select-title">今天的心情是？</div>
  <div class="select-subtitle">选一种心情，为你调一杯专属鸡尾酒</div>
  <div class="mood-grid" id="moodGrid"></div>
</div>

<!-- 揭晓页 -->
<div class="reveal-page" id="revealPage">
  <div class="reveal-emoji" id="revealEmoji"></div>
  <div class="reveal-text" id="revealText"></div>
  <div class="reveal-desc" id="revealDesc"></div>
</div>

<!-- 调酒粒子 -->
<canvas id="mixCanvas" width="400" height="400"></canvas>
<div class="mixing-text" id="mixingText">正 在 为 你 调 制 ...</div>

<!-- 卡片 -->
<div class="card-container" id="cardContainer">
  <div class="cocktail-card">
    <div class="card-left">
      <img id="cocktailImg" src="" alt="">
      <div class="meta" id="cardMeta"></div>
    </div>
    <div class="card-right">
      <div class="cocktail-name" id="cardName"></div>
      <div class="cocktail-mood-tag" id="cardMoodTag"></div>
      <div class="divider"></div>
      <div class="recipe-title">· 配 方 ·</div>
      <ul class="recipe-list" id="recipeList"></ul>
      <div class="quote-section">
        <div class="quote-text" id="quoteText"></div>
        <div class="quote-source" id="quoteSource"></div>
      </div>
    </div>
  </div>
  <div class="action-bar" id="actionBar">
    <button class="cal-btn" id="calBtn" onclick="addToCalendar()">📅 加入今日日历</button>
    <button class="retry-btn" onclick="retry()">🔄 再选一次</button>
  </div>
</div>

<script>
const DATA = {cocktails_js};

// ===== 日期 =====
const now = new Date();
const WD = ['日','一','二','三','四','五','六'];
document.getElementById('dateLabel').textContent =
  now.getFullYear()+'年'+(now.getMonth()+1)+'月'+now.getDate()+'日 · 星期'+WD[now.getDay()];

// ===== 背景粒子 =====
let particleColor = [159,168,218];
(function initParticles() {{
  const c = document.getElementById('particles');
  const ctx = c.getContext('2d');
  let W, H;
  function resize() {{ W=c.width=window.innerWidth; H=c.height=window.innerHeight; }}
  resize(); window.addEventListener('resize', resize);
  const dots = Array.from({{length:45}}, ()=>({{
    x:Math.random()*window.innerWidth, y:Math.random()*window.innerHeight,
    r:Math.random()*2+0.5,
    dx:(Math.random()-0.5)*0.3, dy:(Math.random()-0.5)*0.3,
    alpha:Math.random()*0.25+0.08
  }}));
  function draw() {{
    ctx.clearRect(0,0,W,H);
    dots.forEach(d=>{{
      ctx.beginPath(); ctx.arc(d.x,d.y,d.r,0,Math.PI*2);
      ctx.fillStyle=`rgba(${{particleColor[0]}},${{particleColor[1]}},${{particleColor[2]}},${{d.alpha}})`;
      ctx.fill();
      d.x+=d.dx; d.y+=d.dy;
      if(d.x<0||d.x>W) d.dx*=-1;
      if(d.y<0||d.y>H) d.dy*=-1;
    }});
    requestAnimationFrame(draw);
  }}
  draw();
}})();

// ===== 生成选择按钮 =====
const moods = ['怅然','鲜活','松弛','治愈','浪漫','清雅'];
const grid = document.getElementById('moodGrid');
moods.forEach(m => {{
  const d = DATA[m];
  const btn = document.createElement('div');
  btn.className = 'mood-btn';
  btn.innerHTML = `<div class="emoji">${{d.icon}}</div><div class="label">${{m}}</div><div class="sublabel">${{d.desc}}</div>`;
  btn.onclick = () => selectMood(m);
  grid.appendChild(btn);
}});

let currentMood = null;

function selectMood(mood) {{
  currentMood = mood;
  const d = DATA[mood];

  // 更新主题色
  document.documentElement.style.setProperty('--color', d.color);
  document.documentElement.style.setProperty('--accent', d.accent);
  const rgb = hexToRgb(d.accent);
  particleColor = [rgb.r, rgb.g, rgb.b];

  // 选择页淡出
  const sp = document.getElementById('selectPage');
  sp.style.animation = 'select-out 0.5s ease-in forwards';

  setTimeout(()=>{{
    sp.style.display = 'none';
    // 背景变色
    document.body.style.background = `radial-gradient(ellipse at 50% 40%, ${{d.gTo}}, ${{d.gFrom}})`;

    // 揭晓页
    const rp = document.getElementById('revealPage');
    document.getElementById('revealEmoji').textContent = d.icon;
    document.getElementById('revealText').textContent = mood.split('').join(' ');
    document.getElementById('revealDesc').textContent = d.desc;
    rp.classList.add('active');

    // 时序
    setTimeout(()=>{{
      rp.style.animation = 'fade-out 0.5s ease-in forwards';
    }}, 1800);

    setTimeout(()=>{{
      rp.style.display = 'none';
      document.getElementById('mixCanvas').style.display = 'block';
      document.getElementById('mixingText').style.display = 'block';
      playMixAnimation(d);
    }}, 2300);

    setTimeout(()=>{{
      document.getElementById('mixingText').style.transition = 'opacity 0.4s';
      document.getElementById('mixingText').style.opacity = '0';
    }}, 4100);

    setTimeout(()=>{{
      document.getElementById('mixingText').style.display = 'none';
      showCard(mood);
    }}, 4500);

    setTimeout(()=>{{
      document.getElementById('actionBar').classList.add('show');
    }}, 5400);

  }}, 500);
}}

function showCard(mood) {{
  const d = DATA[mood];
  document.getElementById('cocktailImg').src = 'data:image/jpeg;base64,' + d.b64;
  document.getElementById('cocktailImg').alt = d.name;
  document.getElementById('cardMeta').textContent = d.volume + ' · ' + d.degree;
  document.getElementById('cardName').textContent = d.name;
  document.getElementById('cardName').style.color = d.accent;
  document.getElementById('cardMoodTag').textContent = d.icon + ' 今日心情 · ' + mood;
  document.getElementById('quoteText').textContent = d.quote;
  document.getElementById('quoteSource').textContent = '——' + d.source;

  const list = document.getElementById('recipeList');
  list.innerHTML = '';
  d.recipe.forEach(r => {{
    const li = document.createElement('li');
    li.textContent = r;
    li.style.cssText = `--dot-color:${{d.color}}`;
    li.querySelector;
    list.appendChild(li);
  }});
  // 设置小圆点颜色
  document.querySelectorAll('.recipe-list li').forEach(li => {{
    li.style.setProperty('--dot-color', d.color);
  }});
  const style = document.createElement('style');
  style.textContent = `.recipe-list li::before {{ background: ${{d.color}} !important; }}`;
  document.head.appendChild(style);

  const cc = document.getElementById('cardContainer');
  cc.style.display = 'flex';
  requestAnimationFrame(()=>requestAnimationFrame(()=>cc.classList.add('show')));

  // 重置日历按钮
  const btn = document.getElementById('calBtn');
  btn.textContent = '📅 加入今日日历';
  btn.disabled = false;
}}

function retry() {{
  // 重置所有
  document.getElementById('cardContainer').classList.remove('show');
  document.getElementById('actionBar').classList.remove('show');
  setTimeout(()=>{{
    document.getElementById('cardContainer').style.display = 'none';
    document.body.style.background = '#0a0a1a';
    particleColor = [159,168,218];

    const sp = document.getElementById('selectPage');
    sp.style.display = '';
    sp.style.animation = 'fade-up 0.6s ease-out forwards';

    const rp = document.getElementById('revealPage');
    rp.classList.remove('active');
    rp.style.display = '';
    rp.style.animation = '';
  }}, 400);
}}

// ===== 调酒粒子动效 =====
function playMixAnimation(d) {{
  const canvas = document.getElementById('mixCanvas');
  const ctx = canvas.getContext('2d');
  const W=400, H=400;
  canvas.style.display = 'block';

  const rgb = hexToRgb(d.accent);
  const pColor = `${{rgb.r}},${{rgb.g}},${{rgb.b}}`;

  // 酒杯轮廓
  const pts = [];
  for(let i=0;i<=40;i++){{ const t=i/40; pts.push({{x:200+Math.sin(t*Math.PI)*(40+t*30), y:120+t*160}}); }}
  for(let i=40;i>=0;i--){{ const t=i/40; pts.push({{x:200-Math.sin(t*Math.PI)*(40+t*30), y:120+t*160}}); }}
  for(let i=0;i<=10;i++) pts.push({{x:170+i*6, y:310}});
  pts.push({{x:200,y:310}},{{x:200,y:350}});
  for(let i=0;i<=10;i++) pts.push({{x:160+i*8, y:350}});

  const particles = pts.map((tgt,i)=>({{
    x:Math.random()*W, y:Math.random()*H,
    tx:tgt.x, ty:tgt.y,
    r:Math.random()*2.5+1,
    speed:0.025+Math.random()*0.03,
    alpha:0.3+Math.random()*0.7,
    delay:i*6
  }}));

  let frame=0, phase='gather';
  function animate() {{
    ctx.clearRect(0,0,W,H); frame++;
    if(phase==='gather'){{
      let done=true;
      particles.forEach(p=>{{
        if(frame<p.delay){{ done=false; return; }}
        const dx=p.tx-p.x, dy=p.ty-p.y, dist=Math.sqrt(dx*dx+dy*dy);
        if(dist>2){{ p.x+=dx*p.speed; p.y+=dy*p.speed; done=false; }}
        else{{ p.x=p.tx; p.y=p.ty; }}
        ctx.beginPath(); ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
        ctx.fillStyle=`rgba(${{pColor}},${{p.alpha}})`; ctx.fill();
      }});
      if(done&&frame>50){{ phase='flash'; frame=0; }}
    }} else if(phase==='flash'){{
      const a=frame<10?frame/10:frame<20?1:Math.max(0,1-(frame-20)/15);
      particles.forEach(p=>{{
        ctx.beginPath(); ctx.arc(p.x,p.y,p.r*(1+a*0.5),0,Math.PI*2);
        ctx.fillStyle=`rgba(220,230,255,${{a*0.9}})`; ctx.fill();
      }});
      if(frame>35){{ phase='scatter'; particles.forEach(p=>{{p.dx=(Math.random()-0.5)*8;p.dy=(Math.random()-0.5)*8;}}); frame=0; }}
    }} else {{
      const a=Math.max(0,1-frame/30);
      particles.forEach(p=>{{
        p.x+=p.dx; p.y+=p.dy;
        ctx.beginPath(); ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
        ctx.fillStyle=`rgba(${{pColor}},${{a*p.alpha}})`; ctx.fill();
      }});
      if(a<=0){{ canvas.style.display='none'; return; }}
    }}
    requestAnimationFrame(animate);
  }}
  animate();
}}

// ===== 日历 =====
function addToCalendar() {{
  const d = DATA[currentMood];
  const t=new Date(), y=t.getFullYear(), m=String(t.getMonth()+1).padStart(2,'0'), dd=String(t.getDate()).padStart(2,'0');
  const t2=new Date(t); t2.setDate(t2.getDate()+1);
  const y2=t2.getFullYear(), m2=String(t2.getMonth()+1).padStart(2,'0'), d2=String(t2.getDate()).padStart(2,'0');
  const recipe = d.recipe.join('\\\\n');
  const ics=`BEGIN:VCALENDAR\\r\\nVERSION:2.0\\r\\nPRODID:-//心情调酒师//CN\\r\\nCALSCALE:GREGORIAN\\r\\nBEGIN:VEVENT\\r\\nDTSTART;VALUE=DATE:${{y}}${{m}}${{dd}}\\r\\nDTEND;VALUE=DATE:${{y2}}${{m2}}${{d2}}\\r\\nSUMMARY:${{d.icon}} 今日心情：${{currentMood}} — ${{d.name}}\\r\\nDESCRIPTION:${{d.quote}} ——${{d.source}}\\\\n\\\\n配方：\\\\n${{recipe}}\\r\\nEND:VEVENT\\r\\nEND:VCALENDAR`;
  const blob=new Blob([ics],{{type:'text/calendar;charset=utf-8'}});
  const url=URL.createObjectURL(blob);
  const a=document.createElement('a'); a.href=url; a.download=`心情酒单_${{y}}${{m}}${{dd}}.ics`; a.click();
  URL.revokeObjectURL(url);
  const btn=document.getElementById('calBtn');
  btn.textContent='✓ 已加入'; btn.disabled=true;
}}

// ===== 工具函数 =====
function hexToRgb(hex) {{
  const r=parseInt(hex.slice(1,3),16), g=parseInt(hex.slice(3,5),16), b=parseInt(hex.slice(5,7),16);
  return {{r,g,b}};
}}
</script>
</body>
</html>'''

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "今日心情酒单.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"✅ 已生成：{out}")
print(f"   文件大小：{os.path.getsize(out) / 1024:.0f} KB")
