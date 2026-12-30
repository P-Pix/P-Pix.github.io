/* Tetris game C++ WebAssembly frontend. SDL and LAN are intentionally absent. */
(() => {
  'use strict';
  const isEnglish = document.documentElement.lang === 'en';
  const tr = (fr, en) => isEnglish ? en : fr;
  const scriptURL = document.currentScript.src;
  const $ = id => document.getElementById(id);
  const ctx = $('tt-board').getContext('2d');
  const types = ['','I','J','L','O','S','T','Z'];
  const colors = ['','#62cddd','#5189d1','#f4b66b','#edcf79','#6ebea8','#a689d2','#e27d85'];
  let e=null,paused=false,auto=false,last=0,aiElapsed=0,speed=1,gameOverAnnounced=false;
  const status = (text,isError=false) => {$('tt-status').textContent=text;$('tt-status').classList.toggle('error',isError);};
  const setText=(id,v)=>{const el=$(id),text=String(v);if(el.textContent!==text)el.textContent=text;};
  const formatter=new Intl.NumberFormat(isEnglish ? 'en-GB' : 'fr-FR');
  const format=n=>formatter.format(n);
  let pending=false, previousBoard=null, previousNext='';
  function reset(){
    if(!e)return;
    e.tg_reset(2026);paused=false;auto=false;aiElapsed=0;gameOverAnnounced=false;last=0;
    setText('tt-pause','Pause');setText('tt-auto',tr("Lancer l'IA","Start AI"));status(tr("Nouvelle partie — commandes clavier ou tactiles.","New game — keyboard or touch controls."));render();schedule();
  }
  function draw(){
    const s=32,view=new Uint8Array(e.memory.buffer,e.tg_view_ptr(),200);
    if(previousBoard && view.every((value,index)=>value===previousBoard[index]))return;
    previousBoard=view.slice();
    ctx.fillStyle='#0e2237';ctx.fillRect(0,0,320,640);
    for(let y=0;y<20;y++)for(let x=0;x<10;x++){
      const idx=view[y*10+x];const px=x*s,py=y*s;
      ctx.fillStyle=(x+y)%2?'#122942':'#11263d';ctx.fillRect(px+1,py+1,30,30);
      if(idx){const ghost=idx>7;const t=ghost?idx-7:idx;
        if(ghost){ctx.strokeStyle=colors[t];ctx.lineWidth=2;ctx.strokeRect(px+5,py+5,22,22);}
        else{ctx.fillStyle=colors[t];ctx.fillRect(px+2,py+2,28,28);ctx.fillStyle='rgba(255,255,255,.25)';ctx.fillRect(px+5,py+5,22,4);ctx.fillStyle='rgba(11,34,54,.16)';ctx.fillRect(px+5,py+25,22,3);}
      }
    }
  }
  function render(){
    if(!e)return;draw();
    setText('tt-score',format(e.tg_score()));setText('tt-lines',e.tg_lines());setText('tt-level',e.tg_level());setText('tt-pieces',e.tg_pieces());
    const held=e.tg_hold();setText('tt-hold',types[held]||'—');
    const items=Array.from({length:5},(_,i)=>types[e.tg_next(i)]||'?');
    const signature=items.join('');
    if(signature!==previousNext){
      previousNext=signature;const next=$('tt-next');next.textContent='';
      for(const item of items){const el=document.createElement('span');el.textContent=item;next.appendChild(el);}
    }
    const isOver=Boolean(e.tg_game_over());$('tt-overlay').hidden=!isOver;
    if(isOver)announceGameOver();
  }
  function announceGameOver(){
    if(gameOverAnnounced)return;
    gameOverAnnounced=true;auto=false;
    setText('tt-auto',tr("Lancer l'IA","Start AI"));
    status(tr("Partie terminée. Relancez une manche.","Game over. Start a new game."));
  }
  function action(n){if(!e||paused||auto||e.tg_game_over())return;e.tg_act(n);render();}
  function schedule(){
    if(!pending&&e&&!document.hidden&&!paused&&!e.tg_game_over()){
      pending=true;requestAnimationFrame(frame);
    }
  }
  function frame(now){
    pending=false;
    if(!e||document.hidden||paused||e.tg_game_over()){last=0;return;}
    const dt=last?Math.min(100,now-last):0;last=now;
    if(auto){aiElapsed+=dt*speed;let count=0;
      while(aiElapsed>=190&&count++<3&&!e.tg_game_over()){e.tg_ai();aiElapsed-=190;}
    }else e.tg_tick(Math.round(dt*speed));
    render();schedule();
  }
  document.addEventListener('visibilitychange',()=>{last=0;schedule();});
  $('tt-reset').addEventListener('click',reset);
  $('tt-pause').addEventListener('click',()=>{if(!e||e.tg_game_over())return;paused=!paused;last=0;schedule();setText('tt-pause',paused?tr("Reprendre","Resume"):'Pause');status(paused?tr("Partie en pause.","Game paused."):auto?tr("Pilote automatique actif.","Autoplayer active."):tr("Jeu repris.","Game resumed."));});
  $('tt-auto').addEventListener('click',()=>{if(!e||e.tg_game_over())return;auto=!auto;paused=false;aiElapsed=0;last=0;schedule();setText('tt-pause','Pause');setText('tt-auto',auto?tr("Arrêter l’IA","Stop AI"):tr("Lancer l'IA","Start AI"));status(auto?tr("IA heuristique 2-ply active.","2-ply heuristic AI active."):tr("Mode manuel actif.","Manual mode active."));render();});
  $('tt-step').addEventListener('click',()=>{if(!e||auto||e.tg_game_over())return;e.tg_ai();status(tr("Placement IA effectué en C++.","AI placement completed in C++."));render();});
  $('tt-speed').addEventListener('input',()=>{speed=Number($('tt-speed').value);setText('tt-speed-label',`${speed}×`);});
  document.querySelectorAll('[data-tetris-action]').forEach(b=>b.addEventListener('click',()=>action(Number(b.dataset.tetrisAction))));
  const bindings={ArrowLeft:0,ArrowRight:1,ArrowUp:2,KeyZ:3,ArrowDown:4,Space:5,KeyC:6};
  $('tt-board').addEventListener('keydown',event=>{
    if(event.altKey||event.ctrlKey||event.metaKey||!e)return;
    if(event.code==='KeyP'){event.preventDefault();$('tt-pause').click();return;}
    if(event.code==='KeyR'){event.preventDefault();$('tt-reset').click();return;}
    if(Object.prototype.hasOwnProperty.call(bindings,event.code)){event.preventDefault();action(bindings[event.code]);}
  });
  async function start(){
    try{const response=await fetch(new URL('../engine/tetris.wasm', scriptURL));if(!response.ok)throw new Error(`HTTP ${response.status}`);
      const {instance}=await WebAssembly.instantiate(await response.arrayBuffer(),{});e=instance.exports;
      e.tg_reset(2026);$('tt-led').classList.add('ready');setText('tt-engine',tr("Moteur C++ actif","C++ engine active"));
      for(const id of ['tt-pause','tt-reset','tt-step','tt-auto'])$(id).disabled=false;
      document.querySelectorAll('[data-tetris-action]').forEach(b=>b.disabled=false);
      if(window.matchMedia('(prefers-reduced-motion: reduce)').matches){
        paused=true;setText('tt-pause',tr("Reprendre","Resume"));
        status(tr("Partie initialement en pause. Reprenez pour jouer.","Game initially paused. Resume to play."));
      }else status(tr("Prêt : le moteur C++ s’exécute dans votre navigateur.","Ready: the C++ engine is running in your browser."));
      render();schedule();
    }catch(error){$('tt-fallback').hidden=false;setText('tt-engine',tr("WASM indisponible","WASM unavailable"));status(tr(`Chargement impossible : ${error.message}. Utilisez HTTP, pas file://.`, `Loading failed: ${error.message}. Use HTTP, not file://.`),true);console.error(error);}
  }
  start();
})();
