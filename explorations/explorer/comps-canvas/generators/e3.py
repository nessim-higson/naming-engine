from data import DATA
html = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cabinet</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,ital,wght@9..144,0..1,300..500&amp;family=Inter:wght@400;500;600&amp;family=Space+Mono&amp;display=swap">
<style>
body{margin:0}
a{color:#9A4F12}a:hover{color:#1b1a17}
</style>
</helmet>
<div style="width: 1440px; height: 900px; position: relative; overflow: hidden; background: #EFEAE0; color: #1b1a17; font-family: Inter, system-ui, sans-serif">
<div style="position: absolute; left: 0; top: 0; bottom: 140px; width: 300px; box-sizing: border-box; padding: 32px 0 24px 32px; display: flex; flex-direction: column; gap: 10px">
<div style="font-family: 'Space Mono', monospace; font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase; color: #6b665c; margin-bottom: 8px">The cabinet</div>
<sc-for list="{{drawers}}" as="d" hint-placeholder-count="5">
<button onClick="{{d.pick}}" style="{{d.style}}">
<span style="display: flex; flex-direction: column; align-items: flex-start; gap: 4px; border: 1px solid #b89b62; background: #f6efdc; padding: 8px 12px; border-radius: 3px"><span style="font-family: Fraunces, Georgia, serif; font-size: 17px; color: #1b1a17">{{d.label}}</span><span style="font-family: 'Space Mono', monospace; font-size: 10px; color: #6b665c">{{d.count}} specimens</span></span>
<span style="width: 34px; height: 10px; border-radius: 5px; background: #b89b62; box-shadow: inset 0 -2px 0 #8a7243"></span>
</button>
</sc-for>
</div>
<main style="position: absolute; left: 300px; right: 0; top: 0; bottom: 140px; box-sizing: border-box; padding: 32px 56px 24px 40px; overflow: hidden">
<nav aria-label="Zoom" style="display: flex; align-items: center; gap: 10px; font-family: 'Space Mono', monospace; font-size: 12px; color: #6b665c">
<sc-for list="{{crumbs}}" as="c" hint-placeholder-count="3"><a href="#" onClick="{{c.go}}" style="{{c.style}}">{{c.label}}</a><span style="{{c.sep}}">›</span></sc-for>
</nav>
<sc-if value="{{atCabinet}}" hint-placeholder-val="{{ true }}">
<div style="margin-top: 26px">
<h1 style="margin: 0; font-family: Fraunces, Georgia, serif; font-weight: 340; font-size: 44px; letter-spacing: -0.02em">Five drawers for <em style="color: #9A4F12">a shelf you can ask.</em></h1>
<div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 22px; margin-top: 34px">
<sc-for list="{{index}}" as="col" hint-placeholder-count="5">
<div style="border-top: 2px solid #1b1a17; padding-top: 10px">
<div style="font-family: 'Space Mono', monospace; font-size: 10.5px; letter-spacing: 0.1em; text-transform: uppercase; color: #6b665c; margin-bottom: 8px">{{col.label}}</div>
<sc-for list="{{col.items}}" as="it" hint-placeholder-count="8"><button onClick="{{it.open}}" style="display: block; width: 100%; text-align: left; background: none; border: 0; padding: 4px 0; font-family: Fraunces, Georgia, serif; font-size: 16px; color: #1b1a17; cursor: pointer">{{it.w}}</button></sc-for>
</div>
</sc-for>
</div>
</div>
</sc-if>
<sc-if value="{{atDrawer}}" hint-placeholder-val="{{ false }}">
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; margin-top: 26px">
<sc-for list="{{specimens}}" as="sp" hint-placeholder-count="10">
<button onClick="{{sp.open}}" style="{{sp.style}}">
<span style="position: absolute; top: 10px; right: 12px; width: 9px; height: 9px; border-radius: 50%; background: #9A4F12; box-shadow: 0 2px 0 #00000022"></span>
<span style="font-family: Fraunces, Georgia, serif; font-size: 25px; line-height: 1.1; color: #1b1a17">{{sp.w}}</span>
<span style="font-family: 'Space Mono', monospace; font-size: 10px; color: #6b665c; text-transform: uppercase; letter-spacing: 0.06em">{{sp.src}}</span>
<span style="font-size: 12.5px; line-height: 1.45; color: #3d3a33">{{sp.gloss}}</span>
</button>
</sc-for>
</div>
</sc-if>
<sc-if value="{{atSpecimen}}" hint-placeholder-val="{{ false }}">
<div style="display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); gap: 56px; margin-top: 30px">
<div>
<div style="font-family: 'Space Mono', monospace; font-size: 11px; letter-spacing: 0.12em; text-transform: uppercase; color: #9A4F12">{{spec.src}} · {{spec.facet}}</div>
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 4px; margin-top: 18px; min-height: 130px">
<sc-for list="{{spec.parts}}" as="pt" hint-placeholder-count="2"><span style="{{pt.style}}">{{pt.t}}<span style="{{pt.capStyle}}">{{pt.cap}}</span></span></sc-for>
</div>
<p style="margin: 26px 0 0; font-family: Fraunces, Georgia, serif; font-weight: 330; font-size: 25px; line-height: 1.45; max-width: 560px">{{spec.gloss}}</p>
<button onClick="{{keep}}" style="{{keepStyle}}">{{keepLabel}}</button>
</div>
<div style="border-left: 1px solid #1b1a1726; padding-left: 32px">
<div style="font-family: 'Space Mono', monospace; font-size: 11px; letter-spacing: 0.12em; text-transform: uppercase; color: #6b665c">Kin in other drawers · {{spec.facet}}</div>
<sc-for list="{{kin}}" as="k" hint-placeholder-count="5"><button onClick="{{k.open}}" style="display: flex; justify-content: space-between; align-items: baseline; gap: 12px; width: 100%; background: none; border: 0; border-top: 1px solid #1b1a1717; padding: 12px 0; cursor: pointer; text-align: left"><span style="font-family: Fraunces, Georgia, serif; font-size: 20px; color: #1b1a17">{{k.w}}</span><span style="font-family: 'Space Mono', monospace; font-size: 10px; color: #6b665c; text-transform: uppercase">{{k.drawer}}</span></button></sc-for>
</div>
</div>
</sc-if>
</main>
<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 140px; box-sizing: border-box; background: #2a2620; color: #EFEAE0; padding: 22px 40px; display: flex; align-items: center; gap: 28px">
<div style="flex: none; width: 200px"><div style="font-family: 'Space Mono', monospace; font-size: 10.5px; letter-spacing: 0.14em; text-transform: uppercase; color: #b8ad97">Specimen tray</div><div style="font-family: Fraunces, Georgia, serif; font-size: 30px; margin-top: 4px">{{trayCount}}</div></div>
<div style="flex: 1; display: flex; gap: 12px; flex-wrap: wrap; align-items: center">
<sc-if value="{{trayEmpty}}" hint-placeholder-val="{{ false }}"><span style="font-size: 13px; color: #b8ad97">Open a drawer, pick up a specimen, keep it. Follow its kin into other drawers.</span></sc-if>
<sc-for list="{{tray}}" as="t" hint-placeholder-count="3"><button onClick="{{t.remove}}" style="display: flex; flex-direction: column; align-items: flex-start; gap: 2px; background: #f6efdc; color: #1b1a17; border: 0; border-radius: 3px; padding: 8px 14px 8px 18px; cursor: pointer; box-shadow: 0 2px 0 #00000055; clip-path: polygon(10px 0, 100% 0, 100% 100%, 10px 100%, 0 50%)"><span style="font-family: Fraunces, Georgia, serif; font-size: 18px">{{t.w}}</span><span style="font-family: 'Space Mono', monospace; font-size: 9px; color: #6b665c; text-transform: uppercase">{{t.short}}</span></button></sc-for>
</div>
<button style="flex: none; height: 52px; padding: 0 24px; border-radius: 999px; border: 0; background: #EFEAE0; color: #1b1a17; font-weight: 600; font-size: 14px; cursor: pointer">Name from the tray →</button>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":900}}'>
const DATA = __DATA__;
const NOT_NAMES = new Set(['o', 's', 'za', 'Mar', 'Nov', 'Shelf', 'Book', 'Con']);
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { d: 1, j: 2, tray: [{ w: 'Muninn', short: 'Folklore' }] }; }
  renderVals() {
    const s = this.state, V = DATA.views;
    const go = (d, j) => (e) => { if (e && e.preventDefault) e.preventDefault(); this.setState({ d, j }); };
    const drawers = V.map((v, i) => ({ label: v.label, count: v.words.length, pick: go(i, null),
      style: 'display: flex; align-items: center; justify-content: space-between; width: ' + (s.d === i ? 268 : 236) + 'px; height: 92px; box-sizing: border-box; padding: 0 18px 0 14px; border: 1px solid #8a7243; border-radius: 4px; cursor: pointer; transition: width .4s; background: ' + (s.d === i ? '#c9b48a' : '#d9c9a5') + '; box-shadow: ' + (s.d === i ? '6px 6px 0 #1b1a1722' : '0 3px 0 #1b1a1722') }));
    const crumbs = [{ label: 'Cabinet', go: go(null, null) }];
    if (s.d !== null) crumbs.push({ label: V[s.d].label, go: go(s.d, null) });
    if (s.d !== null && s.j !== null) crumbs.push({ label: V[s.d].words[s.j].w, go: go(s.d, s.j) });
    crumbs.forEach((c, i) => { const last = i === crumbs.length - 1;
      c.style = 'text-decoration: none; color: ' + (last ? '#1b1a17' : '#9A4F12') + '; padding: 12px 0';
      c.sep = last ? 'display: none' : 'color: #a39d90'; });
    const v = s.d !== null ? V[s.d] : null, w = v && s.j !== null ? v.words[s.j] : null;
    const inTray = w && s.tray.some(t => t.w === w.w);
    let spec = { src: '', facet: '', gloss: '', parts: [] }, kin = [];
    if (w) {
      const parts = w.parts || [w.w];
      spec = { src: w.src, facet: w.facet, gloss: w.gloss,
        parts: parts.map(t => { const name = w.parts && !NOT_NAMES.has(t);
          return { t, cap: name ? 'a name' : '', capStyle: "display: block; font-family: 'Space Mono', monospace; font-size: 10px; letter-spacing: 0.1em; text-transform: uppercase; color: #9A4F12; margin-top: 6px; text-align: center",
            style: 'display: inline-flex; flex-direction: column; align-items: center; font-family: Fraunces, Georgia, serif; font-weight: 340; letter-spacing: -0.03em; line-height: 0.95; font-size: ' + (w.w.length > 14 ? 64 : 104) + 'px; ' + (w.parts ? (name ? 'color: #1b1a17; transform: translateY(-14px); padding: 0 6px; border-bottom: 3px solid #9A4F12' : 'color: #a39d90') : 'color: #1b1a17') }; }) };
      V.forEach((ov, oi) => { if (oi === s.d) return; ov.words.forEach((x, xj) => { if (x.facet === w.facet && kin.length < 7) kin.push({ w: x.w, drawer: ov.short, open: go(oi, xj) }); }); });
    }
    return {
      drawers, crumbs, spec, kin,
      atCabinet: s.d === null, atDrawer: s.d !== null && s.j === null, atSpecimen: !!w,
      index: V.map((cv, ci) => ({ label: cv.label, items: cv.words.map((x, xj) => ({ w: x.w, open: go(ci, xj) })) })),
      specimens: v ? v.words.map((x, xj) => ({ w: x.w, src: x.src, gloss: x.gloss, open: go(s.d, xj),
        style: 'position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: 6px; text-align: left; background: #f8f4ea; border: 1px solid #1b1a171f; border-radius: 3px; padding: 18px 18px 16px; cursor: pointer; min-height: 132px; box-shadow: 0 1px 0 #1b1a1710' + (s.tray.some(t => t.w === x.w) ? '; outline: 2px solid #9A4F12' : '') })) : [],
      keep: () => { if (!w) return; this.setState({ tray: inTray ? s.tray.filter(t => t.w !== w.w) : s.tray.concat([{ w: w.w, short: v.short }]) }); },
      keepLabel: inTray ? 'In the tray · take it out' : 'Keep in the tray',
      keepStyle: 'margin-top: 30px; height: 48px; padding: 0 22px; border-radius: 999px; cursor: pointer; font-weight: 600; font-size: 14px; ' + (inTray ? 'background: none; color: #1b1a17; border: 1px solid #1b1a17' : 'background: #1b1a17; color: #EFEAE0; border: 0'),
      tray: s.tray.map(t => ({ ...t, remove: () => this.setState({ tray: s.tray.filter(x => x.w !== t.w) }) })),
      trayCount: s.tray.length === 1 ? '1 kept' : s.tray.length + ' kept', trayEmpty: s.tray.length === 0
    };
  }
}
</script>
</body>
</html>
'''
open('../comps/project/Cabinet.dc.html','w').write(html.replace('__DATA__', DATA))
