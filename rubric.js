/* ============================================================================
   Conviction Rubric + the naming call — shared by /engine and /studio.

   The model does the judging (eight 1–5 ratings and any gate it trips); this
   file does the arithmetic, so a score always means the same thing:

     score = Σ weight × rating      (4 criteria ×3, 4 criteria ×2, ratings 1–5 → max 100)
     tier  = 85+ exceptional (ship) · 70 strong · 55 workable · below 55 cut
     gate  = G1–G9; a KILL gate takes a name out whatever it scores.

   Same rubric as the Library Names rounds (Nov 2026).
   ========================================================================== */
(function () {
  'use strict';

  const CRITERIA = [
    { key: 'imagery',         label: 'Imagery',           w: 3, def: 'Plants a concrete picture you can see, and could draw.' },
    { key: 'memorability',    label: 'Memorability',      w: 3, def: 'Heard once, recalled tomorrow.' },
    { key: 'distinctiveness', label: 'Distinctiveness',   w: 3, def: 'Stands apart from the category and its near neighbours.' },
    { key: 'wrongness',       label: 'Special wrongness', w: 3, def: 'A slightly wrong, unexpected fit that makes you look twice: the spark.' },
    { key: 'suggestiveness',  label: 'Suggestiveness',    w: 2, def: 'Hints at what the thing does without describing it.' },
    { key: 'resonance',       label: 'Resonance',         w: 2, def: 'Carries the feeling of the brief; emotional pull.' },
    { key: 'sound',           label: 'Sound',             w: 2, def: 'Good in the mouth: rhythm, stress, passes the phone test.' },
    { key: 'range',           label: 'Range',             w: 2, def: 'Room to grow: more products, audiences, markets.' },
  ];

  const GATES = [
    { code: 'G1', label: 'Say-ability',         def: 'Cannot be said once and spelled: hyphens, homophones, unclear stress.' },
    { code: 'G2', label: 'Collision',           def: 'A known brand, product or mark already owns it in or near this space.' },
    { code: 'G3', label: 'Restrictive',         def: 'Boxes the brand into one product, audience or mood.' },
    { code: 'G4', label: 'Curse of knowledge',  def: 'The meaning only lands for insiders or after it is explained.' },
    { code: 'G5', label: 'Forced',              def: 'A strained pun or construction you can feel being made.' },
    { code: 'G6', label: 'AI slop',             def: 'Suffix soup, Category+Modifier, thesaurus word, fake Latin.' },
    { code: 'G7', label: 'Bad second meaning',  def: 'A negative, silly or embarrassing other reading.' },
    { code: 'G8', label: 'Unownable / generic', def: 'A plain descriptive word that cannot be protected or owned.' },
    { code: 'G9', label: 'Tame',                def: 'Safe, expected, no spark.' },
  ];
  const GATE = Object.fromEntries(GATES.map(g => [g.code, g]));

  const TIERS = [
    { min: 85, key: 'exceptional', label: 'Exceptional', note: 'ship tier' },
    { min: 70, key: 'strong',      label: 'Strong',      note: '' },
    { min: 55, key: 'workable',    label: 'Workable',    note: '' },
    { min: 0,  key: 'cut',         label: 'Cut',         note: '' },
  ];

  /* ---------- arithmetic ---------- */
  const clamp = r => Math.max(1, Math.min(5, Math.round(Number(r) || 1)));
  function score(ratings) {
    return CRITERIA.reduce((s, c) => s + c.w * clamp((ratings || {})[c.key]), 0);
  }
  function tier(s) { return TIERS.find(t => s >= t.min); }
  function killed(c) { return (c.gates || []).some(g => g.severity === 'kill'); }

  /** Adds .score, .tier and .killed to every candidate, sorts each lens by score,
      and returns the recommended five (highest-scoring names that no gate kills). */
  function evaluate(d) {
    const all = [];
    (d.lenses || []).forEach(L => {
      (L.candidates || []).forEach(c => {
        c.score = score(c.ratings);
        c.tier = tier(c.score);
        c.killed = killed(c);
        c.lens = L.lens;
        all.push(c);
      });
      L.candidates = (L.candidates || []).sort((a, b) => (a.killed - b.killed) || (b.score - a.score));
    });
    d.five = all.filter(c => !c.killed).sort((a, b) => b.score - a.score).slice(0, 5);
    d.shipCount = all.filter(c => !c.killed && c.score >= 85).length;
    return d;
  }

  /* ---------- the brief to the model ---------- */
  const RUBRIC_TEXT =
`THE CONVICTION RUBRIC — judge every candidate with it, honestly, for THIS brand.

1) Gates. Check each name against G1–G9. Record only the gates it actually trips, each with a severity:
   "mild" (a real cost, live with it), "serious" (needs a fix or a second word), or "kill" (the name is out).
${GATES.map(g => `   ${g.code} ${g.label}: ${g.def}`).join('\n')}

2) Ratings. Rate each criterion 1–5 (5 = as good as any great name you know; 3 = fine; 1 = absent):
${CRITERIA.map(c => `   ${c.label} (×${c.w}): ${c.def}`).join('\n')}
   The score is computed from your ratings (max 100). 85+ is the ship tier, and it is rare: most rounds produce none
   or one or two. 70–84 is strong, 55–69 workable, under 55 cut. Do not inflate: a 5 is earned.
   Imagery, memorability, distinctiveness and special wrongness outrank a clean, safe name.`;

  const NAME_SYS =
`You are a master brand-naming strategist (Lexicon, Eat My Words, "How to Name Anything"). Metaphor-driven, never thesaurus-driven. Great names plant a concrete image and compress a story.

You name through MANY LENSES. For this idea, choose the 4–6 that genuinely fit (not all), and give 3 real candidates through each.

THE LENSES:
- Hidden Construction: a real word from the category hides inside the name (Ace & Tate → "acetate"; San Francisco → Cisco).
- Metaphor / Facet: a concrete object that IS the function (Stripe = the magnetic stripe on a card).
- Mythology / History: a myth, practice or figure whose story maps to the ambition (Nike; Bluetooth, the king who united Denmark).
- Linguistic Borrowing: a word another language already has for the exact idea (Tenue, from "Tenue de Nîmes").
- Identity / Place: founder, geography or heritage as provenance (Patagonia).
- Contradiction: productive tension (Liquid Death; Impossible Foods).
- Invented: coined from recognisable morphemes (Figma ← figure); never random syllables.
- Evocative: a familiar word in a surprising context (Apple; Oyster).
- Curious Instrument / Object: a real object or mechanism that does something uncanny (Planchette; Moondial).

RULES:
- No AI slop: no -ly/-ify/-able/-ora/-ix suffixes, no Category+Modifier (CloudSync), no thesaurus words (Apex, Zenith), no vacant corporate words (Labs, Hub), no fake Latin.
- Every name needs a real 15-second origin story and has to pass the phone test.
- If a name is already a well-known brand or product in or near this space, say so (G2) — you are the first screen, not the last.
- Match the user's stated feeling and tone.

${RUBRIC_TEXT}

Finally write a verdict: two or three plain sentences. Say how many names reach 85 (it may be none), which one you would argue for, and why.

Answer only with the JSON the schema asks for.`;

  /* ---------- structured-output schema ---------- */
  const str = (description) => ({ type: 'string', description });
  const obj = (properties) => ({ type: 'object', properties, required: Object.keys(properties), additionalProperties: false });
  const SCHEMA = obj({
    read_back: str('One sentence: what the user is building, in your own words.'),
    routing_rationale: str('Why these particular lenses fit (2–3 sentences).'),
    verdict: str('2–3 sentences: how many reach 85, which you would argue for, why.'),
    lenses: {
      type: 'array',
      items: obj({
        lens: str('Lens name.'),
        why_this_lens: str('Why this lens fits this brand.'),
        candidates: {
          type: 'array',
          items: obj({
            name: str('The name.'),
            say: str('How to say it, e.g. "plan-SHET, two syllables, stress at the end".'),
            mechanism: str('The core idea in one line: the hidden word, the myth, the metaphor.'),
            story: str('15-second origin story.'),
            surface: str('What it reads as at face value.'),
            hidden: str('The deeper layer, or "" if none.'),
            ratings: obj(Object.fromEntries(CRITERIA.map(c => [c.key, { type: 'integer', description: `${c.label}, 1–5.` }]))),
            gates: {
              type: 'array',
              description: 'Only the gates this name trips; [] if none.',
              items: obj({
                code: { type: 'string', enum: GATES.map(g => g.code) },
                severity: { type: 'string', enum: ['mild', 'serious', 'kill'] },
                note: str('One short line: what exactly trips it.'),
              }),
            },
            risk: str('The honest main weakness.'),
          }),
        },
      }),
    },
  });

  /* ---------- the call ---------- */
  const API = 'https://api.anthropic.com/v1/messages';
  function headers(apiKey) {
    return {
      'content-type': 'application/json',
      'x-api-key': apiKey,
      'anthropic-version': '2026-10-21',
      'anthropic-beta': 'server-side-fallback-2026-07-01',
      'anthropic-dangerous-direct-browser-access': 'true',
    };
  }

  /** POST a Messages request that must come back as JSON matching `schema`. */
  async function askJSON({ apiKey, model, system, user, schema, effort = 'high', maxTokens = 32000 }) {
    const res = await fetch(API, {
      method: 'POST',
      headers: headers(apiKey),
      body: JSON.stringify({
        model,
        max_tokens: maxTokens,
        system,
        output_config: { effort, format: { type: 'json_schema', schema } },
        fallbacks: 'default',
        messages: [{ role: 'user', content: user }],
      }),
    });
    if (!res.ok) {
      const e = await res.json().catch(() => ({}));
      throw new Error((e.error && e.error.message) || ('HTTP ' + res.status));
    }
    const data = await res.json();
    if (data.stop_reason === 'refusal') throw new Error('The model declined this request.');
    if (data.stop_reason === 'max_tokens') throw new Error('The answer ran out of room. Try again, or shorten the idea.');
    const text = (data.content || []).find(b => b.type === 'text');
    if (!text) throw new Error('No answer came back.');
    return JSON.parse(text.text);
  }

  async function name({ apiKey, model, idea }) {
    const d = await askJSON({
      apiKey, model, system: NAME_SYS, schema: SCHEMA,
      user: 'Name this. Be specific, surprising and honest.\n\n' + idea,
    });
    return evaluate(d);
  }

  /* ---------- domains: a first screen over RDAP (404 = likely free) ---------- */
  const TLDS = ['com', 'app', 'co', 'io'];
  function slug(n) { return String(n).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]/g, ''); }
  async function rdap(domain) {
    try {
      const r = await fetch('https://rdap.org/domain/' + domain, { headers: { accept: 'application/rdap+json' } });
      if (r.status === 404) return { domain, state: 'free' };
      if (!r.ok) return { domain, state: 'unknown' };
      const j = await r.json();
      const reg = (j.events || []).find(e => e.eventAction === 'registration');
      return { domain, state: 'taken', year: reg ? String(reg.eventDate).slice(0, 4) : '' };
    } catch (e) { return { domain, state: 'unknown' }; }
  }
  function checkDomains(n) { const s = slug(n); return Promise.all(TLDS.map(t => rdap(s + '.' + t))); }

  /* ---------- rendering (pages bring their own layout; this adds the rubric parts) ---------- */
  const esc = s => (s == null ? '' : String(s)).replace(/[&<>"]/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[m]));

  const CSS = `
.rb-verdict{font-size:15px;line-height:1.6;max-width:64ch;border-left:2px solid var(--accent);padding-left:14px;margin:0 0 30px}
.rb-five{margin:0 0 44px}
.rb-five h3,.rb-sec{font-family:var(--fm);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--soft);font-weight:400;margin-bottom:12px}
.rb-row{display:flex;align-items:baseline;gap:14px;padding:12px 0;border-top:1px solid var(--line);cursor:pointer}
.rb-row:hover .rb-nm{color:var(--accent)}
.rb-row .rb-k{font-family:var(--fm);font-size:11px;color:var(--dim);width:22px;flex:none}
.rb-row .rb-nm{font-family:var(--fd);font-weight:380;font-size:26px;letter-spacing:-.01em;flex:1;transition:color .2s}
.rb-row .rb-l{font-family:var(--fm);font-size:10.5px;color:var(--soft);text-transform:uppercase;letter-spacing:.06em}
.rb-row .rb-s{font-family:var(--fm);font-size:13px;color:var(--accent);font-weight:700;width:30px;text-align:right}
.rb-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:9px}
.rb-chip{font-family:var(--fm);font-size:10px;border:1px solid var(--line);border-radius:999px;padding:2px 7px;color:var(--soft)}
.rb-chip.serious{border-color:#e8a24c66;color:var(--accent)}
.rb-chip.kill{border-color:#e05a4a;color:#e05a4a}
.ncard.rb-dead .nm{text-decoration:line-through;text-decoration-color:#e05a4a;opacity:.55}
.rb-crit{margin-top:14px}
.rb-c{display:grid;grid-template-columns:142px 1fr 22px;align-items:center;gap:10px;padding:4px 0;font-size:12px}
.rb-c .rb-cl{color:var(--soft)}.rb-c .rb-cl small{color:var(--dim);font-family:var(--fm);font-size:10px}
.rb-bar{display:flex;gap:3px}.rb-bar i{height:6px;flex:1;border-radius:2px;background:#ffffff14}.rb-bar i.on{background:var(--accent)}
.rb-c .rb-cv{font-family:var(--fm);font-size:11px;text-align:right}
.rb-gates{margin-top:14px}
.rb-g{display:flex;gap:10px;padding:7px 0;border-top:1px solid var(--line);font-size:12.5px;line-height:1.5}
.rb-g .rb-gc{font-family:var(--fm);font-size:10.5px;flex:none;width:58px;padding-top:1px;color:var(--soft)}
.rb-g.kill .rb-gc{color:#e05a4a}.rb-g.serious .rb-gc{color:var(--accent)}
.rb-say{color:var(--soft);font-size:12.5px;margin:-4px 0 10px;font-style:italic}
.rb-dom{margin-top:16px;border-top:1px solid var(--line);padding-top:14px}
.rb-dom button{font-family:var(--fm);font-size:11px;letter-spacing:.06em;text-transform:uppercase;background:none;border:1px solid var(--line);color:var(--ink);border-radius:999px;padding:7px 12px;cursor:pointer}
.rb-dom button:hover{border-color:var(--accent)}
.rb-dl{display:grid;grid-template-columns:1fr 1fr;gap:4px 14px;margin-top:10px;font-family:var(--fm);font-size:11.5px}
.rb-dl .free{color:var(--accent);font-weight:700}.rb-dl .taken,.rb-dl .unknown{color:var(--soft)}
.rb-fine{font-size:11px;color:var(--dim);margin-top:8px;line-height:1.5}
`;
  function injectCSS() {
    if (document.getElementById('rb-css')) return;
    const s = document.createElement('style'); s.id = 'rb-css'; s.textContent = CSS; document.head.appendChild(s);
  }

  function chips(c) {
    return (c.gates || []).length
      ? `<div class="rb-chips">${c.gates.map(g => `<span class="rb-chip ${esc(g.severity)}" title="${esc((GATE[g.code] || {}).label)}: ${esc(g.note)}">${esc(g.code)}${g.severity === 'kill' ? ' kill' : ''}</span>`).join('')}</div>`
      : '';
  }

  /** Verdict + recommended five + lens blocks. Every clickable item carries data-l / data-c. */
  function resultsHtml(d) {
    let h = `<div class="readback">${esc(d.read_back)}</div><div class="routing">${esc(d.routing_rationale)}</div>`;
    if (d.verdict) h += `<p class="rb-verdict">${esc(d.verdict)}</p>`;
    if (d.five.length) {
      h += `<div class="rb-five"><h3>The recommended ${d.five.length === 5 ? 'five' : d.five.length}</h3>`;
      d.five.forEach((c, i) => {
        const li = d.lenses.findIndex(L => L.candidates.includes(c)), ci = d.lenses[li].candidates.indexOf(c);
        h += `<div class="rb-row" data-l="${li}" data-c="${ci}"><span class="rb-k">0${i + 1}</span><span class="rb-nm">${esc(c.name)}</span><span class="rb-l">${esc(c.tier.label)}</span><span class="rb-s">${c.score}</span></div>`;
      });
      h += `</div>`;
    }
    h += `<div class="rb-sec">The pull, by lens</div>`;
    d.lenses.forEach((L, li) => {
      h += `<div class="lensblock"><div class="lenshead"><span class="n">${esc(L.lens)}</span></div><div class="lenswhy">${esc(L.why_this_lens)}</div><div class="namegrid">`;
      L.candidates.forEach((c, ci) => {
        h += `<div class="ncard${c.killed ? ' rb-dead' : ''}" data-l="${li}" data-c="${ci}"><div class="nm">${esc(c.name)}</div><div class="mech">${esc(c.mechanism)}</div>${chips(c)}<div class="sc"><span>${c.killed ? 'killed at the gate' : esc(c.tier.label)}</span><b>${c.score}/100</b></div></div>`;
      });
      h += `</div></div>`;
    });
    return h;
  }

  /** The verdict sheet body for one candidate. */
  function sheetHtml(L, c) {
    const layers = [['Surface', c.surface], ['Hidden', c.hidden]].filter(x => x[1]);
    const crit = CRITERIA.map(k => {
      const r = clamp((c.ratings || {})[k.key]);
      return `<div class="rb-c" title="${esc(k.def)}"><span class="rb-cl">${esc(k.label)} <small>×${k.w}</small></span><span class="rb-bar">${[1, 2, 3, 4, 5].map(i => `<i class="${i <= r ? 'on' : ''}"></i>`).join('')}</span><span class="rb-cv">${r}</span></div>`;
    }).join('');
    const gates = (c.gates || []).map(g => `<div class="rb-g ${esc(g.severity)}"><span class="rb-gc">${esc(g.code)} ${esc(g.severity)}</span><span><b>${esc((GATE[g.code] || {}).label)}.</b> ${esc(g.note)}</span></div>`).join('');
    return `<span class="lns">${esc(L.lens)}</span><h2>${esc(c.name)}</h2>
      ${c.say ? `<div class="rb-say">${esc(c.say)}</div>` : ''}
      <div class="mech2">${esc(c.mechanism)}</div>
      <div class="story story2">${esc(c.story)}</div>
      ${layers.length ? `<div class="layers">${layers.map(l => `<div class="ly"><span class="n">${l[0]}</span><span>${esc(l[1])}</span></div>`).join('')}</div>` : ''}
      <div class="scoreh"><div class="n">${c.score}<small>/100</small></div><div class="t" style="font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:${c.killed ? '#e05a4a' : 'var(--soft)'}">${c.killed ? 'Killed at the gate' : esc(c.tier.label) + (c.tier.note ? ' · ' + c.tier.note : '')}</div></div>
      <div class="rb-crit">${crit}</div>
      ${gates ? `<div class="rb-gates">${gates}</div>` : ''}
      ${c.risk ? `<div class="risk risk2"><b>The risk</b>${esc(c.risk)}</div>` : ''}
      <div class="rb-dom"><button data-rb-dom="${esc(c.name)}">Check domains</button><div class="rb-dl"></div>
      <div class="rb-fine">A first screen over RDAP: "free?" means no registration record answered, likely but unconfirmed. Trademarks are not checked here.</div></div>`;
  }

  /** Wire the "Check domains" button inside a rendered sheet. */
  function wireSheet(root) {
    const b = root.querySelector('[data-rb-dom]'); if (!b) return;
    b.onclick = async () => {
      b.disabled = true; b.textContent = 'Checking…';
      const out = root.querySelector('.rb-dl');
      const rows = await checkDomains(b.dataset.rbDom);
      out.innerHTML = rows.map(r => `<span>${esc(r.domain)}</span><span class="${r.state}">${r.state === 'free' ? 'free?' : r.state === 'taken' ? 'taken' + (r.year ? ' ' + r.year : '') : 'no answer'}</span>`).join('');
      b.textContent = 'Checked';
    };
  }

  window.Rubric = { CRITERIA, GATES, TIERS, score, tier, evaluate, name, askJSON, checkDomains, resultsHtml, sheetHtml, wireSheet, injectCSS, esc };
})();
