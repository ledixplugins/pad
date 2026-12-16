/*
licenca.js — AURA PAD — gratuito. © 2026 Thiago R. Galvão. Todos os direitos reservados. ID: AURA-PD-TRG-2026
   Sem teste, chave de ativação, cadastro nem servidor de licenças: o app abre direto, com todos os recursos.
   Só resta o botão "APOIE" (somente no app instalado), que abre a página de apoio do site. O valor é livre e opcional.
   window.AuraLic continua existindo, sempre como "liberado". */
(function(){
  const D=window.auraDesktop; if(!D) return;           // app web: sem botão de apoio
  const URL='https://ledixplugins.com.br/apoiar/';
  const css=document.createElement('style'); css.textContent='#apoieChip{position:fixed;right:12px;bottom:10px;z-index:9000;font:700 10px/1 "Avenir Next",Arial,sans-serif;letter-spacing:.18em;color:#ffcf8a;background:rgba(20,12,4,.85);border:1px solid #7a4c2a;border-radius:20px;padding:6px 12px;cursor:pointer}#apoieChip:hover{background:rgba(40,24,8,.95)}';
  document.head.appendChild(css);
  const chip=document.createElement('button'); chip.id='apoieChip'; chip.type='button'; chip.textContent='APOIE'; chip.title='O AURA Pad é grátis. Apoie com o valor que quiser';
  chip.onclick=()=>{ try{ D.openExternal ? D.openExternal(URL) : window.open(URL); }catch(e){ try{ if(window.auraDbg) window.auraDbg(e); }catch(_){ /* só registro */ } } };
  document.body.appendChild(chip);
  window.AuraLic={ ok:()=>true, show:()=>{}, status:()=>'licensed', _st:()=>({}), _reload:async()=>{} };
  window.__licReady=true;
})();
