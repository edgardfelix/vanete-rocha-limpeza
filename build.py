import base64, pathlib
root=pathlib.Path(__file__).parent
html=r'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vanete Rocha Shine &amp; Care Cleaning | Limpeza residencial em Maple Shade, NJ</title>
<meta name="description" content="Limpeza residencial em Maple Shade, NJ e região: regular cleaning, deep cleaning, move in e move out, cozinha e banheiros detalhados. Peça seu orçamento pelo WhatsApp.">
<link rel="canonical" href="https://vanete-rocha-limpeza.vercel.app/">
<meta property="og:type" content="website"><meta property="og:title" content="Vanete Rocha Shine & Care Cleaning">
<meta property="og:description" content="Sua casa brilhando, do fogão ao piso. Limpeza residencial em Maple Shade, NJ.">
<meta property="og:url" content="https://vanete-rocha-limpeza.vercel.app/">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cpath d='M8 34 32 12l24 22v20a4 4 0 0 1-4 4H38V40H26v18H12a4 4 0 0 1-4-4z' fill='%230e7c6b'/%3E%3Cpath d='M47 8l2 6 6 2-6 2-2 6-2-6-6-2 6-2z' fill='%23f2c14e'/%3E%3C/svg%3E">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"HousekeepingService","name":"Vanete Rocha Shine & Care Cleaning","areaServed":"Maple Shade, NJ","telephone":"+1-856-220-0921","url":"https://vanete-rocha-limpeza.vercel.app/"}</script>
<style>
:root{--deep:#06231f;--teal:#0e7c6b;--aqua:#2dd4bf;--mint:#d9f7ee;--cream:#fffaf0;--gold:#f2c14e;--ink:#0b2b26;--mut:#4c6a64}
*{box-sizing:border-box;margin:0}html{scroll-behavior:smooth}body{font-family:Georgia,'Times New Roman',serif;background:var(--cream);color:var(--ink);overflow-x:hidden}
.sans{font-family:Verdana,Geneva,sans-serif}img{display:block;max-width:100%}
#loader{position:fixed;inset:0;background:var(--deep);z-index:99;display:grid;place-items:center;transition:opacity .7s,visibility .7s}
#loader.gone{opacity:0;visibility:hidden}.loadlogo{animation:pulse 1.1s ease-in-out infinite alternate;text-align:center;color:#fff}
@keyframes pulse{from{transform:scale(.94);filter:brightness(.9)}to{transform:scale(1.05);filter:brightness(1.25)}}
#progress{position:fixed;top:0;left:0;height:4px;background:linear-gradient(90deg,var(--aqua),var(--gold));width:0;z-index:80}
header{position:fixed;top:0;left:0;right:0;z-index:70;display:flex;align-items:center;gap:10px;padding:10px 16px;background:rgba(6,35,31,.72);backdrop-filter:blur(14px);color:#fff}
.logo{display:flex;align-items:center;gap:10px;font-weight:700}.logo svg{width:40px;height:40px;filter:drop-shadow(0 0 10px rgba(45,212,191,.7));animation:spinshine 7s ease-in-out infinite}
@keyframes spinshine{0%,100%{transform:rotate(0)}50%{transform:rotate(6deg) scale(1.08)}}
.logo small{display:block;font-family:Verdana,sans-serif;font-size:9px;letter-spacing:.22em;color:var(--aqua);text-transform:uppercase}
header nav{margin-left:auto;display:flex;gap:14px;font-family:Verdana,sans-serif;font-size:12px}header nav a{color:#dff7f0;text-decoration:none}
.btn{display:inline-block;background:linear-gradient(120deg,var(--teal),#12a58c);color:#fff;text-decoration:none;padding:15px 24px;border-radius:14px;font-family:Verdana,sans-serif;font-weight:700;font-size:14px;box-shadow:0 14px 34px rgba(14,124,107,.4);transition:transform .25s,box-shadow .25s;position:relative;overflow:hidden}
.btn:hover{transform:translateY(-3px) scale(1.02);box-shadow:0 20px 44px rgba(14,124,107,.55)}
.btn::after{content:"";position:absolute;top:0;left:-80%;width:50%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.55),transparent);transform:skewX(-20deg);animation:sweep 3.2s infinite}
@keyframes sweep{0%{left:-80%}55%,100%{left:130%}}
.btn.ghost{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.5);box-shadow:none}
.btn.small{padding:10px 16px;font-size:12px}
.hero{min-height:100svh;position:relative;display:flex;align-items:flex-end;color:#fff;overflow:hidden;background:var(--deep)}
.hero .bg{position:absolute;inset:-6%;background:url(__IMG_hero__) center/cover;animation:kenburns 18s ease-in-out infinite alternate;will-change:transform}
@keyframes kenburns{from{transform:scale(1) translateY(0)}to{transform:scale(1.14) translateY(-2.5%)}}
.hero .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,35,31,.42),rgba(6,35,31,.18) 42%,rgba(6,35,31,.92) 88%)}
.aurora{position:absolute;width:70vmax;height:70vmax;border-radius:50%;filter:blur(70px);opacity:.5;pointer-events:none}
.a1{background:radial-gradient(circle,#2dd4bf,transparent 65%);top:-35vmax;right:-20vmax;animation:drift 11s ease-in-out infinite alternate}
.a2{background:radial-gradient(circle,#f2c14e,transparent 65%);bottom:-40vmax;left:-25vmax;opacity:.32;animation:drift 14s ease-in-out infinite alternate-reverse}
@keyframes drift{to{transform:translate(-9vmax,7vmax) scale(1.18)}}
#sparks{position:absolute;inset:0;pointer-events:none}
.hero-in{position:relative;z-index:3;padding:120px 20px 54px;max-width:1180px;margin:auto;width:100%}
.kicker{font-family:Verdana,sans-serif;letter-spacing:.3em;text-transform:uppercase;font-size:11px;color:var(--aqua)}
h1{font-size:clamp(42px,8.4vw,96px);line-height:.98;font-weight:400;max-width:11ch;margin:14px 0}
h1 .w{display:inline-block;overflow:hidden;vertical-align:bottom}h1 .w span{display:inline-block;transform:translateY(110%) rotate(4deg);animation:rise 1s cubic-bezier(.2,.9,.25,1.2) forwards}
@keyframes rise{to{transform:none}}
h1 em{color:var(--gold);font-style:italic;text-shadow:0 0 34px rgba(242,193,78,.55)}
.hero p{font-size:clamp(16px,2.4vw,21px);line-height:1.55;max-width:56ch;color:#e6f6f1}
.hero-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.floatcards{position:absolute;right:4vw;top:17vh;z-index:3;display:grid;gap:14px}
.fcard{width:190px;border-radius:18px;overflow:hidden;border:1px solid rgba(255,255,255,.45);box-shadow:0 24px 50px rgba(0,0,0,.45);animation:floaty 5.5s ease-in-out infinite;background:#fff}
.fcard img{height:128px;width:100%;object-fit:cover}.fcard b{display:block;font-family:Verdana,sans-serif;font-size:11px;padding:9px 12px;color:var(--ink)}
.fcard:nth-child(2){animation-delay:-2.6s;margin-left:44px}
@keyframes floaty{0%,100%{transform:translateY(0) rotate(-2deg)}50%{transform:translateY(-16px) rotate(2deg)}}
.marquee{background:var(--deep);color:var(--mint);overflow:hidden;padding:15px 0;border-block:1px solid rgba(45,212,191,.35)}
.marquee div{display:flex;gap:44px;white-space:nowrap;font-family:Verdana,sans-serif;font-size:13px;letter-spacing:.18em;text-transform:uppercase;animation:mq 26s linear infinite;width:max-content}
@keyframes mq{to{transform:translateX(-50%)}}
section{padding:86px 20px}.wrap{max-width:1180px;margin:auto}
h2{font-size:clamp(32px,5.4vw,58px);font-weight:400;line-height:1.05;margin:12px 0 16px}h2 em{color:var(--teal);font-style:italic}
.lead{font-size:18px;line-height:1.65;color:var(--mut);max-width:68ch}
.reveal{opacity:0;transform:translateY(42px);transition:opacity .9s,transform .9s cubic-bezier(.2,.8,.25,1)}
.reveal.in{opacity:1;transform:none}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:38px}
.card{background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 18px 44px rgba(6,35,31,.13);transform-style:preserve-3d;transition:box-shadow .3s;position:relative}
.card:hover{box-shadow:0 30px 64px rgba(6,35,31,.24)}
.card .ph{height:215px;overflow:hidden;position:relative}.card .ph img{width:100%;height:100%;object-fit:cover;transition:transform .8s}
.card:hover .ph img{transform:scale(1.1) rotate(.6deg)}
.card .ph::after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 32%,rgba(255,255,255,.5) 50%,transparent 68%);transform:translateX(-120%);transition:transform .9s}
.card:hover .ph::after{transform:translateX(120%)}
.card .tx{padding:20px}.card h3{font-size:23px;font-weight:400;margin-bottom:8px}.card p{color:var(--mut);line-height:1.55;font-size:15px}
.tag{font-family:Verdana,sans-serif;font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--teal)}
.spot::before{content:"";position:absolute;inset:0;background:radial-gradient(420px circle at var(--mx,50%) var(--my,50%),rgba(45,212,191,.2),transparent 60%);opacity:0;transition:opacity .3s;pointer-events:none;z-index:2}
.spot:hover::before{opacity:1}
.dark{background:radial-gradient(900px 500px at 85% -10%,rgba(45,212,191,.28),transparent),var(--deep);color:#eafff8}
.dark .lead{color:#bfe6da}.dark h2 em{color:var(--gold)}
.ba{position:relative;border-radius:26px;overflow:hidden;box-shadow:0 34px 80px rgba(0,0,0,.5);margin-top:36px;aspect-ratio:16/10;touch-action:none;user-select:none}
.ba img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ba .after{clip-path:inset(0 0 0 var(--pos,52%))}
.ba .line{position:absolute;top:0;bottom:0;left:var(--pos,52%);width:3px;background:#fff;box-shadow:0 0 22px rgba(45,212,191,.9)}
.ba .knob{position:absolute;top:50%;left:var(--pos,52%);transform:translate(-50%,-50%);width:54px;height:54px;border-radius:50%;background:#fff;color:var(--teal);display:grid;place-items:center;font-family:Verdana,sans-serif;font-weight:700;box-shadow:0 12px 30px rgba(0,0,0,.4);animation:pulse 1.6s ease-in-out infinite alternate}
.ba .lab{position:absolute;top:16px;font-family:Verdana,sans-serif;font-size:11px;letter-spacing:.18em;background:rgba(6,35,31,.75);color:#fff;padding:8px 12px;border-radius:10px}
.gal{display:flex;gap:18px;overflow-x:auto;padding:36px 4px 18px;scroll-snap-type:x mandatory;cursor:grab}
.gal figure{flex:0 0 min(340px,78vw);scroll-snap-align:center;border-radius:22px;overflow:hidden;position:relative;box-shadow:0 22px 50px rgba(6,35,31,.2)}
.gal img{height:430px;width:100%;object-fit:cover;transition:transform .8s}.gal figure:hover img{transform:scale(1.07)}
.gal figcaption{position:absolute;left:0;right:0;bottom:0;padding:38px 18px 16px;color:#fff;background:linear-gradient(transparent,rgba(6,35,31,.9));font-family:Verdana,sans-serif;font-size:13px}
.flow{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:40px;position:relative}
.step{background:rgba(255,255,255,.06);border:1px solid rgba(45,212,191,.35);border-radius:20px;padding:24px;position:relative;overflow:hidden}
.step b.num{font-size:52px;color:transparent;-webkit-text-stroke:1.5px var(--aqua);display:block;animation:pulse 2.4s ease-in-out infinite alternate}
.step h3{font-size:21px;font-weight:400;margin:10px 0 8px}.step p{color:#bfe6da;line-height:1.55;font-size:15px}
.gsim{background:#fff;color:var(--ink);border-radius:24px;padding:26px;box-shadow:0 30px 70px rgba(0,0,0,.35);margin-top:36px;max-width:760px}
.gbar{border:1px solid #d7e5e0;border-radius:14px;padding:14px 18px;font-family:Verdana,sans-serif;font-size:15px;display:flex;gap:10px;align-items:center}
.caret{width:2px;height:20px;background:var(--teal);animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}
.gres{margin-top:20px;border-top:1px solid #e4efeb;padding-top:18px}.gres .site{color:#3d7a5c;font-family:Verdana,sans-serif;font-size:13px}
.gres h4{color:#1a4f9c;font-size:23px;font-weight:400;margin:5px 0}.gres p{color:#4c5a56;line-height:1.55}
.badge{display:inline-block;background:var(--mint);color:var(--teal);font-family:Verdana,sans-serif;font-size:10px;letter-spacing:.16em;text-transform:uppercase;padding:6px 10px;border-radius:8px;margin-bottom:10px}
.brand{display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:center;margin-top:30px}
.brandcard{background:linear-gradient(145deg,#0a3a33,#0e7c6b);border-radius:28px;padding:44px;color:#fff;text-align:center;box-shadow:0 34px 80px rgba(14,124,107,.4);position:relative;overflow:hidden}
.brandcard svg{width:118px;height:118px;margin:auto;filter:drop-shadow(0 0 26px rgba(242,193,78,.65));animation:floaty 6s ease-in-out infinite}
.brandcard h3{font-size:34px;font-weight:400;margin-top:16px}.brandcard p{font-family:Verdana,sans-serif;letter-spacing:.3em;font-size:11px;color:var(--aqua);text-transform:uppercase;margin-top:8px}
.price{background:#fff;border:2px solid var(--mint);border-radius:26px;padding:36px;box-shadow:0 26px 60px rgba(6,35,31,.14);text-align:center;max-width:680px;margin:38px auto 0}
.price .big{font-size:clamp(52px,9vw,84px);color:var(--teal);line-height:1}.price p{color:var(--mut);line-height:1.6;margin:12px 0 22px}
footer{background:var(--deep);color:#cdeee4;padding:54px 20px;text-align:center}
.wa{position:fixed;right:16px;bottom:16px;z-index:75;background:#1faa55;color:#fff;text-decoration:none;font-family:Verdana,sans-serif;font-weight:700;font-size:13px;padding:15px 20px;border-radius:16px;box-shadow:0 18px 40px rgba(0,0,0,.35);animation:pulse 1.8s ease-in-out infinite alternate}
#sound{background:none;border:1px solid rgba(255,255,255,.45);color:#fff;border-radius:10px;padding:8px 11px;font-family:Verdana,sans-serif;font-size:11px;cursor:pointer}
@media(max-width:900px){.grid{grid-template-columns:1fr 1fr}.flow{grid-template-columns:1fr 1fr}.floatcards{display:none}header nav{display:none}.brand{grid-template-columns:1fr}}
@media(max-width:560px){.grid,.flow{grid-template-columns:1fr}section{padding:64px 16px}.hero-in{padding:110px 16px 44px}.ba{aspect-ratio:4/5}.logo span{font-size:14px}}

/* ===== vídeos reais + efeitos extras ===== */
#glow{position:fixed;width:520px;height:520px;border-radius:50%;pointer-events:none;z-index:1;background:radial-gradient(circle,rgba(45,212,191,.16),rgba(242,193,78,.08) 45%,transparent 68%);transform:translate(-50%,-50%);opacity:0;transition:opacity .5s;mix-blend-mode:screen}
@media(pointer:fine){#glow.on{opacity:1}}
.orb{position:absolute;border-radius:50%;filter:blur(60px);pointer-events:none;opacity:.55;animation:drift 13s ease-in-out infinite alternate}
.wave{display:block;width:100%;height:64px;margin-bottom:-1px}
h2 .shine{background:linear-gradient(100deg,var(--teal) 20%,#19c3a5 40%,var(--gold) 55%,var(--teal) 75%);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shineMove 5s linear infinite}
.dark h2 .shine{background-image:linear-gradient(100deg,var(--gold) 20%,#ffe9a8 45%,var(--aqua) 60%,var(--gold) 80%)}
@keyframes shineMove{to{background-position:-220% 0}}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:34px}
.stat{background:rgba(255,255,255,.07);border:1px solid rgba(45,212,191,.4);border-radius:20px;padding:22px 14px;text-align:center;position:relative;overflow:hidden}
.stat::after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 35%,rgba(255,255,255,.28) 50%,transparent 65%);transform:translateX(-130%);animation:sweep 4.6s infinite}
.stat b{font-size:clamp(30px,5vw,46px);color:var(--gold);display:block;line-height:1}
.stat span{font-family:Verdana,sans-serif;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#bfe6da}
.vgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:38px}
.vcard{position:relative;border-radius:24px;overflow:hidden;background:#041613;box-shadow:0 26px 60px rgba(0,0,0,.5);border:1px solid rgba(45,212,191,.35);transform-style:preserve-3d;transition:box-shadow .35s}
.vcard:hover{box-shadow:0 36px 80px rgba(45,212,191,.35)}
.vcard video{display:block;width:100%;aspect-ratio:9/16;object-fit:contain;background:#041613;cursor:pointer}
.vcard .vlab{position:absolute;left:0;right:0;bottom:0;padding:44px 16px 14px;color:#fff;background:linear-gradient(transparent,rgba(4,22,19,.92));font-family:Verdana,sans-serif;font-size:13px;font-weight:700;pointer-events:none}
.vcard .vlab small{display:block;font-weight:400;font-size:11px;color:#bfe6da;margin-top:3px}
.vbtn{position:absolute;top:12px;right:12px;z-index:3;width:46px;height:46px;border-radius:50%;border:1px solid rgba(255,255,255,.65);background:rgba(6,35,31,.72);backdrop-filter:blur(8px);color:#fff;font-size:15px;cursor:pointer;display:grid;place-items:center;transition:transform .25s,background .25s}
.vbtn:hover{transform:scale(1.12);background:rgba(14,124,107,.9)}
.vcard.paused .vbtn{background:rgba(242,193,78,.92);color:#06231f;animation:pulse 1.4s ease-in-out infinite alternate}
.vcard .ring{position:absolute;inset:0;border-radius:24px;pointer-events:none;box-shadow:inset 0 0 0 2px rgba(242,193,78,0);transition:box-shadow .4s}
.vcard.playing .ring{box-shadow:inset 0 0 0 2px rgba(45,212,191,.75),inset 0 0 42px rgba(45,212,191,.22)}
.vhint{display:inline-flex;gap:8px;align-items:center;background:rgba(45,212,191,.14);border:1px solid rgba(45,212,191,.45);color:#d9f7ee;font-family:Verdana,sans-serif;font-size:12px;padding:10px 16px;border-radius:12px;margin-top:20px}
@media(max-width:900px){.vgrid{grid-template-columns:1fr 1fr}.stats{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.vgrid{gap:12px}.vcard .vlab{font-size:11px;padding:34px 10px 10px}.vbtn{width:40px;height:40px;top:8px;right:8px}}
@media(prefers-reduced-motion:reduce){*{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}.reveal{opacity:1;transform:none}h1 .w span{transform:none}}
</style></head><body>
<div id="loader"><div class="loadlogo">__LOGO__<div class="sans" style="letter-spacing:.3em;font-size:11px;margin-top:12px">SHINE &amp; CARE</div></div></div>
<div id="progress"></div><div id="glow"></div>
<header><div class="logo">__LOGO__<span>Vanete Rocha<small>Shine &amp; Care Cleaning</small></span></div>
<nav><a href="#servicos">Serviços</a><a href="#resultados">Resultados</a><a href="#videos">Vídeos</a><a href="#como">Como funciona</a><a href="#marca">A marca</a></nav>
<button id="sound" aria-label="Som opcional">Som: desligado</button>
<a class="btn small" href="https://wa.me/18562200921?text=Oi%2C%20Vanete!%20Quero%20um%20or%C3%A7amento%20de%20limpeza%20residencial." target="_blank" rel="noopener">Pedir orçamento</a></header>

<div class="hero"><div class="bg" id="herobg"></div><div class="shade"></div><div class="aurora a1"></div><div class="aurora a2"></div><canvas id="sparks"></canvas>
<div class="floatcards"><div class="fcard"><img src="__IMG_fogao__" alt="Fogão limpo e brilhando após a limpeza"><b>Fogão entregue brilhando</b></div>
<div class="fcard"><img src="__IMG_banheira__" alt="Banheira branca e limpa"><b>Banheiro no detalhe</b></div></div>
<div class="hero-in"><div class="kicker">Limpeza residencial · Maple Shade, NJ e região</div>
<h1 id="title">Sua casa brilhando, do fogão ao piso.</h1>
<p>Regular cleaning, deep cleaning e move in / move out com o cuidado de quem trata cada casa como se fosse a própria. Você pede pelo WhatsApp, combina o dia e volta pra casa cheirosa, organizada e leve.</p>
<div class="hero-cta"><a class="btn magnet" href="https://wa.me/18562200921?text=Oi%2C%20Vanete!%20Quero%20um%20or%C3%A7amento%20de%20limpeza%20residencial." target="_blank" rel="noopener">Pedir orçamento no WhatsApp</a>
<a class="btn ghost magnet" href="#resultados">Ver resultados reais</a></div></div></div>

<div class="marquee"><div id="mq"></div></div>

<section id="servicos"><div class="wrap">
<div class="kicker reveal" style="color:var(--teal)">Serviços</div>
<h2 class="reveal">Cada canto da casa, <em>no capricho</em></h2>
<p class="lead reveal">Fotos e vídeos reais do trabalho da Vanete. Os serviços abaixo são a proposta da página e ela confirma os detalhes com você no orçamento, sem surpresa.</p>
<div class="grid" id="cards"></div></div></section>

<section class="dark" id="resultados"><div class="wrap">
<div class="kicker reveal">Resultado real no detalhe</div>
<h2 class="reveal">Arraste e veja <em>o capricho</em></h2>
<p class="lead reveal">Do detalhe das bocas brilhando ao fogão inteiro entregue: é esse padrão de capricho que seus clientes vão ver antes mesmo de chamar.</p>
<div class="ba reveal" id="ba"><img src="__IMG_detalhe-limpo__" alt="Detalhe do fogão limpo, com as bocas e a mesa brilhando">
<img class="after" src="__IMG_fogao__" alt="Fogão depois da limpeza, brilhando">
<span class="lab" style="left:16px">DETALHE</span><span class="lab" style="right:16px">RESULTADO</span>
<div class="line"></div><div class="knob">&lt;&gt;</div></div>
<div class="gal reveal" id="gal"></div>
</div></section>


<section class="dark" id="videos" style="position:relative;overflow:hidden">
<div class="orb" style="width:480px;height:480px;background:radial-gradient(circle,#2dd4bf,transparent 65%);top:-180px;left:-160px"></div>
<div class="orb" style="width:520px;height:520px;background:radial-gradient(circle,#f2c14e,transparent 65%);bottom:-220px;right:-180px;opacity:.3;animation-delay:-6s"></div>
<div class="wrap" style="position:relative;z-index:2">
<div class="kicker reveal">Vídeos reais do trabalho</div>
<h2 class="reveal">Veja a Vanete <span class="shine">trabalhando</span></h2>
<p class="lead reveal">Os 9 vídeos que ela mesma enviou, inteiros e sem corte. Eles ficam pausados: toque no play do vídeo que quiser ver. É esse capricho que a cliente nova vê antes de chamar no WhatsApp.</p>
<div><span class="vhint reveal">Vídeos pausados: toque no play pra assistir e toque de novo pra pausar</span></div>
<div class="stats reveal">
<div class="stat"><b data-count="9">0</b><span>vídeos reais</span></div>
<div class="stat"><b data-count="6">0</b><span>serviços na página</span></div>
<div class="stat"><b data-count="50" data-prefix="US$ ">0</b><span>estrutura completa</span></div>
<div class="stat"><b data-count="0" data-prefix="US$ ">0</b><span>de mensalidade</span></div>
</div>
<div class="vgrid" id="vgrid">
<figure class="vcard spot tilt reveal paused" style="transition-delay:0ms"><video muted loop playsinline preload="metadata" poster="__IMG_poster-mao-na-massa__" data-src="videos/mao-na-massa.mp4" aria-label="Vídeo real: A Vanete com a mão na massa"></video><button class="vbtn" aria-label="Reproduzir ou pausar vídeo: A Vanete com a mão na massa">▶</button><figcaption class="vlab">A Vanete com a mão na massa<small>Banheira esfregada no detalhe</small></figcaption><div class="ring"></div></figure>
<figure class="vcard spot tilt reveal paused" style="transition-delay:110ms"><video muted loop playsinline preload="metadata" poster="__IMG_poster-fogao-brilhando__" data-src="videos/fogao-brilhando.mp4" aria-label="Vídeo real: Fogão brilhando"></video><button class="vbtn" aria-label="Reproduzir ou pausar vídeo: Fogão brilhando">▶</button><figcaption class="vlab">Fogão brilhando<small>Depois da limpeza completa</small></figcaption><div class="ring"></div></figure>
<figure class="vcard spot tilt reveal paused" style="transition-delay:220ms"><video muted loop playsinline preload="metadata" poster="__IMG_poster-cozinha-em-acao__" data-src="videos/cozinha-em-acao.mp4" aria-label="Vídeo real: Cozinha em ação"></video><button class="vbtn" aria-label="Reproduzir ou pausar vídeo: Cozinha em ação">▶</button><figcaption class="vlab">Cozinha em ação<small>Bancada, fogão e micro-ondas</small></figcaption><div class="ring"></div></figure>
<figure class="vcard spot tilt reveal paused" style="transition-delay:0ms"><video muted loop playsinline preload="metadata" poster="__IMG_poster-banheira-branca__" data-src="videos/banheira-branca.mp4" aria-label="Vídeo real: Banheira branca de novo"></video><button class="vbtn" aria-label="Reproduzir ou pausar vídeo: Banheira branca de novo">▶</button><figcaption class="vlab">Banheira branca de novo<small>Banheiro entregue no capricho</small></figcaption><div class="ring"></div></figure>
<figure class="vcard spot tilt reveal paused" style="transition-delay:110ms"><video muted loop playsinline preload="metadata" poster="__IMG_poster-banheira-no-detalhe__" data-src="videos/banheira-no-detalhe.mp4" aria-label="Vídeo real: Detalhe que faz diferença"></video><button class="vbtn" aria-label="Reproduzir ou pausar vídeo: Detalhe que faz diferença">▶</button><figcaption class="vlab">Detalhe que faz diferença<small>Metais e cantos sem sujeira</small></figcaption><div class="ring"></div></figure>
<figure class="vcard spot tilt reveal paused" style="transition-delay:220ms"><video muted loop playsinline preload="metadata" poster="__IMG_poster-forno-no-capricho__" data-src="videos/forno-no-capricho.mp4" aria-label="Vídeo real: Forno no capricho"></video><button class="vbtn" aria-label="Reproduzir ou pausar vídeo: Forno no capricho">▶</button><figcaption class="vlab">Forno no capricho<small>Gordura removida por dentro e por fora</small></figcaption><div class="ring"></div></figure>
<figure class="vcard spot tilt reveal paused" style="transition-delay:0ms"><video muted loop playsinline preload="metadata" poster="__IMG_poster-piso-e-rodapes__" data-src="videos/piso-e-rodapes.mp4" aria-label="Vídeo real: Piso e rodapés"></video><button class="vbtn" aria-label="Reproduzir ou pausar vídeo: Piso e rodapés">▶</button><figcaption class="vlab">Piso e rodapés<small>Reflexo de casa bem cuidada</small></figcaption><div class="ring"></div></figure>
<figure class="vcard spot tilt reveal paused" style="transition-delay:110ms"><video muted loop playsinline preload="metadata" poster="__IMG_poster-quarto-organizado__" data-src="videos/quarto-organizado.mp4" aria-label="Vídeo real: Quarto organizado"></video><button class="vbtn" aria-label="Reproduzir ou pausar vídeo: Quarto organizado">▶</button><figcaption class="vlab">Quarto organizado<small>Ambiente leve pra descansar</small></figcaption><div class="ring"></div></figure>
<figure class="vcard spot tilt reveal paused" style="transition-delay:220ms"><video muted loop playsinline preload="metadata" poster="__IMG_poster-sala-e-mudanca__" data-src="videos/sala-e-mudanca.mp4" aria-label="Vídeo real: Sala pronta pra mudança"></video><button class="vbtn" aria-label="Reproduzir ou pausar vídeo: Sala pronta pra mudança">▶</button><figcaption class="vlab">Sala pronta pra mudança<small>Move in e move out sem stress</small></figcaption><div class="ring"></div></figure>
</div>
<p class="lead reveal" style="margin-top:30px;text-align:center">Gostou do que viu? <a href="https://wa.me/18562200921?text=Oi%2C%20Vanete!%20Vi%20seus%20v%C3%ADdeos%20e%20quero%20um%20or%C3%A7amento%20de%20limpeza." target="_blank" rel="noopener" style="color:var(--gold);font-weight:700">Chama a Vanete no WhatsApp</a> e pede seu orçamento.</p>
</div></section>

<section id="como"><div class="wrap">
<div class="kicker reveal" style="color:var(--teal)">Como funciona</div>
<h2 class="reveal">Do primeiro oi à <em>casa cheirosa</em></h2>
<div class="flow" id="flow"></div>
<div class="gsim reveal"><span class="badge">Simulação da estrutura completa</span>
<div class="gbar"><span aria-hidden="true">⌕</span><span id="gtext"></span><span class="caret"></span></div>
<div class="gres"><div class="site">vanete-rocha-limpeza.vercel.app</div>
<h4>Vanete Rocha Shine &amp; Care Cleaning | Limpeza residencial em Maple Shade, NJ</h4>
<p>Regular cleaning, deep cleaning e move in / move out com fotos reais do trabalho. Peça seu orçamento pelo WhatsApp e volte pra casa brilhando.</p></div></div>
<p class="lead reveal" style="margin-top:26px">Com a estrutura completa, quem procura limpeza em Maple Shade e região encontra a Vanete no Google, vê os resultados reais, chama no WhatsApp e agenda sem conversa longa. Avaliações trabalhando por ela, atendimento organizado e social media vendendo toda semana, mesmo enquanto ela está com a mão na massa.</p>
</div></section>

<section id="marca" style="background:var(--mint)"><div class="wrap">
<div class="kicker reveal" style="color:var(--teal)">Nome e logo criados pra você</div>
<h2 class="reveal">Uma marca com <em>o seu nome</em></h2>
<div class="brand"><div class="brandcard reveal">__LOGO__<h3>Vanete Rocha</h3><p>Shine &amp; Care Cleaning</p></div>
<div class="reveal"><p class="lead">Criamos o nome <b>Vanete Rocha Shine &amp; Care Cleaning</b> e essa logo da casinha com brilho dourado pensando no seu trabalho: brilho, cuidado e confiança, em inglês pra cliente americana entender de cara e com o seu nome na frente, porque é você quem entrega.</p>
<p class="lead" style="margin-top:16px">É uma proposta, Vanete: se amar, fica. Se quiser outro nome, outra cor ou outro desenho, a gente troca do seu jeito antes de ir ao ar.</p></div></div>

<div class="price reveal"><span class="badge">Mesma condição da sobrancelha</span>
<div class="big">US$ 50</div>
<p>Únicos, sem mensalidade, promoção até antes do Ano Novo. Pode dividir: 50% de entrada e 50% na entrega. Estrutura completa com página profissional, Google, WhatsApp organizado, domínio, hospedagem e suporte.</p>
<a class="btn magnet" href="https://wa.me/18562200921" target="_blank" rel="noopener">Falar com a Vanete</a></div>
</div></section>

<footer><div class="logo" style="justify-content:center">__LOGO__<span>Vanete Rocha<small>Shine &amp; Care Cleaning</small></span></div>
<p style="margin-top:16px;line-height:1.7">Limpeza residencial em Maple Shade, NJ e região<br>WhatsApp +1 (856) 220-0921</p></footer>
<a class="wa" href="https://wa.me/18562200921?text=Oi%2C%20Vanete!%20Quero%20um%20or%C3%A7amento%20de%20limpeza%20residencial." target="_blank" rel="noopener">WhatsApp</a>

<script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
setTimeout(()=>$('#loader').classList.add('gone'),650);setTimeout(()=>$('#loader').classList.add('gone'),2600);
const t=$('#title');t.innerHTML=t.textContent.split(' ').map((w,i)=>`<span class="w"><span style="animation-delay:${.15+i*.13}s">${w==='brilhando,'?'<em>'+w+'</em>':w}</span></span>`).join(' ');
const words=['Regular Cleaning','Deep Cleaning','Move In / Move Out','Cozinha no detalhe','Banheiros brilhando','Maple Shade, NJ','Orçamento no WhatsApp'];
$('#mq').innerHTML=[...words,...words].map(w=>`<span>${w} ✦</span>`).join('');
const services=[
['Regular Cleaning','Limpeza de manutenção pra casa sempre em ordem, semana após semana, sem você perder seu dia de folga.','__IMG_sala__','Toda semana'],
['Deep Cleaning','Limpeza profunda nos detalhes que acumulam: fogão, bancadas, rodapés e aqueles cantos esquecidos.','__IMG_fogao__','No detalhe'],
['Move In / Move Out','Casa pronta pra entrar ou pra entregar, limpa de ponta a ponta na mudança.','__IMG_move__','Mudança'],
['Cozinha completa','Bancada, pia, fogão e eletros brilhando, do jeito que aparece nas fotos reais aqui da página.','__IMG_bancada__','Brilho real'],
['Banheiros','Banheira, vaso, espelho e piso no capricho, com aquele cheiro de casa cuidada.','__IMG_banheiro__','Capricho'],
['Quartos e sala','Piso limpo, cama arrumada e ambiente leve pra descansar de verdade.','__IMG_quarto__','Conforto']];
$('#cards').innerHTML=services.map((s,i)=>`<article class="card spot tilt reveal" style="transition-delay:${i*90}ms"><div class="ph"><img loading="lazy" src="${s[2]}" alt="${s[0]}: foto real do trabalho da Vanete"></div><div class="tx"><span class="tag">${s[3]}</span><h3>${s[0]}</h3><p>${s[1]}</p></div></article>`).join('');
const gal=[['__IMG_hero__','Cozinha entregue, pronta pra usar'],['__IMG_piso__','Piso brilhando no reflexo'],['__IMG_banheira__','Banheira branca de novo'],['__IMG_trabalho__','A Vanete com a mão na massa'],['__IMG_micro__','Até dentro do micro-ondas'],['__IMG_quarto__','Quarto arrumado e leve']];
$('#gal').innerHTML=gal.map(g=>`<figure><img loading="lazy" src="${g[0]}" alt="${g[1]}"><figcaption>${g[1]}</figcaption></figure>`).join('');
const steps=[['Você chama no WhatsApp','Conta o tamanho da casa e o tipo de limpeza que precisa.'],['Orçamento sem surpresa','A Vanete confirma valor, dia e o que está incluído.'],['Dia da limpeza','Ela chega com o capricho que você viu nas fotos reais.'],['Casa brilhando','Você volta pra casa cheirosa, organizada e leve.']];
$('#flow').innerHTML=steps.map((s,i)=>`<div class="step reveal" style="transition-delay:${i*110}ms"><b class="num">0${i+1}</b><h3>${s[0]}</h3><p>${s[1]}</p></div>`).join('');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
$$('.reveal').forEach(el=>io.observe(el));setTimeout(()=>$$('.reveal').forEach(el=>el.classList.add('in')),4200);
addEventListener('scroll',()=>{const h=document.documentElement;$('#progress').style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+'%';
$('#herobg').style.transform=`translateY(${h.scrollTop*.22}px)`},{passive:true});
$$('.tilt').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
c.style.setProperty('--mx',x*100+'%');c.style.setProperty('--my',y*100+'%');
c.style.transform=`perspective(900px) rotateY(${(x-.5)*10}deg) rotateX(${(.5-y)*10}deg) translateY(-5px)`});
c.addEventListener('pointerleave',()=>c.style.transform='')});
$$('.magnet').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();
b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});
b.addEventListener('pointerleave',()=>b.style.transform='')});
const ba=$('#ba');function setBA(e){const r=ba.getBoundingClientRect();const x=(e.touches?e.touches[0].clientX:e.clientX);
ba.style.setProperty('--pos',Math.max(4,Math.min(96,(x-r.left)/r.width*100))+'%')}
ba.addEventListener('pointerdown',e=>{setBA(e);const mv=ev=>setBA(ev);addEventListener('pointermove',mv);
addEventListener('pointerup',()=>removeEventListener('pointermove',mv),{once:true})});
let p=52,dir=1;const baAnim=setInterval(()=>{p+=dir*.55;if(p>74||p<30)dir*=-1;ba.style.setProperty('--pos',p+'%')},30);
ba.addEventListener('pointerdown',()=>clearInterval(baAnim),{once:true});
const gq='house cleaning Maple Shade NJ';let gi=0,gd=1;
setInterval(()=>{gi+=gd;if(gi>=gq.length){gd=-1;gi=gq.length}if(gi<=0){gd=1;gi=0}$('#gtext').textContent=gq.slice(0,gi)},130);
const cv=$('#sparks'),ctx=cv.getContext('2d');let W,H,ps=[];
function size(){W=cv.width=cv.offsetWidth;H=cv.height=cv.offsetHeight;
ps=Array.from({length:70},()=>({x:Math.random()*W,y:Math.random()*H,r:Math.random()*2.2+.6,s:Math.random()*.7+.25,o:Math.random()*.7+.2}))}
size();addEventListener('resize',size);
(function draw(){ctx.clearRect(0,0,W,H);ps.forEach(p=>{p.y-=p.s;if(p.y<-4){p.y=H+4;p.x=Math.random()*W}
ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,7);ctx.fillStyle=`rgba(242,193,78,${p.o})`;ctx.shadowBlur=12;ctx.shadowColor='#f2c14e';ctx.fill()});
requestAnimationFrame(draw)})();
let audio=null,on=false;$('#sound').onclick=()=>{on=!on;$('#sound').textContent='Som: '+(on?'ligado':'desligado');
if(on){audio=audio||new(window.AudioContext||window.webkitAudioContext)();const o=audio.createOscillator(),g=audio.createGain();
o.frequency.value=880;g.gain.setValueAtTime(.06,audio.currentTime);g.gain.exponentialRampToValueAtTime(.0001,audio.currentTime+.7);
o.connect(g).connect(audio.destination);o.start();o.stop(audio.currentTime+.7)}};

/* vídeos: pausados por padrão; só tocam no play da pessoa e pausam fora da tela */
const vcards=$$('.vcard');
vcards.forEach(card=>{const v=card.querySelector('video'),b=card.querySelector('.vbtn');
card.dataset.user='0';
function setBtn(){const p=v.paused;b.textContent=p?'▶':'❚❚';card.classList.toggle('paused',p);card.classList.toggle('playing',!p)}
v.addEventListener('play',setBtn);v.addEventListener('pause',setBtn);
function toggle(){if(v.paused){card.dataset.user='0';if(!v.src)v.src=v.dataset.src;v.play().catch(()=>{})}else{card.dataset.user='1';v.pause()}}
b.addEventListener('click',e=>{e.stopPropagation();toggle()});
v.addEventListener('click',toggle);setBtn()});
const vio=new IntersectionObserver(es=>es.forEach(e=>{const card=e.target,v=card.querySelector('video');
if(e.isIntersecting){if(!v.src){v.src=v.dataset.src;v.load()}}
else if(!v.paused)v.pause()}),{threshold:.05,rootMargin:'320px 0px'});
vcards.forEach(c=>vio.observe(c));
/* contadores */
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);
const el=e.target,end=+el.dataset.count,pre=el.dataset.prefix||'';let t0=null;
function tick(ts){t0=t0||ts;const k=Math.min(1,(ts-t0)/1400);el.textContent=pre+Math.round(end*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(tick)}
requestAnimationFrame(tick)}),{threshold:.5});
$$('[data-count]').forEach(el=>cio.observe(el));
/* brilho que segue o cursor no desktop */
const glow=$('#glow');
addEventListener('pointermove',e=>{glow.style.left=e.clientX+'px';glow.style.top=e.clientY+'px';glow.classList.add('on')},{passive:true});
/* parallax suave das orbes */
addEventListener('scroll',()=>{const y=scrollY;$$('.orb').forEach((o,i)=>o.style.translate=`0 ${(y*.06*(i+1))%90}px`)},{passive:true});
</script></body></html>'''
logo='''<svg viewBox="0 0 64 64" role="img" aria-label="Logo Vanete Rocha Shine and Care Cleaning"><path d="M8 34 32 12l24 22v20a4 4 0 0 1-4 4H38V40H26v18H12a4 4 0 0 1-4-4z" fill="#2dd4bf"/><path d="M47 6l2.2 6.8L56 15l-6.8 2.2L47 24l-2.2-6.8L38 15l6.8-2.2z" fill="#f2c14e"/><path d="M18 50c5-7 11-10 14-10-1 6-5 11-12 12" fill="#d9f7ee" opacity=".9"/></svg>'''
html=html.replace('__LOGO__',logo)
for f in (root/'fotos').glob('*.jpg'):
    uri='data:image/jpeg;base64,'+base64.b64encode(f.read_bytes()).decode()
    html=html.replace(f'__IMG_{f.stem}__',uri)
assert '__IMG_' not in html, 'missing image'
(root/'index.html').write_text(html,encoding='utf-8')
print('index.html',len(html))
