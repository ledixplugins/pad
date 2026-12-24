# Camada visual da família (Ledix) para os apps web. Uma fonte só: grava em pad/style.css e tone/src/template.html, entre os marcadores.
# Uso: python3 tools/visual/gera.py [pasta do tone]   (precisa de fonttools e brotli). Depois, no Tone: python3 build.py
# © 2026 Thiago Rodrigo Galvão (Ledix Plugins). ID: AURA-PD-TRG-2026
import base64,math,re,io,sys,os
AQUI=os.path.dirname(os.path.abspath(__file__))
from fontTools.ttLib import TTFont
f=TTFont(os.path.join(AQUI,'Archivo-var-latin.woff'),recalcTimestamp=False); f.flavor='woff2'; b=io.BytesIO(); f.save(b); F=base64.b64encode(b.getvalue()).decode()
print('fonte woff2',len(b.getvalue()), 'tnum' in {x.FeatureTag for x in f['GSUB'].table.FeatureList.FeatureRecord} if 'GSUB' in f else None, [c for c in '—·±×…°♯♭øΔ−→' if ord(c) not in f.getBestCmap()])
dots=''.join("<circle cx='%.1f' cy='%.1f' r='2.5'/>"%(50+44*math.sin(math.radians(a)),50-44*math.cos(math.radians(a))) for a in [-135+i*11.25 for i in range(25)])
svg=lambda c:"url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' fill='%s'>%s</svg>\")"%(c.replace('#','%23'),dots)
CSS_BASE='''/* LEDIX:INICIO — sistema visual da família (mesmo do plugin AURA Synth). Regras no DESIGN.md. Letra: Archivo (licença OFL) */
@font-face{font-family:"Ledix";src:url(data:font/woff2;base64,%s) format("woff2");font-weight:100 900;font-stretch:62%% 125%%;font-display:block}
:root{--panel:#141618;--well:#0b0c0d;--line:#2b2e33;--line2:#3b3f45;--edge:#33363b;--key:#26292d;--sel:#3a3e44;--text:#e9ebed;--muted:#aab0b7;--faint:#7d858e;--oled:#8fe6f7;--oled-dim:#5c9aa8;
  --font:"Ledix","Helvetica Neue",Helvetica,Arial,sans-serif;--mono:"Ledix","Helvetica Neue",Helvetica,Arial,sans-serif}
body{background:#191b1e;font-stretch:92%%;font-variant-numeric:tabular-nums;word-spacing:.08em}
.prog .ac{word-spacing:.45em}
/* superfícies chapadas */
.panel,.p-browse,.st-sec,.song{background:var(--panel);border:1px solid var(--line);box-shadow:none}
.sec-t,h3{font-weight:750;font-stretch:104%%;letter-spacing:.12em;color:var(--text)}
.sec-t em{font-stretch:92%%}
.oled,.disp,.stepname,.lcd,.lcdline,.stepper b,.chip{background:var(--well);border:1px solid var(--edge);box-shadow:none}
.oled .txt b,.oled .txt span,.dk,.big,.tomnome,.chip,.stepname::after,.stepper b,.bpm input,.tile.ativo .a{text-shadow:none!important}
.oled .txt b{font-weight:600;letter-spacing:.03em}.big,.tomnome,.dk b,.bpm input{font-weight:600;letter-spacing:.01em}
.well,.prog .linha,.item,.mm,.mvc,select,input[type=text],input:not([type]),input[type=number],input[type=url]{background-color:var(--well);border:1px solid var(--edge);box-shadow:none}
/* botões */
.hw,.key,.tile,.fam,.song button,.mm button,.item button,.pager button,.pow,.cname,.vname{background:var(--key);border:1px solid var(--line2);border-radius:6px;box-shadow:none;color:var(--text)}
.hw{text-transform:none;letter-spacing:.01em;font-weight:600;font-size:13px}
.hw:hover,.fam:hover,.tile:hover{border-color:#6a717a}
.hw:active,.tile:active,.key:active,.fam:active{transform:none;background:#0f1113;box-shadow:none}
.hw.toggle.on,.tile.toggle.on,.tile.ativo,.fam.on{color:var(--text);background:#2c2418;border-color:var(--amber);box-shadow:none}
.hw.toggle.on svg,.tile.toggle.on svg{color:var(--amber);filter:none}
.hw.amber,.playbtn,.item button.primary{color:#17120a;background:var(--amber);border:1px solid var(--amber);box-shadow:none}
.hw.amber.on,.playbtn.playing{color:var(--amber);background:#2c2418;border-color:var(--amber);box-shadow:none}
.panic{color:#ff8d76;border-color:#6e3328}.panic i{box-shadow:none}
.midigate:not(.on){opacity:1;color:#ff8d76;border-color:#6e3328}
.tile .a,.tile.ativo .a{color:var(--text)}.tile.ativo .a,.tile.ativo .r{color:var(--amber)}.tile.tocado::after,.tile.on .dot,.led.on,.led,.meter i,.cname .led,.beat.on,.beat.first.on{box-shadow:none}
.tile span{text-transform:none;letter-spacing:0;font-weight:600}.tile .r{letter-spacing:.02em}
/* escolha entre opções: todas à vista, traço âmbar na escolhida */
.seg{background:var(--well);border:1px solid var(--edge);border-radius:6px;box-shadow:none;padding:2px}
.seg button{position:relative;background:none;border:0;border-radius:4px;box-shadow:none;color:var(--muted);text-transform:none;letter-spacing:.01em;font-weight:600;font-size:12.5px}
.seg button.on{background:var(--sel);color:#f3e6cf;box-shadow:none}
.seg button.on::after{content:"";position:absolute;left:22%%;right:22%%;bottom:3px;height:2px;background:var(--amber)}
/* abas */
#tabs{background:none;border:0;border-radius:0;box-shadow:0 1px 0 var(--edge);padding:0;gap:2px;align-self:stretch}
#tabs button{position:relative;text-transform:none;letter-spacing:.01em;font-weight:600;font-size:13.5px;border:1px solid transparent;border-bottom:0;border-radius:6px 6px 0 0;box-shadow:none}
#tabs button.on{background:var(--panel);border-color:var(--edge);box-shadow:none;color:var(--amber)}
#tabs button.on::before{content:"";position:absolute;left:12px;right:12px;top:-1px;height:2px;background:var(--amber)}
/* teclas de tom e pads */
.key{font-weight:600;background:#2c2f34}.key.sharp{background:#17191c;border-color:var(--edge);color:var(--muted)}
.key.sel{box-shadow:inset 0 0 0 2px var(--amber);border-color:var(--amber)}
.key.live{background:var(--amber);border-color:var(--amber);box-shadow:none}
.dpad{background:#1f2226;border:1px solid var(--edge);box-shadow:none;border-radius:8px}
.dpad::after{background:rgba(var(--c),.62)}.dpad b{font-weight:600;color:var(--faint)}
input#bpm,.bpm input{background:none!important;border:0!important}.playbtn.wide{text-transform:none;letter-spacing:.01em;font-size:14.5px;font-weight:650;border-radius:8px}
.beat,.led,.tile .dot{background:var(--sel);box-shadow:none}.led.on,.tile.on .dot,.beat.on{background:var(--amber)}.beat.first.on{background:var(--led)}.cname .led{background:var(--ok)}.cname.off .led{background:var(--sel)}
/* knob: alumínio e anel de pontos (a assinatura do ícone) */
.knob{--z:-150deg;background:#c3c7cc;box-shadow:0 0 0 var(--kr,4px) #0e0f11,0 0 0 calc(var(--kr,4px) + 1px) #3b3f45}
.knob::before,.knob::after{content:"";position:absolute;inset:-12px;border-radius:0;pointer-events:none;-webkit-mask:none;mask:none;background:%s center/100%% 100%% no-repeat}
.knob::after{background-image:%s;--lo:calc(min(var(--a),var(--z)) + 131deg);--hi:calc(max(var(--a)*1.02,var(--z) + 4deg) + 135deg);
  -webkit-mask:conic-gradient(from -135deg,transparent 0 var(--lo),#000 0 var(--hi),transparent 0);mask:conic-gradient(from -135deg,transparent 0 var(--lo),#000 0 var(--hi),transparent 0)}
.knob .cap::after{display:none}.knob .ind{top:4%%;width:3.4px;height:40%%;margin-left:-1.7px;background:#121315}
.knob:hover,.knob.drag{background:#dfe2e6;box-shadow:0 0 0 var(--kr,4px) #0e0f11,0 0 0 calc(var(--kr,4px) + 1px) #3b3f45}
[data-id="knob:low"],[data-id="knob:mid"],[data-id="knob:high"]{--z:0deg}
.knob-w small,.kw small,.selbox small,.stepper small,.mv small,.volmap .vm-t,.bankbar small,.master,.stepname small,.disp small,.board .whc small,.dk small,.bpm small{text-transform:none;letter-spacing:.01em;font-weight:600;color:var(--text)}
.stepname small,.disp small,.dk small,.bpm small{color:var(--oled-dim)}.mv small,.master{color:var(--muted)}
.knob-w .kv{font-weight:600}.kw.off .knob{filter:none;opacity:.4}.kw.off small{color:var(--faint)}
.pow{text-transform:none;letter-spacing:0;color:var(--muted)}.pow.on{background:#2c2418;border-color:var(--amber);color:var(--amber)}
.rocker b:last-child,.rocker.on b:first-child{background:var(--sel);color:#f3e6cf}.rocker.on b:first-child{background:var(--amber);color:#17120a}
/* faders, barras e medidores */
input[type=range]:not(.knob-src)::-webkit-slider-runnable-track{height:4px;background:var(--sel);box-shadow:none}
input[type=range]:not(.knob-src)::-webkit-slider-thumb{width:20px;height:20px;background:#c3c7cc;border:3px solid #0e0f11;box-shadow:0 0 0 1px #3b3f45}
.vf .trk,.fader .trk{background:var(--well);box-shadow:inset 0 0 0 1px var(--edge)}.vf .fill,.fader .fill{background:var(--amber)}
.vf .thumb,.fader .thumb{background:linear-gradient(180deg,#c3c7cc 0 45%%,#121315 45%% 55%%,#c3c7cc 55%%);border:1px solid #0e0f11;box-shadow:0 2px 3px rgba(0,0,0,.5)}
.chroma span.b,.nivel i,.barra i{background:var(--amber);box-shadow:none}.barra,.nivel,.cents{background:var(--well);box-shadow:inset 0 0 0 1px var(--edge)}
.check input:checked{background:var(--amber)}.lvl{background:var(--well);box-shadow:inset 0 0 0 1px var(--edge)}.lvl i.on,.lvl i.a.on,.lvl i.r.on{box-shadow:none}
.mvc.on{background:var(--amber);border-color:var(--amber)}#toast{border:1px solid var(--edge);box-shadow:0 8px 20px rgba(0,0,0,.5);background:var(--well)}
.chip,.prog .ac,.tile .a{font-weight:600}.prog .rom,.prog .tag{letter-spacing:.03em}.chroma span.n{color:var(--muted)}
/* letra legível quando há espaço */
@media (min-width:900px) and (min-height:561px){
  .knob-w small,.kw small,.selbox small,.stepper small,.mv small,.volmap .vm-t,.bankbar small,.master,.board .whc small{font-size:12px}.stepname small,.disp small,.dk small,.bpm small{font-size:11px}
  .knob-w .kv,.vv{font-size:12.5px}.tile{font-size:12.5px}.fam small,.prog .rom,.chip small,.tile .r{font-size:11px;letter-spacing:.02em;text-transform:none;font-weight:500}.oled .txt span,.dk span{font-size:12px}.pow{font-size:11px;min-height:24px}.mini,.chroma span.n,.prog .tag{font-size:11.5px}.sec-t,.sec-t em{font-size:12px}
  .hdr .hw{font-size:13px}.cname,.vname{font-size:12.5px}.mvc span{font-size:12px}.lcdline.dim{font-size:12.5px}.rocker b{font-size:11px;letter-spacing:0}
}
@media (min-width:900px) and (min-height:640px){.p-adj .knob{--ks:74px;margin:12px 14px 14px}.p-adj .knob::before,.p-adj .knob::after{inset:-14px}.p-adj .knob .ind{width:4.5px;margin-left:-2.2px}.m-side .knob{--ks:58px;margin:10px}}
@media (orientation:landscape) and (max-height:500px){
  #tabs{box-shadow:1px 0 0 var(--edge);border-radius:0;padding:0 3px 0 0}#tabs button{border-radius:6px;font-size:9.5px;letter-spacing:0;border:1px solid transparent}#tabs button.on{border-color:var(--edge)}#tabs button.on::before{left:0;right:auto;top:20%%;bottom:20%%;width:2px;height:auto}
  .tile{font-size:10.5px;letter-spacing:0}.knob-w small,.kw small,.p-adj .selbox small{font-size:10px;letter-spacing:0}.hdr .panic{font-size:11.5px}.seg button{font-size:11.5px}
  .knob{--kr:3px}.knob::before,.knob::after{inset:-9px}
}
/* LEDIX:FIM */
'''%(F,svg('#474d54'),svg('#ffab2e'))
def corta(sel):
    """separa a lista de seletores por vírgula, sem quebrar dentro de () ou []"""
    out,n,a=[],0,''
    for c in sel:
        if c in '([': n+=1
        if c in ')]': n-=1
        if c==',' and n==0: out.append(a); a=''
        else: a+=c
    return out+[a]
def enxuga(css,usados):
    """cada app recebe só as regras das classes e ids que ele tem"""
    def serve(x): return all(re.search(r'(?<![\w-])'+re.escape(n)+r'(?![\w-])',usados) for n in re.findall(r'[.#]([a-zA-Z][\w-]*)',re.sub(r'\[[^\]]*\]','',x)))
    linhas=[]
    for l in css.split('\n'):
        def troca(m):
            if m.group(1).strip().startswith('@'): return m.group(0)
            q=[x for x in corta(m.group(1)) if serve(x)]
            return ','.join(q)+'{'+m.group(2)+'}' if q else ''
        if not l.startswith(('@font-face','/*',':root')): l=re.sub(r'([^{}]+)\{([^{}]*)\}',troca,l)
        linhas.append(l)
    return re.sub(r'\n\s*(?=\n)','','\n'.join(linhas))
def poe(p,fontes,antes=None):
    s=open(p,encoding='utf-8').read()
    fora=re.sub(r'/\* LEDIX:INICIO.*?LEDIX:FIM \*/\n','',s,flags=re.S)
    CSS=enxuga(CSS_BASE,''.join(open(f,encoding='utf-8').read() for f in fontes) if fontes else re.sub(r'<style>.*?</style>','',fora,flags=re.S))
    if 'LEDIX:INICIO' in s: s=re.sub(r'/\* LEDIX:INICIO.*?LEDIX:FIM \*/\n',lambda m:CSS,s,flags=re.S)
    elif antes: i=s.index(antes); s=s[:i]+CSS+s[i:]
    else: s=s.rstrip('\n')+'\n'+CSS
    open(p,'w',encoding='utf-8').write(s)
RAIZ=os.path.join(AQUI,'..','..')
poe(os.path.join(RAIZ,'style.css'),[os.path.join(RAIZ,f) for f in ('index.html','app.js','stagelab.js','knob.js','pager.js','update.js','apoie.js')])
if len(sys.argv)>1: poe(os.path.join(sys.argv[1],'src','template.html'),None,'</style>')
