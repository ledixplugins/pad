/* AURA Pad — botão "APOIE" (só no app instalado). © 2026 Thiago Rodrigo Galvão (Ledix Plugins). Todos os direitos reservados. ID: AURA-PD-TRG-2026
   Abre a página de apoio do site. O valor é livre e opcional: o app é gratuito, com todos os recursos. */
(function(){
  const D=window.auraDesktop; if(!D) return;           // app web: sem botão de apoio
  const URL='https://ledixplugins.com.br/apoiar/';
  const css=document.createElement('style'); css.textContent='#apoieChip{position:fixed;right:12px;bottom:10px;z-index:9000;font:700 10px/1 "Avenir Next",Arial,sans-serif;letter-spacing:.18em;color:#ffcf8a;background:rgba(20,12,4,.85);border:1px solid #7a4c2a;border-radius:20px;padding:6px 12px;cursor:pointer}#apoieChip:hover{background:rgba(40,24,8,.95)}';
  document.head.appendChild(css);
  const chip=document.createElement('button'); chip.id='apoieChip'; chip.type='button'; chip.textContent='APOIE'; chip.title='O AURA Pad é grátis. Apoie com o valor que quiser';
  chip.onclick=()=>D.openExternal(URL);
  document.body.appendChild(chip);
})();
