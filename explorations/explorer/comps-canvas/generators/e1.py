from data import DATA
html = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Loupe</title>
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
<div style="width: 1440px; height: 900px; position: relative; overflow: hidden; background: radial-gradient(120% 90% at 50% 40%, #121214 0%, #080809 70%); color: #F4F1EA; font-family: Inter, system-ui, sans-serif">
<div style="position: absolute; left: 48px; right: 48px; top: 32px; display: flex; justify-content: space-between; align-items: flex-start; gap: 24px; z-index: 5">
<div>
<div style="font-family: 'Space Mono', monospace; font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase; color: #8c887e">Loupe · the idea</div>
<div style="font-family: Fraunces, Georgia, serif; font-weight: 330; font-size: 26px; margin-top: 8px">A shelf you photograph, that you can <em style="color: #E8A24C">ask</em>.</div>
</div>
<div style="display: flex; align-items: center; gap: 6px; font-family: 'Space Mono', monospace; font-size: 11px">
<button onClick="{{zoomOut}}" aria-label="Zoom out" style="width: 44px; height: 44px; border-radius: 50%; border: 1px solid #ffffff2a; background: none; color: #F4F1EA; font-size: 18px; cursor: pointer">−</button>
<sc-for list="{{zooms}}" as="z" hint-placeholder-count="3"><button onClick="{{z.pick}}" style="{{z.style}}">{{z.label}}</button></sc-for>
<button onClick="{{zoomIn}}" aria-label="Zoom in" style="width: 44px; height: 44px; border-radius: 50%; border: 1px solid #ffffff2a; background: none; color: #F4F1EA; font-size: 18px; cursor: pointer">+</button>
</div>
</div>
<div style="position: absolute; left: 48px; top: 112px; display: flex; gap: 8px; z-index: 5; flex-wrap: wrap">
<span style="font-family: 'Space Mono', monospace; font-size: 10.5px; letter-spacing: 0.12em; text-transform: uppercase; color: #8c887e; align-self: center; margin-right: 6px">View</span>
<sc-for list="{{tabs}}" as="t" hint-placeholder-count="5"><button onClick="{{t.pick}}" style="{{t.style}}">{{t.label}}</button></sc-for>
</div>
<div onMouseMove="{{move}}" style="position: absolute; left: 0; top: 170px; width: 1440px; height: 600px; cursor: crosshair">
<sc-for list="{{links}}" as="l" hint-placeholder-count="4"><div style="{{l.style}}"></div></sc-for>
<sc-for list="{{facets}}" as="f" hint-placeholder-count="6"><button onClick="{{f.pick}}" style="{{f.style}}">{{f.name}}</button></sc-for>
<sc-for list="{{words}}" as="w" hint-placeholder-count="12">
<button onClick="{{w.toggle}}" style="{{w.style}}"><span style="{{w.dot}}"></span>{{w.label}}</button>
<div style="{{w.glossStyle}}">{{w.src}} · {{w.gloss}}</div>
</sc-for>
<sc-if value="{{showLens}}" hint-placeholder-val="{{ true }}">
<div style="{{lensStyle}}"><span style="position: absolute; left: 50%; top: -22px; transform: translateX(-50%); font-family: 'Space Mono', monospace; font-size: 10px; color: #E8A24C; letter-spacing: 0.08em">{{lensLabel}}</span></div>
</sc-if>
</div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 120px; box-sizing: border-box; padding: 22px 48px; border-top: 1px solid #ffffff1c; background: #0b0b0cee; display: flex; align-items: center; gap: 22px">
<div style="flex: none">
<div style="font-family: 'Space Mono', monospace; font-size: 10.5px; letter-spacing: 0.14em; text-transform: uppercase; color: #8c887e">Bucket</div>
<div style="font-family: 'Space Mono', monospace; font-size: 30px; color: #E8A24C; margin-top: 2px">{{count}}</div>
</div>
<div style="flex: 1; display: flex; gap: 8px; flex-wrap: wrap; align-content: center; min-height: 44px">
<sc-if value="{{empty}}" hint-placeholder-val="{{ false }}"><span style="font-size: 13px; color: #8c887e">Move the lens across the field. Click a word to keep it; zoom in to read why it fits.</span></sc-if>
<sc-for list="{{bucket}}" as="b" hint-placeholder-count="3"><button onClick="{{b.remove}}" style="display: flex; align-items: baseline; gap: 8px; border: 1px solid #E8A24C66; background: #e8a24c12; color: #F4F1EA; border-radius: 999px; padding: 9px 14px; cursor: pointer"><span style="font-family: Fraunces, Georgia, serif; font-size: 17px">{{b.w}}</span><span style="font-family: 'Space Mono', monospace; font-size: 9.5px; color: #c9a77a; text-transform: uppercase">{{b.short}}</span></button></sc-for>
</div>
<button style="flex: none; height: 48px; padding: 0 22px; border-radius: 999px; border: 0; background: #F4F1EA; color: #080809; font-weight: 600; font-size: 14px; cursor: pointer">Name from these →</button>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":900}}'>
const DATA = __DATA__;
const CENTERS = { Book: [240, 160], Shelf: [720, 130], Reading: [1200, 160], Asking: [240, 430], Memory: [720, 460], Magic: [1200, 430] };
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { view: 1, zoom: 1, lx: 720, ly: 150, bucket: [] }; }
  renderVals() {
    const s = this.state, v = DATA.views[s.view], z = s.zoom;
    const R = z === 1 ? 125 : 175, MAG = z === 1 ? 1.75 : 2.3;
    const per = {};
    const picked = new Set(s.bucket.map(b => b.w));
    const toggle = (w) => () => {
      const has = s.bucket.some(b => b.w === w.w);
      this.setState({ bucket: has ? s.bucket.filter(b => b.w !== w.w) : s.bucket.concat([{ w: w.w, short: v.short }]) });
    };
    const links = [];
    const words = v.words.map((w, i) => {
      const k = (per[w.facet] = (per[w.facet] || 0) + 1) - 1;
      const c = CENTERS[w.facet], fi = DATA.facets.indexOf(w.facet);
      const a = k * 2.39996 + fi * 1.1, r = 62 + 30 * k;
      const x = Math.round(c[0] + Math.cos(a) * r * 1.55), y = Math.round(c[1] + Math.sin(a) * r * 0.95);
      const d = Math.hypot(x - s.lx, y - s.ly);
      const t = z === 0 ? 0 : Math.max(0, 1 - d / R);
      const sc = 1 + (MAG - 1) * t;
      const sel = picked.has(w.w);
      if (t > 0) { const dx = c[0] - x, dy = c[1] - y; links.push({ style: 'position: absolute; left: ' + x + 'px; top: ' + y + 'px; width: ' + Math.round(Math.hypot(dx, dy)) + 'px; height: 1px; background: #E8A24C; opacity: ' + (t * 0.55).toFixed(2) + '; transform-origin: 0 0; transform: rotate(' + Math.atan2(dy, dx).toFixed(3) + 'rad); pointer-events: none' }); }
      const label = w.parts && t > 0.35 ? w.parts.join(' · ') : w.w;
      return {
        label, src: w.src, gloss: w.gloss, toggle: toggle(w),
        style: 'position: absolute; left: ' + x + 'px; top: ' + y + 'px; transform: translate(-50%, -50%) scale(' + (z === 0 ? 1 : sc.toFixed(3)) + '); transition: left .7s cubic-bezier(.22,.61,.36,1), top .7s cubic-bezier(.22,.61,.36,1), transform .12s; display: flex; align-items: center; gap: 7px; background: none; border: 0; padding: 4px 6px; cursor: pointer; white-space: nowrap; font-family: Fraunces, Georgia, serif; z-index: ' + (2 + Math.round(t * 10)) + '; font-size: ' + (z === 0 ? '0px' : '17px') + '; color: ' + (sel ? '#E8A24C' : 'rgba(244,241,234,' + (0.42 + 0.58 * t).toFixed(2) + ')'),
        dot: 'width: ' + (z === 0 ? 7 : 5) + 'px; height: ' + (z === 0 ? 7 : 5) + 'px; border-radius: 50%; flex: none; background: ' + (sel ? '#E8A24C' : (z === 0 ? '#8c887e' : 'transparent')) + (sel ? '; box-shadow: 0 0 0 3px #e8a24c33' : ''),
        glossStyle: 'position: absolute; left: ' + x + 'px; top: ' + Math.round(y + 14 + 12 * sc) + 'px; transform: translateX(-50%); width: 220px; text-align: center; font-size: 11.5px; line-height: 1.45; color: #c9c4b8; pointer-events: none; transition: opacity .2s; z-index: 12; opacity: ' + (z === 2 && t > 0.3 ? Math.min(1, (t - 0.3) * 2.5).toFixed(2) : 0)
      };
    });
    const facets = DATA.facets.map(f => ({ name: f,
      pick: () => this.setState({ zoom: Math.max(1, z), lx: CENTERS[f][0], ly: CENTERS[f][1] }),
      style: 'position: absolute; left: ' + CENTERS[f][0] + 'px; top: ' + CENTERS[f][1] + 'px; transform: translate(-50%, -50%); background: none; border: 0; cursor: pointer; transition: font-size .5s, color .5s; z-index: 1; ' + (z === 0 ? 'font-family: Fraunces, Georgia, serif; font-weight: 330; font-size: 54px; color: #F4F1EA' : "font-family: 'Space Mono', monospace; font-size: 10px; letter-spacing: 0.16em; text-transform: uppercase; color: #56524a")
    }));
    const zl = ['Far · families', 'Near · words', 'Close · why'];
    return {
      words, facets, links,
      showLens: z > 0,
      lensLabel: z === 1 ? 'NEAR ×1.75' : 'CLOSE ×2.3',
      lensStyle: 'position: absolute; left: ' + (s.lx - R) + 'px; top: ' + (s.ly - R) + 'px; width: ' + (2 * R) + 'px; height: ' + (2 * R) + 'px; border-radius: 50%; border: 1px solid #E8A24C88; box-shadow: inset 0 0 60px #e8a24c14, 0 0 0 1px #00000088; pointer-events: none; z-index: 1; transition: width .3s, height .3s',
      zooms: zl.map((label, i) => ({ label, pick: () => this.setState({ zoom: i }),
        style: 'height: 44px; padding: 0 14px; border-radius: 999px; cursor: pointer; font: inherit; ' + (i === z ? 'background: #F4F1EA; color: #080809; border: 1px solid #F4F1EA' : 'background: none; color: #8c887e; border: 1px solid #ffffff1c') })),
      zoomIn: () => this.setState({ zoom: Math.min(2, z + 1) }),
      zoomOut: () => this.setState({ zoom: Math.max(0, z - 1) }),
      tabs: DATA.views.map((t, i) => ({ label: t.label, pick: () => this.setState({ view: i }),
        style: 'height: 44px; padding: 0 16px; border-radius: 999px; cursor: pointer; font-size: 13px; ' + (i === s.view ? 'background: #e8a24c1f; color: #E8A24C; border: 1px solid #E8A24C' : 'background: none; color: #F4F1EA; border: 1px solid #ffffff2a') })),
      move: (e) => { const r = e.currentTarget.getBoundingClientRect(); this.setState({ lx: (e.clientX - r.left) * 1440 / r.width, ly: (e.clientY - r.top) * 600 / r.height }); },
      bucket: s.bucket.map(b => ({ ...b, remove: () => this.setState({ bucket: s.bucket.filter(x => x.w !== b.w) }) })),
      count: s.bucket.length, empty: s.bucket.length === 0
    };
  }
}
</script>
</body>
</html>
'''
open('../comps/project/Loupe.dc.html','w').write(html.replace('__DATA__', DATA))
