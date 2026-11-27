# Setup form (Form 1)

Used in step 1a of `SKILL.md`. If the host can render HTML widgets with scripts (for example Claude's Visualizer `show_widget`), pass the HTML in the code block below as the widget code, translating the visible labels to the user's language first. It only calls `sendPrompt` with the user's choices; it makes no network requests.

```html
<h2 class="sr-only">Mock interview setup: role, company, stage, answer mode and length</h2>
<style>
.mi-wrap{background:var(--surface-2);border:0.5px solid var(--border);border-radius:12px;padding:1rem 1.25rem;margin:0.5rem 0}
.mi-q{font-size:14px;font-weight:500;margin:1.25rem 0 0.5rem}
.mi-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:8px}
.mi-opt{display:flex;gap:10px;align-items:flex-start;text-align:left;padding:10px 12px;border-radius:12px;border:0.5px solid var(--border-strong);background:transparent;cursor:pointer;color:var(--text-primary)}
.mi-opt[aria-pressed="true"]{background:var(--bg-accent);border-color:var(--border-accent);color:var(--text-accent)}
.mi-pill{padding:6px 14px;border-radius:var(--radius);border:0.5px solid var(--border-strong);background:transparent;cursor:pointer;font-size:13px;color:var(--text-primary)}
.mi-pill[aria-pressed="true"]{background:var(--bg-accent);border-color:var(--border-accent);color:var(--text-accent)}
.mi-t{font-size:13px;font-weight:500;display:block}.mi-s{font-size:11px;color:var(--text-muted);display:block}
.mi-bubble{position:absolute;top:-30px;transform:translateX(-50%);background:var(--fill-primary);color:var(--on-primary);font-size:12px;font-weight:500;padding:2px 8px;border-radius:var(--radius);white-space:nowrap;pointer-events:none}
.mi-g{font-size:12px;color:var(--text-secondary);margin:0.75rem 0 0.4rem}
.mi-err{font-size:13px;color:var(--text-danger);margin-top:6px}
</style>
<div class="mi-wrap">
  <div style="display:flex;align-items:center;gap:8px;font-size:14px;font-weight:500;color:var(--text-secondary)"><i class="ti ti-file-text" style="font-size:18px" aria-hidden="true"></i>Mock interview setup</div>

  <p class="mi-q">Which role do you want to practise?</p>
  <div id="mi-role">
  <p class="mi-g">Consulting &amp; strategy</p>
  <div class="mi-grid">
    <button type="button" class="mi-opt" data-v="Management Consulting"><i class="ti ti-presentation-analytics" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Management Consulting</span><span class="mi-s">MBB, Big 4, case</span></span></button>
    <button type="button" class="mi-opt" data-v="Business / Data Analyst"><i class="ti ti-chart-bar" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Business / Data Analyst</span><span class="mi-s">SQL, metrics, A/B</span></span></button>
  </div>
  <p class="mi-g">Marketing, sales &amp; product</p>
  <div class="mi-grid">
    <button type="button" class="mi-opt" data-v="Marketing / Brand Management"><i class="ti ti-speakerphone" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Marketing / Brand</span><span class="mi-s">FMCG brand case</span></span></button>
    <button type="button" class="mi-opt" data-v="Product Management"><i class="ti ti-layout-board" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Product Management</span><span class="mi-s">APM, product sense</span></span></button>
    <button type="button" class="mi-opt" data-v="Sales & Business Development"><i class="ti ti-briefcase" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Sales &amp; BD</span><span class="mi-s">Role-play, pitch</span></span></button>
  </div>
  <p class="mi-g">Finance &amp; accounting</p>
  <div class="mi-grid">
    <button type="button" class="mi-opt" data-v="Investment Banking Analyst"><i class="ti ti-building-bank" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Investment Banking</span><span class="mi-s">IBD analyst</span></span></button>
    <button type="button" class="mi-opt" data-v="Private Banking / Wealth Management"><i class="ti ti-diamond" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Private Banking / WM</span><span class="mi-s">Incl. apprenticeships</span></span></button>
    <button type="button" class="mi-opt" data-v="Sales & Trading"><i class="ti ti-arrows-exchange" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Sales &amp; Trading</span><span class="mi-s">Markets</span></span></button>
    <button type="button" class="mi-opt" data-v="Equity Research / Investment Analyst"><i class="ti ti-file-analytics" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Equity Research</span><span class="mi-s">Stock pitch</span></span></button>
    <button type="button" class="mi-opt" data-v="Financial Analyst"><i class="ti ti-report-money" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Financial Analyst</span><span class="mi-s">FP&amp;A, bank finance</span></span></button>
    <button type="button" class="mi-opt" data-v="Audit & Accounting"><i class="ti ti-calculator" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Audit &amp; Accounting</span><span class="mi-s">Big 4, mid-tier</span></span></button>
    <button type="button" class="mi-opt" data-v="Quantitative Trading"><i class="ti ti-chart-candle" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Quant Trading</span><span class="mi-s">Mental maths, games</span></span></button>
    <button type="button" class="mi-opt" data-v="Quant / Data Research Analyst"><i class="ti ti-database" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Quant / Data Research</span><span class="mi-s">SQL, pandas, stats</span></span></button>
  </div>
  <p class="mi-g">Operations &amp; people</p>
  <div class="mi-grid">
    <button type="button" class="mi-opt" data-v="Operations & Supply Chain"><i class="ti ti-truck-delivery" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Operations &amp; Supply Chain</span><span class="mi-s">Area manager, SCM</span></span></button>
    <button type="button" class="mi-opt" data-v="Human Resources"><i class="ti ti-users-group" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Human Resources</span><span class="mi-s">HR graduate</span></span></button>
    <button type="button" class="mi-opt" data-v="Management Trainee / Graduate Programme"><i class="ti ti-rocket" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Management Trainee</span><span class="mi-s">Rotational, AC</span></span></button>
  </div>
  <div class="mi-grid" style="margin-top:8px">
    <button type="button" class="mi-opt" data-v="Other"><i class="ti ti-pencil" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Other role</span><span class="mi-s">Type it in</span></span></button>
  </div>
  </div>
  <input type="text" id="mi-role-other" placeholder="Risk Analyst" style="width:100%;margin-top:8px" hidden>
  <div class="mi-err" id="mi-role-err" hidden>Pick a role first</div>

  <p class="mi-q">Specific company (optional)</p>
  <input type="text" id="mi-company" placeholder="e.g. McKinsey, L'Oréal, Google. Leave blank to choose next" style="width:100%">

  <p class="mi-q">Which stage?</p>
  <div class="mi-grid" id="mi-stage">
    <button type="button" class="mi-opt" data-v="Online test"><i class="ti ti-clock" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Online test</span><span class="mi-s">Timed test, OA</span></span></button>
    <button type="button" class="mi-opt" data-v="HireVue"><i class="ti ti-video" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">HireVue</span><span class="mi-s">One-way video</span></span></button>
    <button type="button" class="mi-opt" data-v="First round" aria-pressed="true"><i class="ti ti-phone" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">First round</span><span class="mi-s">First live interview</span></span></button>
    <button type="button" class="mi-opt" data-v="Superday"><i class="ti ti-users" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Superday / final round</span><span class="mi-s">Back-to-back finals</span></span></button>
    <button type="button" class="mi-opt" data-v="Full process"><i class="ti ti-route" style="font-size:20px" aria-hidden="true"></i><span><span class="mi-t">Full process</span><span class="mi-s">Start to finish</span></span></button>
  </div>

  <p class="mi-q">How do you want to answer?</p>
  <div style="display:flex;flex-wrap:wrap;gap:8px" id="mi-mode">
    <button type="button" class="mi-pill" data-v="Match real interview" aria-pressed="true">Like the real thing (recommended)</button>
    <button type="button" class="mi-pill" data-v="Typing">Type everything</button>
    <button type="button" class="mi-pill" data-v="Voice mode">Speak everything</button>
  </div>

  <p class="mi-q">How much time do you have?</p>
  <div style="display:flex;align-items:center;gap:12px;padding-top:28px">
    <span style="font-size:12px;color:var(--text-secondary)">15</span>
    <div style="position:relative;flex:1">
      <span class="mi-bubble" id="mi-bubble">30 min</span>
      <input type="range" id="mi-min" min="15" max="90" step="15" value="30" style="width:100%" aria-label="Interview length (minutes)">
    </div>
    <span style="font-size:12px;color:var(--text-secondary)">90</span>
  </div>

  <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:1.5rem;border-top:0.5px solid var(--border);padding-top:1rem">
    <button type="button" id="mi-skip">Skip</button>
    <button type="button" id="mi-go">Continue ↗</button>
  </div>
</div>
<script>
(function(){
  function single(id,onPick){var box=document.getElementById(id);box.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;box.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed','false')});b.setAttribute('aria-pressed','true');if(onPick)onPick(b.dataset.v)})}
  function val(id){var b=document.querySelector('#'+id+' button[aria-pressed="true"]');return b?b.dataset.v:''}
  var other=document.getElementById('mi-role-other'),err=document.getElementById('mi-role-err'),comp=document.getElementById('mi-company'),go=document.getElementById('mi-go');
  single('mi-role',function(v){other.hidden=(v!=='Other');err.hidden=true});
  single('mi-stage');single('mi-mode');
  other.addEventListener('input',function(){err.hidden=true});
  comp.addEventListener('input',function(){go.textContent=comp.value.trim()?'Start interview ↗':'Continue ↗'});
  var r=document.getElementById('mi-min'),bub=document.getElementById('mi-bubble');
  function upd(){var p=(r.value-r.min)/(r.max-r.min);bub.style.left='calc('+(p*100)+'% + '+(9-p*18)+'px)';bub.textContent=Math.round(r.value)+' min'}
  r.addEventListener('input',upd);upd();
  go.addEventListener('click',function(){
    var role=val('mi-role');
    if(!role){err.textContent='Pick a role first';err.hidden=false;return}
    if(role==='Other'){if(!other.value.trim()){err.textContent='Type the role name';err.hidden=false;return}role=other.value.trim()}
    var c=comp.value.trim();
    sendPrompt('Mock interview setup — Role: '+role+' · Company: '+(c||'(none)')+' · Stage: '+(val('mi-stage')||'First round')+' · Answer mode: '+(val('mi-mode')||'Match real interview')+' · Minutes: '+Math.round(r.value));
  });
  document.getElementById('mi-skip').addEventListener('click',function(){sendPrompt('Mock interview setup — (Skipped the form, use defaults)')});
})();
</script>
```
