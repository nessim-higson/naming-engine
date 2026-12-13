from data import DATA
html = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Orbit</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,ital,wght@9..144,0..1,300..500&amp;family=Inter:wght@400;500;600&amp;family=Space+Mono&amp;display=swap">
<style>
body{margin:0}
a{color:#E8A24C}a:hover{color:#F4F1EA}
</style>
</helmet>
<div style="width: 1440px; height: 900px; position: relative; overflow: hidden; background: #080809; color: #F4F1EA; font-family: Inter, system-ui, sans-serif">
<div style="position: absolute; left: 0; top: 0; width: 1060px; height: 900px; overflow: hidden">
<div style="position: absolute; left: 0; top: 0; right: 0; padding: 32px 48px 40px; background: linear-gradient(#080809 55%, #08080900); display: flex; justify-content: space-between; align-items: center; z-index: 5">
<div style="font-family: 'Space Mono', monospace; font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase; color: #8c887e">Orbit · <span style="color: #F4F1EA">{{crumb}}</span></div>
<div style="display: flex; gap: 6px">
<button onClick="{{prev}}" aria-label="Previous lens" style="width: 44px; height: 44px; border-radius: 50%; border: 1px solid #ffffff2a; background: #080809; color: #F4F1EA; cursor: pointer">←</button>
<button onClick="{{out}}" style="height: 44px; padding: 0 16px; border-radius: 999px; border: 1px solid #ffffff2a; background: #080809; color: #F4F1EA; font-family: 'Space Mono', monospace; font-size: 11px; cursor: pointer">Zoom out</button>
<button onClick="{{next}}" aria-label="Next lens" style="width: 44px; height: 44px; border-radius: 50%; border: 1px solid #ffffff2a; background: #080809; color: #F4F1EA; cursor: pointer">→</button>
</div>
</div>
<div style="{{worldStyle}}">
<div style="{{discStyle}}"></div>
<div style="position: absolute; left: 440px; top: 360px; width: 180px; height: 180px; border-radius: 50%; border: 1px solid #ffffff2a; background: #0d0d0f; display: flex; align-items: center; justify-content: center; text-align: center; padding: 22px; box-sizing: border-box; font-family: Fraunces, Georgia, serif; font-size: 17px; line-height: 1.3">A shelf you can <em style="color: #E8A24C">&#160;ask</em></div>
<sc-for list="{{lenses}}" as="v" hint-placeholder-count="5"><button onClick="{{v.pick}}" style="{{v.style}}">{{v.label}}</button></sc-for>
<sc-for list="{{words}}" as="w" hint-placeholder-count="20">
<button onClick="{{w.toggle}}" style="{{w.style}}">{{w.w}}<span style="{{w.subStyle}}">{{w.src}}</span><span style="{{w.glossStyle}}">{{w.gloss}}</span></button>
</sc-for>
</div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; padding: 40px 48px 32px; background: linear-gradient(#08080900, #080809 45%); font-size: 13px; color: #8c887e; line-height: 1.5; z-index: 5">{{hint}}</div>
</div>
<aside style="position: absolute; right: 0; top: 0; bottom: 0; width: 380px; box-sizing: border-box; border-left: 1px solid #ffffff1c; background: #0c0c0e; padding: 32px 28px; display: flex; flex-direction: column">
<div style="font-family: 'Space Mono', monospace; font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase; color: #8c887e">Bucket</div>
<div style="font-family: Fraunces, Georgia, serif; font-weight: 330; font-size: 34px; margin: 6px 0 4px">{{countLabel}}</div>
<div style="display: flex; gap: 4px; height: 6px; margin-bottom: 22px"><sc-for list="{{mix}}" as="m" hint-placeholder-count="5"><div style="{{m.style}}"></div></sc-for></div>
<div style="flex: 1; overflow: auto">
<sc-if value="{{empty}}" hint-placeholder-val="{{ false }}"><p style="margin: 0; font-size: 13.5px; line-height: 1.6; color: #8c887e">Pick a slice of the dial to zoom into that source. Click words to drop them here. Mixing sources is the point: a Latin root beside a folk spirit beside a hidden name.</p></sc-if>
<sc-for list="{{bucket}}" as="b" hint-placeholder-count="3">
<div style="display: flex; align-items: center; gap: 12px; padding: 12px 0; border-top: 1px solid #ffffff14">
<span style="{{b.dot}}"></span>
<div style="flex: 1; min-width: 0"><div style="font-family: Fraunces, Georgia, serif; font-size: 20px">{{b.w}}</div><div style="font-size: 11.5px; color: #8c887e; margin-top: 2px">{{b.src}} · {{b.short}}</div></div>
<button onClick="{{b.remove}}" aria-label="Remove" style="width: 44px; height: 44px; border-radius: 50%; border: 1px solid #ffffff1c; background: none; color: #8c887e; cursor: pointer">×</button>
</div>
</sc-for>
</div>
<button style="height: 52px; border-radius: 999px; border: 0; background: #F4F1EA; color: #080809; font-weight: 600; font-size: 14px; margin-top: 16px; cursor: pointer">Name from these →</button>
</aside>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":900}}'>
const DATA = __DATA__;
const HUE = { lang: '#7FC4B0', names: '#E8A24C', folk: '#D49AC4', classic: '#A9B6EA', lit: '#EE8B6E' };
const CX = 530, CY = 450, SEC = 72;
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { focus: 2, bucket: [] }; }
  renderVals() {
    const s = this.state, f = s.focus;
    const ang = (i, k) => (-90 - SEC / 2 + i * SEC + k * SEC) * Math.PI / 180;
    const picked = new Set(s.bucket.map(b => b.w));
    const words = [];
    DATA.views.forEach((v, i) => {
      const n = v.words.length, on = f === null || f === i;
      v.words.forEach((w, j) => {
        const a = ang(i, 0.12 + 0.76 * (j + 0.5) / n), r = [135, 205, 275, 343][j % 4];
        const x = Math.round(CX + Math.cos(a) * r), y = Math.round(CY + Math.sin(a) * r);
        const sel = picked.has(w.w), zoomed = f === i;
        words.push({ w: w.w, src: w.src, gloss: w.gloss,
          toggle: () => {
            if (f !== i) return this.setState({ focus: i });
            this.setState({ bucket: sel ? s.bucket.filter(b => b.w !== w.w) : s.bucket.concat([{ w: w.w, src: w.src, short: v.short, id: v.id }]) });
          },
          style: 'position: absolute; left: ' + x + 'px; top: ' + y + 'px; transform: translate(-50%, -50%); display: flex; flex-direction: column; align-items: center; gap: 1px; max-width: 120px; padding: 3px 5px; border-radius: 6px; cursor: pointer; font-family: Fraunces, Georgia, serif; font-size: 12.5px; line-height: 1.1; text-align: center; transition: opacity .5s, background .2s; ' +
            (sel ? 'background: ' + HUE[v.id] + '; color: #080809; border: 0' : 'background: none; border: 0; color: ' + HUE[v.id]) + '; opacity: ' + (on ? 1 : 0.28),
          subStyle: "font-family: 'Space Mono', monospace; font-size: 4.6px; letter-spacing: 0.06em; text-transform: uppercase; opacity: " + (zoomed ? 0.75 : 0) + '; transition: opacity .4s',
          glossStyle: 'font-family: Inter, sans-serif; font-size: 5px; line-height: 1.35; width: 110px; color: ' + (sel ? '#080809' : '#c9c4b8') + '; opacity: ' + (zoomed ? 1 : 0) + '; transition: opacity .4s'
        });
      });
    });
    let seg = [];
    DATA.views.forEach((v, i) => { const a0 = i * SEC, a1 = a0 + SEC; const c = (f === i ? HUE[v.id] + '22' : '#ffffff06'); seg.push(c + ' ' + a0 + 'deg ' + (a1 - 0.4) + 'deg', '#ffffff22 ' + (a1 - 0.4) + 'deg ' + a1 + 'deg'); });
    const lenses = DATA.views.map((v, i) => { const a = ang(i, 0.5), x = CX + Math.cos(a) * 392, y = CY + Math.sin(a) * 392;
      return { label: v.label, pick: () => this.setState({ focus: i }),
        style: "position: absolute; left: " + Math.round(x) + 'px; top: ' + Math.round(y) + "px; transform: translate(-50%, -50%); white-space: nowrap; background: #080809; border: 1px solid " + (f === i ? HUE[v.id] : '#ffffff22') + "; color: " + HUE[v.id] + "; border-radius: 999px; padding: 6px 12px; font-family: 'Space Mono', monospace; font-size: 10px; letter-spacing: 0.08em; text-transform: uppercase; cursor: pointer" }; });
    let world = 'position: absolute; left: 0; top: 0; width: 1060px; height: 900px; transform-origin: 0 0; transition: transform .9s cubic-bezier(.22,.61,.36,1); ';
    if (f === null) world += 'transform: translate(0px, 0px) scale(1)';
    else { const a = ang(f, 0.5), px = CX + Math.cos(a) * 245, py = CY + Math.sin(a) * 245, S = 2.25;
      world += 'transform: translate(' + Math.round(530 - S * px) + 'px, ' + Math.round(470 - S * py) + 'px) scale(' + S + ')'; }
    const cnt = {}; s.bucket.forEach(b => cnt[b.id] = (cnt[b.id] || 0) + 1);
    const wrap = i => (i + 5) % 5;
    return {
      words, lenses, worldStyle: world,
      discStyle: 'position: absolute; left: ' + (CX - 360) + 'px; top: ' + (CY - 360) + 'px; width: 720px; height: 720px; border-radius: 50%; border: 1px solid #ffffff1c; background: conic-gradient(from ' + (-SEC / 2) + 'deg, ' + seg.join(', ') + ')',
      crumb: f === null ? 'all five sources' : DATA.views[f].label,
      hint: f === null ? 'Zoomed out: every source at once. Click a slice, or any word, to fly into it.' : 'Zoomed into ' + DATA.views[f].label + '. Click a word to keep it; the arrows turn the dial to the next source.',
      out: () => this.setState({ focus: null }),
      next: () => this.setState({ focus: f === null ? 0 : wrap(f + 1) }),
      prev: () => this.setState({ focus: f === null ? 4 : wrap(f - 1) }),
      bucket: s.bucket.map(b => ({ ...b, dot: 'width: 10px; height: 10px; border-radius: 50%; flex: none; background: ' + HUE[b.id], remove: () => this.setState({ bucket: s.bucket.filter(x => x.w !== b.w) }) })),
      mix: DATA.views.filter(v => cnt[v.id]).map(v => ({ style: 'flex: ' + cnt[v.id] + '; border-radius: 3px; background: ' + HUE[v.id] })),
      countLabel: s.bucket.length === 1 ? '1 word' : s.bucket.length + ' words',
      empty: s.bucket.length === 0
    };
  }
}
</script>
</body>
</html>
'''
open('../comps/project/Orbit.dc.html','w').write(html.replace('__DATA__', DATA))
