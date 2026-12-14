#!/usr/bin/env python3
"""Build the home page: index.html and css/home.css.

The hero ("the fracture") is a scroll-driven CSS animation. Each animated element runs its own
keyframes against the scroll position of the pinned hero, so there are a hundred or so keyframe
blocks. Below the hero the page turns light and plain: the apps people can use come first, in each
app's own colours and words (the words follow each app's playbook in Marketing MCP), then the two
tools for teams, then how we work. They are generated here instead of written by hand: edit this file,
then run it from the repository root and commit the two files it writes.

    python3 tools/build-home.py

Images live in img/home/. The stone, magma, quarry and fragment images were generated with
Nano Banana 3 for this page.

How the page behaves:
  * Browsers with scroll-driven animations (animation-timeline) get the full sequence.
  * Browsers without them, and anyone who asks for reduced motion, get a still: the hero shows its
    finished frame. This needs no JavaScript.
  * The hero is short on purpose (about four screens of scrolling) and its first frame carries a
    "See our apps" link, so nobody has to watch the stone break to find out what we make.
"""
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OR = '#FF4F1F'
IMG = '/img/home/'
random.seed(11)  # the shard and fragment paths are random; a fixed seed keeps every build identical


def kf(name, stops):
    return '@keyframes ' + name + '{' + ''.join(p + '{' + d + '}' for p, d in stops) + '}\n'


def r(a, b):
    return round(random.uniform(a, b), 1)


# ---------------------------------------------------------------- the light page below the hero
# Plain CSS (no f-string): warm paper, a soft serif for headlines, big type, one card per app.
LIGHT_CSS = '''
.light{position:relative;z-index:2;margin-top:-36px;border-radius:36px 36px 0 0;background:#FBF7F0;color:#1D1B18;color-scheme:light;font-size:18px;line-height:1.6}
.light h2,.light h3,.contact h2{font-family:Fraunces,Georgia,"Times New Roman",serif;font-weight:600;letter-spacing:-0.02em;line-height:1.08;text-wrap:balance}
.light p{text-wrap:pretty}
.wrap{max-width:1160px;margin:0 auto;padding:0 24px}
.kicker{margin:0 0 18px;font-size:15px;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#C2410C}
.hello{padding:clamp(88px,12vw,150px) 0 clamp(48px,7vw,84px);text-align:center}
.hello h2{margin:0 auto 26px;max-width:15ch;font-size:clamp(44px,7.2vw,96px)}
.hello .lede{margin:0 auto;max-width:36em;font-size:clamp(19px,1.9vw,23px);color:#4A453D}

.apps{display:grid;gap:28px;padding-bottom:clamp(72px,9vw,120px)}
.app{position:relative;overflow:hidden;border-radius:36px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center;gap:clamp(20px,4vw,56px);padding:clamp(28px,5vw,64px) clamp(24px,5vw,64px) 0;background:var(--bg);color:var(--fg,#1D1B18)}
.app .copy{padding-bottom:clamp(28px,5vw,64px)}
.app.flip .copy{order:2}
.tag{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin:0 0 18px;font-size:16px;color:var(--soft,#5B554B)}
.tag b{padding:6px 14px;border-radius:999px;background:var(--chip,#1D1B18);color:var(--chip-fg,#FBF7F0);font-weight:700}
.app h3{margin:0 0 18px;font-size:clamp(36px,4.6vw,60px)}
.app .say{margin:0 0 22px;max-width:30em;font-size:clamp(18px,1.6vw,20px);color:var(--soft,#3F3A33)}
.good{margin:0 0 30px;padding:0;list-style:none;display:grid;gap:10px;font-size:17px}
.good li{display:flex;gap:12px;align-items:baseline}
.good li::before{content:"";flex:none;width:9px;height:9px;border-radius:50%;background:var(--dot,#C2410C);translate:0 -1px}
.get{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px}
.go{display:inline-block;padding:16px 26px;border-radius:999px;background:var(--chip,#1D1B18);color:var(--chip-fg,#FBF7F0);font-size:17px;font-weight:700;text-decoration:none;transition:transform .15s}
.go:hover{transform:translateY(-2px)}
.get .more{padding:10px 0;font-weight:600;color:inherit}
.get .note{flex-basis:100%;margin:0;font-size:15px;color:var(--soft,#5B554B)}
.soon{display:inline-block;padding:9px 16px;border-radius:999px;border:1.5px solid currentColor;font-size:15px;font-weight:600;opacity:0.8}
.phones{align-self:end;display:flex;justify-content:center;align-items:flex-start;gap:clamp(12px,2vw,24px);height:clamp(380px,44vw,560px);padding:0 4px}
.phones img{display:block;width:min(46%,270px);height:auto;border-radius:clamp(22px,2.6vw,34px);border:5px solid var(--bezel,#1D1B18);box-shadow:0 30px 60px -20px rgba(40,30,10,0.45)}
.phones img+img{margin-top:clamp(36px,5vw,72px)}
.woven{--bg:#EFE4D0}
.moedim{--bg:linear-gradient(170deg,#D9E7F8 0%,#EADFCB 100%);--chip:#2A2550;--dot:#B7791F;--bezel:#2A2550}
.lookup{--bg:radial-gradient(ellipse 90% 80% at 80% 10%,#22386F 0%,#0C1533 70%);--fg:#F1F4FF;--soft:#C3CCEA;--chip:#F1F4FF;--chip-fg:#0C1533;--dot:#8DE3A6;--bezel:#060B1E}
.tiltwake{--bg:#E6E1FB;--chip:#3F33C8;--dot:#D6336C;--bezel:#241E6B}

.teams{padding:clamp(72px,9vw,120px) 0;background:#F3ECDF}
.teams h2,.how h2{margin:0 0 16px;font-size:clamp(34px,4.6vw,58px)}
.teams .lede{margin:0 0 44px;max-width:34em;color:#4A453D}
.duo{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:28px}
.tool{overflow:hidden;border-radius:28px;background:#FFFDF9;border:1px solid #E6DCCB}
.tool img{display:block;width:100%;height:auto;aspect-ratio:16/8;object-fit:cover}
.tool div{padding:28px clamp(22px,3vw,34px) 34px}
.tool .tag b{background:#1D1B18}
.tool h3{margin:0 0 12px;font-size:clamp(26px,2.8vw,34px)}
.tool p:last-child{margin:0;color:#4A453D}

.how{padding:clamp(72px,9vw,120px) 0}
.how h2{margin-bottom:44px}
.three{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:36px 40px}
.three article{padding-top:22px;border-top:3px solid #1D1B18}
.three article:nth-child(2){border-color:#FF4F1F}
.three h3{margin:0 0 12px;font-size:clamp(24px,2.4vw,30px)}
.three p{margin:0;color:#4A453D}

.contact{position:relative;z-index:2;padding:clamp(88px,11vw,140px) 24px clamp(72px,9vw,110px);text-align:center;background:#FF4F1F;color:#1F0A02}
.contact h2{margin:0 auto 18px;font-size:clamp(48px,8vw,104px)}
.contact .lede{margin:0 auto 34px;max-width:30em;font-size:clamp(19px,1.9vw,22px);line-height:1.5}
.contact .mail{display:inline-block;background:#1D1B18;color:#FBF7F0;text-decoration:none;font-weight:700;font-size:clamp(17px,1.8vw,20px);padding:18px 30px;border-radius:999px}
.contact .note{margin:18px 0 0;font-size:16px;color:#4A1808}
.foot{position:relative;z-index:2;padding:40px 24px;display:flex;flex-wrap:wrap;align-items:center;gap:16px 32px;font-size:15px;color:#A39E94;background:#0A0A0B}
.foot .brand{font-weight:700;color:#F2EEE6}
.foot nav{display:flex;flex-wrap:wrap;gap:8px 22px}
.foot nav a{padding:10px 0;text-decoration:none}
.foot nav a:hover{color:#F2EEE6}
.foot .social{margin-left:auto;display:flex;gap:4px}
.foot .social a{display:grid;place-items:center;width:44px;height:44px;border-radius:50%}
.foot .social a:hover{color:#F2EEE6;background:#1C1A18}
.foot small{width:100%;font-size:13px;color:#8A857B}
@media (max-width:480px){.products-link{display:none}}
@media (max-width:820px){
.light{font-size:17px;border-radius:28px 28px 0 0;margin-top:-28px}
.wrap{padding:0 16px}
.app{grid-template-columns:minmax(0,1fr);border-radius:28px;gap:8px}
.app .copy{padding-bottom:20px}
.app.flip .copy{order:0}
.phones{height:min(92vw,440px)}
.phones img{width:min(47%,230px)}
.go{width:100%;text-align:center}
}
'''


# ---------------------------------------------------------------- base styles
EXTRUDE = ', '.join(f'{i * 0.0062:.4f}em {i * 0.0062:.4f}em 0 #{max(0x8C - i * 7, 0x30):02X}{max(0x85 - i * 7, 0x2C):02X}{max(0x78 - i * 7, 0x28):02X}' for i in range(1, 13)) + ', 0.1em 0.16em 0.3em rgba(0,0,0,0.7)'
css = f'''/* Generated by tools/build-home.py. Edit that file, not this one. */
*,*::before,*::after{{box-sizing:border-box}}
html{{background:#0A0A0B;color-scheme:dark}}
body{{margin:0;background:#0A0A0B;color:#F2EEE6;font-family:Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}
:focus-visible{{outline:2px solid {OR};outline-offset:3px}}
.sr-only{{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}}
.page{{overflow-x:clip}}
:root{{--stone:url({IMG}stone.jpg);--magma:url({IMG}magma.jpg)}}
.stage{{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden}}
.word{{font-family:Archivo,sans-serif;font-weight:900;font-size:var(--fs);line-height:1.1;letter-spacing:-0.045em;white-space:nowrap}}
.layer{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.base{{color:#CFC8BA;text-shadow:{EXTRUDE}}}
.tex{{color:transparent;background:var(--stone) 0 0/520px auto,linear-gradient(180deg,#FFFCF5 0%,#E4DCCD 46%,#A39B8E 100%);background-blend-mode:multiply;-webkit-background-clip:text;background-clip:text}}
.glow{{color:#FF6A2A;text-shadow:0 0 8px #FF4F1F,0 0 30px #FF7A2F,0 0 90px rgba(255,79,31,0.85)}}
.magma{{color:transparent;background:var(--magma) 0 0/460px auto;-webkit-background-clip:text;background-clip:text}}
.stone-text{{color:transparent;background:var(--stone) 0 0/420px auto,linear-gradient(180deg,#FFFCF5 0%,#D9D1C2 60%,#9C9488 100%);background-blend-mode:multiply;-webkit-background-clip:text;background-clip:text}}
.t{{animation-duration:1ms;animation-timing-function:linear;animation-fill-mode:both;animation-timeline:--pin;animation-range:contain 0% contain 100%}}
.pin{{view-timeline-name:--pin}}
.fill{{animation:fill 1ms linear both;animation-timeline:view();animation-range:entry 30% cover 60%}}
.rise{{animation:rise 1ms linear both;animation-timeline:view();animation-range:entry 0% cover 30%}}
@keyframes fill{{from{{background-position:100% 0}}to{{background-position:0 0}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(56px)}}to{{opacity:1;transform:none}}}}

.hero{{height:460vh;--poster:0.97}}
.hero .stage{{background:#0A0A0B;--fs:min(11.6vw,19vh);--top:12%;--rv:var(--fs)}}
.quarry{{position:absolute;inset:-4%;background:url({IMG}quarry.jpg) 50% 46%/cover no-repeat;transform-origin:50% 44%}}
.frag{{position:absolute;top:50%;translate:-50% -50%;height:auto}}
.fg{{position:absolute;translate:-50% -50%;height:auto;filter:blur(var(--b)) drop-shadow(0 30px 40px rgba(0,0,0,0.6))}}
.nav{{position:absolute;left:0;right:0;top:0;z-index:20;padding:18px 24px;display:flex;align-items:center;gap:8px 24px;color:#F2EEE6}}
.nav a{{padding:12px 0;font-size:14px;font-weight:600;text-decoration:none}}
.nav .brand{{margin-right:auto;font-size:16px;font-weight:700}}
.nav .cta{{padding:12px 20px;border-radius:999px;background:{OR};color:#150500}}
.cap{{position:absolute;left:24px;bottom:28px;z-index:12;max-width:470px}}
.cap p{{margin:0}}
.cap .k{{margin-bottom:8px;font-size:14px;font-weight:700;letter-spacing:0.08em;text-transform:uppercase;color:{OR}}}
.cap .l{{font-size:clamp(17px,1.5vw,20px);line-height:1.5;color:#E6E1D6}}
.cap .see{{display:inline-block;margin-top:18px;padding:13px 22px;border-radius:999px;background:#F2EEE6;color:#0A0A0B;font-size:15px;font-weight:700;text-decoration:none}}
.hint{{position:absolute;right:24px;bottom:36px;z-index:12;margin:0;font-size:15px;color:#C9C4B9}}
.endline{{position:absolute;left:24px;right:24px;bottom:9%;z-index:12;margin:0;text-align:center;font-family:Fraunces,Georgia,serif;font-weight:500;font-size:clamp(22px,2.6vw,36px);line-height:1.25;color:#F2EEE6}}
.endline span{{display:block;margin-top:10px;font-family:Inter,system-ui,sans-serif;font-size:15px;font-weight:600;color:#C9C4B9}}
'''

css += LIGHT_CSS

# ---------------------------------------------------------------- the fracture geometry
cuts = [(21, 25, 19), (33, 29, 36), (46, 50, 43), (58, 54, 61), (69, 73, 66), (80, 77, 83)]
ys = [56, 44, 58, 42, 55, 46]
edgeL, edgeR = ((-5, -5, -5), 48), ((105, 105, 105), 52)
cutlist = [edgeL] + list(zip(cuts, ys)) + [edgeR]
shards = ''
for s in range(7):
    (L, ly), (R, ry) = cutlist[s], cutlist[s + 1]
    centre = (L[1] + R[1]) / 2
    for half in (0, 1):
        if half == 0:
            poly = f'polygon({L[0]}% -15%, {R[0]}% -15%, {R[1]}% {ry}%, {L[1]}% {ly}%)'
        else:
            poly = f'polygon({L[1]}% {ly}%, {R[1]}% {ry}%, {R[2]}% 115%, {L[2]}% 115%)'
        k = s * 2 + half
        gx, gy = (s - 3) * 2, (-1.6 if half == 0 else 1.6)
        dx = (centre - 50) * 0.85 + r(-8, 8)
        dy = (-1 if half == 0 else 1) * r(24, 46)
        dz = r(40, 320)
        rx, ry_, rz = r(-50, 50), r(-50, 50), r(-30, 30)
        ex = f'translate3d({dx:.1f}vw,{dy:.1f}vh,{dz:.0f}px) rotateX({rx}deg) rotateY({ry_}deg) rotate({rz}deg)'
        far = f'translate3d({dx * 1.35:.1f}vw,{dy * 1.3:.1f}vh,{dz:.0f}px) rotateX({rx * 1.5:.0f}deg) rotateY({ry_ * 1.5:.0f}deg) rotate({rz * 1.6:.0f}deg)'
        half_way = f'translate3d({dx * 0.45:.1f}vw,{dy * 0.45:.1f}vh,{dz * 0.5:.0f}px) rotateX({rx * 0.4:.0f}deg) rotateY({ry_ * 0.4:.0f}deg) rotate({rz * 0.4:.0f}deg)'
        css += kf(f'hS{k}', [
            ('0%,8%', 'transform:none;opacity:1'),
            ('11%', f'transform:translate({gx * 0.4:.1f}px,{gy * 0.5:.1f}px);opacity:1'),
            ('14%', f'transform:translate({gx * 1.2:.1f}px,{gy * 1.4:.1f}px);opacity:1'),
            ('16%', f'transform:translate({gx * 2:.1f}px,{gy * 2.2:.1f}px);opacity:1'),
            ('30%', f'transform:{ex};opacity:1'),
            ('38%,70%', f'transform:{far};opacity:0'),
            ('76%', f'transform:{half_way};opacity:1'),
            ('82%,100%', f'transform:translate({gx:.1f}px,{gy:.1f}px);opacity:1'),
        ])
        shards += (f'<div class="t layer" style="clip-path: {poly}; animation-name: hS{k}">'
                   f'<div class="layer base">DISRUPTIONS</div><div class="layer tex">DISRUPTIONS</div></div>\n')
crack = ''.join(f'<polyline points="{t + (m - t) * 0.12:.1f},12 {m},{y} {b - (b - m) * 0.12:.1f},88" vector-effect="non-scaling-stroke"/>' for (t, m, b), y in zip(cuts, ys))
crack += '<polyline points="17,49 ' + ' '.join(f'{m},{y}' for (t, m, b), y in zip(cuts, ys)) + ' 83,51" vector-effect="non-scaling-stroke"/>'

# ---------------------------------------------------------------- hero keyframes (percent of the hero's scroll)
css += kf('hCam', [('0%', 'transform:rotateY(-14deg) rotateX(12deg) scale(1)'), ('9%', 'transform:none'), ('28%', 'transform:scale(1)'), ('40%,68%', 'transform:scale(2.6)'), ('82%,100%', 'transform:translateY(-5%) scale(0.88)')])
css += kf('hSheen', [('0%', 'background-position:170% 0'), ('9%,100%', 'background-position:-70% 0')])
css += kf('hBri', [('0%,28%', 'opacity:1'), ('37%,70%', 'opacity:0'), ('80%,100%', 'opacity:1')])
css += kf('hCore', [('0%,8%', 'opacity:0'), ('12%', 'opacity:0.8'), ('16%,19%', 'opacity:1'), ('27%,74%', 'opacity:0'), ('84%', 'opacity:1'), ('100%', 'opacity:0.9')])
css += kf('hCrack', [('0%,7%', 'clip-path:inset(-30% 50% -30% 50%);opacity:1'), ('13%,14.5%', 'clip-path:inset(-30% -5% -30% -5%);opacity:1'), ('16.5%,100%', 'clip-path:inset(-30% -5% -30% -5%);opacity:0')])
css += kf('hFlash', [('0%,15.4%', 'opacity:0'), ('16.4%', 'opacity:0.92'), ('23%,100%', 'opacity:0')])
css += kf('hHeat', [('0%,8%', 'opacity:0'), ('16%,22%', 'opacity:1'), ('40%,74%', 'opacity:0.25'), ('86%,100%', 'opacity:0.7')])
shake = [('0%,8%', 'transform:none')]
for i, p in enumerate([9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]):
    a = min(1 + i * 1.1, 9) if p < 17 else max(9 - (p - 17) * 2.2, 0)
    shake.append((f'{p}%', f'transform:translate({random.choice([-1, 1]) * a:.1f}px,{random.choice([-1, 1]) * a * 0.7:.1f}px)'))
shake += [('22%,53%', 'transform:none'), ('54%', 'transform:translate(-7px,5px)'), ('55%', 'transform:translate(6px,-4px)'), ('56%', 'transform:translate(-3px,2px)'), ('57%,100%', 'transform:none')]
css += kf('hShake', shake)
embers = ''
for i in range(44):
    x = r(14, 86)
    start = r(15.8, 17.2)
    life = r(9, 22)
    dx, dy = r(-55, 55), r(-55, 30)
    size = random.choice([2, 2, 3, 3, 4, 5])
    css += kf(f'hE{i}', [(f'0%,{start}%', 'opacity:0;transform:none'), (f'{start + 0.6:.1f}%', 'opacity:1;transform:none'), (f'{min(start + life, 99):.1f}%,100%', f'opacity:0;transform:translate({dx}vw,{dy}vh)')])
    embers += f'<span class="t" style="position: absolute; left: {x}%; top: {r(-30, 30)}px; width: {size}px; height: {size}px; border-radius: 50%; background: #FFC48A; box-shadow: 0 0 {size * 3}px #FF6A2A; animation-name: hE{i}"></span>'

# quarry backdrop, magma flow and the stone fragments
css += kf('hBg', [('0%', 'transform:scale(1.04) translateY(1.5%)'), ('9%', 'transform:scale(1.07) translateY(1%)'), ('16%', 'transform:scale(1.09) translateY(0.6%)'), ('40%,68%', 'transform:scale(1.55) translateY(-3%)'), ('84%,100%', 'transform:scale(1.1) translateY(0)')])
css += kf('hBgDim', [('0%,8%', 'opacity:0.38'), ('16.5%', 'opacity:0'), ('24%', 'opacity:0.25'), ('40%,68%', 'opacity:0.5'), ('86%,100%', 'opacity:0.22')])
css += kf('hFlow', [('0%', 'background-position:0 0'), ('100%', 'background-position:640px -260px')])
FRAG_W = [250, 241, 237, 296, 249, 269, 269, 281, 261, 242, 219, 243, 251, 205, 289, 262]
frag_in = ''
for i in range(12):
    x = 14 + i * (72 / 11) + r(-3, 3)
    dx = (x - 50) * 0.95 + r(-10, 10)
    dy = random.choice([-1, 1]) * r(18, 44)
    dz = r(80, 460)
    rx, ry_, rz = r(-80, 80), r(-80, 80), r(-120, 120)
    size = random.choice([70, 90, 110, 130, 150, 170])
    out = f'translate3d({dx:.1f}vw,{dy:.1f}vh,{dz:.0f}px) rotateX({rx}deg) rotateY({ry_}deg) rotate({rz}deg)'
    far = f'translate3d({dx * 1.45:.1f}vw,{dy * 1.4:.1f}vh,{dz * 1.2:.0f}px) rotateX({rx * 1.6:.0f}deg) rotateY({ry_ * 1.6:.0f}deg) rotate({rz * 1.5:.0f}deg)'
    back = f'translate3d({dx * 0.4:.1f}vw,{dy * 0.4:.1f}vh,{dz * 0.4:.0f}px) rotate({rz * 0.4:.0f}deg)'
    css += kf(f'hF{i}', [('0%,15.8%', 'opacity:0;transform:scale(0.15)'),
                         ('16.6%', f'opacity:1;transform:translate3d({dx * 0.12:.1f}vw,{dy * 0.12:.1f}vh,0) scale(0.7)'),
                         ('30%', f'opacity:1;transform:{out}'),
                         ('37%,71%', f'opacity:0;transform:{far}'),
                         ('76%', f'opacity:1;transform:{back} scale(0.8)'),
                         ('81%,100%', 'opacity:0;transform:scale(0.1)')])
    # sized against the lettering (--fs is about 163px on a laptop) so phones get smaller pieces
    frag_in += f'<img class="t frag" src="{IMG}frag{i}.webp" alt="" width="{FRAG_W[i]}" height="360" decoding="async" style="left: {x:.1f}%; width: max(34px, calc(var(--fs) * {size / 163:.2f})); animation-name: hF{i}">'
frag_fg = ''
for j, (x, y, sz, a, blur) in enumerate([(9, 30, 300, 38, 3), (88, 62, 340, 44, 4), (16, 74, 260, 50, 2), (84, 22, 280, 56, 3)]):
    dx = (-1 if x < 50 else 1) * r(14, 22)
    dy = (-1 if y < 50 else 1) * r(8, 16)
    css += kf(f'hP{j}', [(f'0%,{a}%', 'opacity:0;transform:scale(0.35) rotate(0deg)'),
                         (f'{a + 6}%', f'opacity:0.95;transform:translate({dx * 0.4:.1f}vw,{dy * 0.4:.1f}vh) scale(1) rotate({r(-30, 30)}deg)'),
                         (f'{min(a + 13, 69)}%,100%', f'opacity:0;transform:translate({dx:.1f}vw,{dy:.1f}vh) scale(2.4) rotate({r(-80, 80)}deg)')])
    frag_fg += f'<img class="t fg" src="{IMG}frag{12 + j}.webp" alt="" width="{FRAG_W[12 + j]}" height="360" decoding="async" style="left: {x}%; top: {y}%; width: clamp({sz * 0.45:.0f}px, {sz / 14.4:.1f}vw, {sz}px); --b: {blur}px; animation-name: hP{j}">'

css += kf('hA', [('0%,33%', 'opacity:0;transform:scale(0.3);filter:blur(14px)'), ('42%,64%', 'opacity:1;transform:none;filter:blur(0)'), ('69%,100%', 'opacity:0;transform:translateY(-20px);filter:blur(0)')])
css += kf('hHabit', [('0%,37%', 'opacity:0;transform:scale(0.5);filter:blur(10px)'), ('44%,50%', 'opacity:1;transform:none;filter:blur(0)'), ('54%,100%', 'opacity:0;transform:translateY(-12px);filter:blur(0)')])
css += kf('hStrike', [('0%,45%', 'transform:scaleX(0);opacity:1'), ('50%,51%', 'transform:scaleX(1);opacity:1'), ('54%,100%', 'transform:scaleX(1);opacity:0')])
css += kf('hYou', [('0%,52%', 'opacity:0;transform:scale(2.6)'), ('55%', 'opacity:1;transform:scale(0.94)'), ('57%,64%', 'opacity:1;transform:none'), ('69%,100%', 'opacity:0;transform:scale(1.1)')])
css += kf('hRing', [('0%,53%', 'width:0;height:0;opacity:0'), ('54%', 'width:2vmin;height:2vmin;opacity:1'), ('64%,100%', 'width:160vmin;height:160vmin;opacity:0')])
css += kf('hCap', [('0%,6%', 'opacity:1;visibility:visible'), ('12%,100%', 'opacity:0;visibility:hidden')])
css += kf('hHint', [('0%', 'opacity:1'), ('4%,100%', 'opacity:0')])
css += kf('hEnd', [('0%,84%', 'opacity:0;transform:translateY(20px)'), ('91%,100%', 'opacity:1;transform:none')])
big = 'font-family: Archivo, sans-serif; font-weight: 900; font-size: calc(var(--rv) * 0.86); line-height: 1.1; letter-spacing: -0.04em'

hero = f'''<section id="top" class="hero pin" aria-labelledby="hero-title">
<div class="stage">
<div class="t quarry" aria-hidden="true" style="animation-name: hBg"></div>
<div class="t" aria-hidden="true" style="position: absolute; inset: 0; background: #0A0A0B; animation-name: hBgDim"></div>
<div aria-hidden="true" style="position: absolute; inset: 0; background: radial-gradient(ellipse 70% 60% at 50% 42%, transparent 0%, rgba(10,10,11,0.55) 70%, #0A0A0B 100%), linear-gradient(180deg, rgba(10,10,11,0.7) 0%, transparent 22%, transparent 70%, #0A0A0B 100%)"></div>
<div class="t" aria-hidden="true" style="position: absolute; left: 50%; top: calc(var(--top) + var(--fs) * 1.6); width: 130vmin; height: 90vmin; translate: -50% -50%; border-radius: 50%; background: radial-gradient(ellipse, rgba(255,79,31,0.34), transparent 62%); animation-name: hHeat"></div>
<h1 id="hero-title" class="sr-only">Brilliant Disruptions</h1>
<div class="t" aria-hidden="true" style="position: absolute; inset: 0; perspective: 1100px; animation-name: hShake">
<div class="t" style="position: absolute; left: 0; right: 0; top: var(--top); height: calc(var(--fs) * 2.2); transform-style: preserve-3d; animation-name: hCam">
<div class="t word" style="position: absolute; left: 0; right: 0; top: 0; height: calc(var(--fs) * 1.1); animation-name: hBri"><div class="layer base">BRILLIANT</div><div class="layer tex">BRILLIANT</div><div class="layer t" style="color: transparent; background: linear-gradient(100deg, transparent 42%, rgba(255,255,255,0.85) 50%, transparent 58%) 0 0 / 260% 100%; -webkit-background-clip: text; background-clip: text; animation-name: hSheen">BRILLIANT</div></div>
<div class="word" style="position: absolute; left: 0; right: 0; top: calc(var(--fs) * 1.04); height: calc(var(--fs) * 1.1); transform-style: preserve-3d">
<div class="layer t" style="animation-name: hCore"><span class="layer glow">DISRUPTIONS</span><span class="layer t magma" style="animation-name: hFlow">DISRUPTIONS</span></div>
<div style="position: absolute; inset: 0; transform-style: preserve-3d">{frag_in}</div>
{shards}<svg class="t" viewBox="0 0 100 100" preserveAspectRatio="none" style="animation-name: hCrack; position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; fill: none; stroke: #FF8A3D; stroke-width: 3px; filter: drop-shadow(0 0 6px {OR})">{crack}</svg>
</div>
</div>
<div style="position: absolute; left: 0; right: 0; top: calc(var(--top) + var(--fs) * 1.6); height: 0">{embers}</div>
<div style="position: absolute; left: 0; right: 0; top: calc(var(--top) + var(--fs) * 0.9); text-align: center">
<p class="t" style="margin: 0 0 6px; font-family: Archivo, sans-serif; font-weight: 700; font-size: calc(var(--rv) * 0.3); letter-spacing: -0.02em; animation-name: hA">Good apps are built around</p>
<div style="position: relative; height: calc(var(--rv) * 0.95)">
<span class="t" style="position: absolute; left: 50%; top: 50%; translate: -50% -50%; border-radius: 50%; border: 3px solid {OR}; animation-name: hRing"></span>
<span class="t" style="position: absolute; left: 0; right: 0; top: 0; {big}; color: #8A857B; animation-name: hHabit">features.<span class="t" style="position: absolute; left: calc(50% - var(--rv) * 2.25); width: calc(var(--rv) * 4.5); top: 52%; height: calc(var(--rv) * 0.08); background: {OR}; transform-origin: left center; animation-name: hStrike"></span></span>
<span class="t" style="position: absolute; left: 0; right: 0; top: 0; {big}; color: {OR}; text-shadow: 0 0 40px rgba(255,79,31,0.55); animation-name: hYou">you.</span>
</div>
</div>
<div style="position: absolute; inset: 0; z-index: 11; pointer-events: none">{frag_fg}</div>
</div>
<div class="t" aria-hidden="true" style="position: absolute; inset: 0; z-index: 15; pointer-events: none; background: radial-gradient(circle at 50% 42%, #FFF6E6 0%, #FF9A4D 32%, rgba(255,79,31,0) 72%); animation-name: hFlash"></div>
<nav class="nav" aria-label="Main">
<a class="brand" href="#top">Brilliant Disruptions</a>
<a class="products-link" href="#apps">Our apps</a>
<a class="cta" href="#contact">Say hello</a>
</nav>
<div class="t cap" style="animation-name: hCap"><p class="k">Apps for real life</p><p class="l">We make friendly apps for the moments that matter: a wedding, a Friday night, a clear sky, a Monday morning.</p><a class="see" href="#apps">See our apps</a></div>
<p class="t hint" aria-hidden="true" style="animation-name: hHint">Or scroll to break it open ↓</p>
<p class="t endline" style="animation-name: hEnd">We build apps around people.<span aria-hidden="true">Here are a few ↓</span></p>
</div>
</section>'''

# ---------------------------------------------------------------- the apps, in each app's own words
# The words for Woven and Moedim follow their playbooks in Marketing MCP (voice, promise, claims,
# do and don't). Keep them in step with the playbook: no feature, price or platform that is not in
# its claims. LookUp and Tiltwake have no playbook yet; their lines say only what the apps do.
WOVEN_STORE = 'https://apps.apple.com/us/app/woven-wedding-guest-updates/id6799511570'
MOEDIM_STORE = 'https://apps.apple.com/app/id6818872290'


def phones(a, a_alt, b, b_alt, w=600, h=1303):
    img = '<img src="{}" alt="{}" width="{}" height="{}" loading="lazy" decoding="async">'
    return '<div class="phones">' + img.format(a, a_alt, w, h) + img.format(b, b_alt, w, h) + '</div>'


APPS = [
    ('woven', 'Woven', 'For your wedding', 'Be engaged. Not on call.',
     "You love your guests. They're also a lot. Woven keeps your guest list, RSVPs and every update in one place, so you say it once and put your phone down.",
     ['“Is there parking?” Say it once, to everyone', 'Guests can only reply if you let them', 'Free to try, on iPhone'],
     f'<a class="go" href="{WOVEN_STORE}">Get Woven on the App Store</a>',
     phones(f'{IMG}woven-home.jpg', "Woven: the couple's home screen, with the guest list and who has replied",
            f'{IMG}woven-day.jpg', 'Woven on the wedding day: what is happening now and what comes next')),
    ('moedim', 'Moedim', 'For Shabbat and the feasts', 'Be ready, with time to spare.',
     "Open Moedim on any day and it tells you what's coming, what to read, and your next step. You don't have to do it all. This Friday, light two candles. We'll tell you when.",
     ['Candle-lighting times for where you live', 'The calendar and all 24 festival guides are free', 'No streaks, no guilt, no ads'],
     f'<a class="go" href="{MOEDIM_STORE}">Get Moedim on the App Store</a><a class="more" href="https://moedim.app">moedim.app</a><p class="note">On iPhone now. Android is coming soon.</p>',
     phones(f'{IMG}moedim-today.jpg', 'Moedim: today, with the Hebrew date, prayer times and candle lighting',
            f'{IMG}moedim-feasts.jpg', 'Moedim: the feasts and seasons of the year')),
    ('lookup', 'LookUp', 'For clear nights', 'Know when to step outside.',
     "The space station is about to pass over your house. LookUp tells you just in time: when to go out, and where to look.",
     ['Space station flyovers, aurora and Starlink trains', 'Tells you if tonight is worth it'],
     '',
     phones(f'{IMG}lookup-tonight.jpg', 'LookUp: when to go out tonight and where to look',
            f'{IMG}lookup-sky.jpg', 'LookUp: the sky map, with the planets up tonight')),
    ('tiltwake', 'Tiltwake', 'For heavy sleepers', "The alarm you can't sleep through.",
     "You can't just tap Stop. You pick up your phone and tilt a marble through a maze. By the time you reach the exit, you're awake.",
     ['Rings even when your phone is on Silent', 'A new maze every time'],
     '<a class="go" href="tiltwake/">See how Tiltwake works</a><span class="soon">Coming soon to the App Store</span>',
     phones('tiltwake/shots/02-rings-through-silent.jpg', 'Tiltwake: the Today screen with the next alarm',
            'tiltwake/shots/01-tilt-to-stop.jpg', 'Tiltwake: the maze you tilt through to stop the alarm', 517, 1130)),
]
apps = ''
for k, (cls, name, who, head, say, good, get, vis) in enumerate(APPS):
    lis = ''.join(f'<li>{g}</li>' for g in good)
    apps += f'''<article class="app {cls}{" flip" if k % 2 else ""} rise" aria-labelledby="a{k}">
<div class="copy">
<p class="tag"><b>{name}</b>{who}</p>
<h3 id="a{k}">{head}</h3>
<p class="say">{say}</p>
<ul class="good">{lis}</ul>
{f'<div class="get">{get}</div>' if get else ''}
</div>
{vis}
</article>
'''

# ---------------------------------------------------------------- for teams, and how we work
TOOLS = [
    ('clearance', 'Clearance', 'Ask for a number. Get one answer.',
     "Ask your company's numbers a question in plain words. Everyone gets the same answer, and each person sees only what they're allowed to see."),
    ('launch', 'Launch System', 'AI does the legwork. You make the calls.',
     'Getting a product out the door is a hundred small jobs. Launch System hands the research, the writing and the scheduling to AI, and nothing goes out until a person says yes.'),
]
tools = ''.join(f'''<article class="tool rise">
<img src="{IMG}scene-{sc}.webp" srcset="{IMG}scene-{sc}-sm.webp 768w, {IMG}scene-{sc}.webp 1344w" sizes="(max-width: 760px) 100vw, 560px" alt="" width="1344" height="756" loading="lazy" decoding="async">
<div>
<p class="tag"><b>{name}</b>In the works</p>
<h3>{head}</h3>
<p>{say}</p>
</div>
</article>
''' for sc, name, head, say in TOOLS)

HOW = [
    ('Start with one real moment.', "A phone that won't stop buzzing. A Friday when the house isn't ready. Every app we make starts with a moment like that, in one person's day."),
    ('Ask why it has to be this way.', "A lot of things only work the way they do because they always have. When there's a kinder way, we go and build it."),
    ('AI does the heavy lifting. People decide.', "We use AI in everything we make. It's how we get so much built. A person still decides what's good enough to put in your hands."),
]
how = ''.join(f'<article class="rise"><h3>{h}</h3><p>{p}</p></article>\n' for h, p in HOW)

GH = '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.531 1.032 1.531 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z"/></svg>'
X = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>'
LI = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>'

body = f'''<div class="page">
{hero}
<main class="light">
<section class="hello wrap" aria-labelledby="hello-title">
<p class="kicker rise">Hello, we're Brilliant Disruptions</p>
<h2 id="hello-title" class="rise">We make apps for real life.</h2>
<p class="lede rise">Not for demos. For the group chat asking about parking again, the Friday the house isn't ready yet, the alarm you slept through, and the night the space station passes right over your roof.</p>
</section>
<section id="apps" class="apps wrap" aria-label="Our apps">
{apps}</section>
<section class="teams" aria-labelledby="teams-title">
<div class="wrap">
<p class="kicker">Also in the workshop</p>
<h2 id="teams-title">And two for teams at work.</h2>
<p class="lede">We're still building these. They're for the people who keep a business running.</p>
<div class="duo">
{tools}</div>
</div>
</section>
<section class="how wrap" aria-labelledby="how-title">
<p class="kicker">How we work</p>
<h2 id="how-title">Built around people.</h2>
<div class="three">
{how}</div>
</section>
</main>
<section id="contact" class="contact" aria-labelledby="contact-title">
<h2 id="contact-title">Say hello.</h2>
<p class="lede">Got an idea, a question, or something one of our apps should do better? We'd love to hear it.</p>
<a class="mail js-email" href="#contact" data-u="hello" data-d="brilliantdisruptions" data-t="com">hello&#64;brilliantdisruptions&#46;com</a>
<p class="note">We reply within a day.</p>
</section>
<footer class="foot">
<span class="brand">Brilliant Disruptions</span>
<nav aria-label="Our apps"><a href="{WOVEN_STORE}">Woven</a><a href="https://moedim.app">Moedim</a><a href="tiltwake/">Tiltwake</a></nav>
<div class="social">
<a href="https://github.com/Brilliant-disruptions" target="_blank" rel="noopener noreferrer" aria-label="GitHub">{GH}</a>
<a href="https://twitter.com/BrilliantDisrupt" target="_blank" rel="noopener noreferrer" aria-label="X (Twitter)">{X}</a>
<a href="https://linkedin.com/company/brilliant-disruptions" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn">{LI}</a>
</div>
<small>© 2026 Brilliant Disruptions, Inc. All rights reserved.</small>
</footer>
</div>'''

# ---------------------------------------------------------------- phones, and the still version
css += '\n/* Phones: a shorter hero, with the words stacked */\n@media (max-width:760px){\n'
css += '.hero{height:400vh}.hero .stage{--top:24%;--rv:min(19vw,104px)}\n.nav{padding:14px 18px}\n'
css += '.cap{left:20px;right:20px;bottom:64px}.hint{left:20px;right:auto;bottom:24px}\n.endline{bottom:12%}\n'
css += '.quarry{background-image:url(' + IMG + 'quarry-sm.jpg)}\n}\n'
STILL = '''{p}.hero{{height:auto}}
{p}.hero .stage{{position:relative}}
{p}.t{{animation-timeline:auto !important;animation-play-state:paused !important;animation-delay:calc(var(--poster) * -1ms) !important}}
{p}.hint{{display:none}}
{p}.rise{{animation:none !important}}
'''
css += '\n/* Still version: no scroll-driven animation support, or reduced motion asked for */\n'
css += '@supports not (animation-timeline: view()){\n' + STILL.format(p=':root ') + '}\n'
css += '@media (prefers-reduced-motion: reduce){\n' + STILL.format(p=':root ') + '}\n'

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Brilliant Disruptions — Apps for real life</title>
<meta name="description" content="We make friendly apps for the moments that matter: Woven for your wedding guests, Moedim for Shabbat and the feasts, LookUp for the night sky and Tiltwake for mornings.">
<meta name="theme-color" content="#0A0A0B">
<meta property="og:title" content="Brilliant Disruptions — Apps for real life">
<meta property="og:description" content="Friendly apps for the moments that matter: a wedding, a Friday night, a clear sky, a Monday morning.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://brilliantdisruptions.com">
<meta property="og:image" content="https://brilliantdisruptions.com/img/home/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;900&family=Fraunces:opsz,wght@9..144,500..700&family=Inter:wght@400;600;700&display=swap">
<link rel="preload" as="image" href="{IMG}quarry.jpg" media="(min-width: 761px)">
<link rel="preload" as="image" href="{IMG}quarry-sm.jpg" media="(max-width: 760px)">
<link rel="stylesheet" href="css/home.css">
</head>
<body>
{body}
<script>
document.querySelectorAll('.js-email').forEach(function (el) {{
  el.href = 'mailto:' + el.dataset.u + '\\x40' + el.dataset.d + '.' + el.dataset.t;
}});
</script>
</body>
</html>
'''

(ROOT / 'css' / 'home.css').write_text(css)
(ROOT / 'index.html').write_text(html)
print(f'index.html {len(html):,} bytes, css/home.css {len(css):,} bytes')
