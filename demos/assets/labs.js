/* Interactive laboratory. All protocol/queue calculations are delegated to C++ WASM. */
(() => {
  'use strict';
  const isEnglish = document.documentElement.lang === 'en';
  const tr = (fr, en) => isEnglish ? en : fr;
  const scriptURL = document.currentScript.src;
  const $ = id => document.getElementById(id);
  const sections = ['telemetry', 'mission', 'binary', 'bus', 'embedded', 'scangui'];
  let wasm = null;
  let engineRequested = false;
  let lastTelemetry = null;
  let current = sections[0];
  let mcpsHistory = [];
  let scanMode = 'local';
  const encoder = new TextEncoder();
  const titles = {telemetry: tr("Telemetrie","Telemetry"), mission: 'Mission Control', binary: tr("Enregistreur","Binary recorder"), bus: tr("Bus LHBD","LHBD bus"), embedded: tr("Capteurs EDDS","EDDS sensors"), scangui: 'ScanGUI'};

  function requireWasm(){
    if (!wasm) throw new Error(tr("Moteur C++ indisponible. Ouvrez ce site via HTTP et non file://.","C++ engine unavailable. Open this site via HTTP, not file://."));
    return wasm;
  }
  function setText(id,value){$(id).textContent=String(value);}
  function displayStatus(id,valid,positive,negative){
    const el=$(id);el.textContent=valid?positive:negative;
    el.classList.toggle('status-valid',valid);
    el.classList.toggle('status-invalid',!valid);
  }
  function hex32(v){return '0x'+(v>>>0).toString(16).padStart(8,'0').toUpperCase();}
  function hexByte(v){return v.toString(16).padStart(2,'0').toUpperCase();}
  function bytesOfFrame(){
    const e=requireWasm();
    return new Uint8Array(e.memory.buffer,e.frame_ptr(),e.frame_length()).slice();
  }
  function wireCRC(kind){
    const b=bytesOfFrame(),len=b.length;
    if(len<4)return 0;
    const d=new DataView(b.buffer);
    return d.getUint32(len-4,kind==='embedded');
  }
  function hexdump(target){
    const bytes=bytesOfFrame();const lines=[];
    for(let i=0;i<bytes.length;i+=16){
      const line=Array.from(bytes.slice(i,i+16),hexByte).join(' ');
      const ascii=Array.from(bytes.slice(i,i+16),v=>v>=32&&v<127?String.fromCharCode(v):'.').join('');
      lines.push(i.toString(16).padStart(4,'0').toUpperCase()+'   '+line.padEnd(47,' ')+'  '+ascii);
    }
    setText(target,lines.join('\n'));
  }
  function assignInputBytes(text){
    const e=requireWasm();
    const payload=encoder.encode(text);
    if(payload.length>512) throw new Error(tr("La charge utile doit contenir au maximum 512 octets UTF-8.","Payload must contain at most 512 UTF-8 bytes."));
    new Uint8Array(e.memory.buffer,e.input_ptr(),512).fill(0);
    new Uint8Array(e.memory.buffer,e.input_ptr(),payload.length).set(payload);
    return payload.length;
  }
  function safeRun(fn){
    try {fn();$('wasm-error').hidden=true;}
    catch(err){$('wasm-error').hidden=false;setText('wasm-error',err instanceof Error?err.message:String(err));console.error(err);}
  }
  function number(id){return Number($(id).value);}

  function buildTelemetry(){
    const e=requireWasm();
    const ms=Date.now();
    const args=[number('stgs-satellite'),ms>>>0,Math.floor(ms/4294967296),number('stgs-temp'),number('stgs-battery'),number('stgs-status')];
    const payload=$('stgs-payload').value;
    const count=assignInputBytes(payload);
    const n=e.stgs_build(...args,count);
    if(!n)throw new Error(tr("Parametres de trame STGS invalides.","Invalid STGS frame parameters."));
    lastTelemetry={args,payload};
    renderTelemetry();
  }
  function renderTelemetry(){
    const e=requireWasm(),res=e.stgs_check();
    hexdump('stgs-hex');
    setText('stgs-length',e.frame_length());
    setText('stgs-crc',hex32(e.frame_crc_actual()));
    displayStatus('stgs-result',res===1,tr("VALIDE","VALID"),tr("REJETEE","REJECTED"));
    const errors={'-1':tr("Trame trop courte","Frame too short"),'-2':tr("Magic invalide","Invalid magic"),'-3':tr("Version non supportee","Unsupported version"),'-4':tr("Longueur incorrecte","Incorrect length"),'-5':tr("CRC incorrect : donnees alterees","Incorrect CRC: corrupted data"),'-6':tr("Valeurs metier invalides","Invalid application values")};
    setText('stgs-description',res===1?tr("CRC et structure OK","CRC and structure OK"):(errors[res]||tr("Rejet de trame","Frame rejected")));
    const flow=$('stgs-flow');flow.classList.toggle('is-invalid',res!==1);flow.textContent=res===1?tr("CRC VALIDE","CRC VALID"):tr("CRC / FORMAT KO","CRC / FORMAT FAILED");
  }
  function corruptTelemetry(){
    const e=requireWasm();
    if(e.frame_length()<27)throw new Error(tr("Encodez une trame avant de la corrompre.","Encode a frame before corrupting it."));
    e.frame_flip(e.frame_length()>27?23:15);
    renderTelemetry();
  }
  function restoreTelemetry(){
    if(!lastTelemetry) return buildTelemetry();
    const e=requireWasm();const count=assignInputBytes(lastTelemetry.payload);
    e.stgs_build(...lastTelemetry.args,count);renderTelemetry();
  }
  function buildBus(){
    const e=requireWasm();
    if(!e.lhbd_build(number('bus-command'),number('bus-seq'),number('bus-sensor')))throw new Error(tr("Trame LHBD invalide.","Invalid LHBD frame."));
    renderBus();
  }
  function renderBus(){
    const e=requireWasm(),ok=e.lhbd_check()===1;
    hexdump('bus-hex');setText('bus-sequence',(e.frame_byte(8)<<8)|e.frame_byte(9));
    displayStatus('bus-result',ok,tr("VALIDE","VALID"),tr("REJETEE","REJECTED"));
    setText('bus-crc',tr("Stocke ","Stored ")+hex32(wireCRC('bus'))+tr(" / Calcule "," / Computed ")+hex32(e.frame_crc_actual()));
  }
  function buildEmbedded(){
    const e=requireWasm();
    if(!e.edds_build(number('edds-seq'),number('edds-command'),number('edds-value')))throw new Error(tr("Trame EDDS invalide.","Invalid EDDS frame."));
    renderEmbedded();
  }
  function renderEmbedded(){
    const e=requireWasm(),ok=e.edds_check()===1;
    hexdump('edds-hex');displayStatus('edds-result',ok,tr("VALIDE","VALID"),tr("REJETEE","REJECTED"));
    setText('edds-crc',tr("Stocke ","Stored ")+hex32(wireCRC('embedded'))+tr(" / Calcule "," / Computed ")+hex32(e.frame_crc_actual()));
  }

  const commandResult={1:'CONNECTED protocol=MCPS/1.0',2:'AUTHENTICATED role=operator',6:'MODE_SET',7:'STATUS',8:'STREAM_STARTED',9:'STREAM_STOPPED',10:'PONG',11:'BYE','-1':tr("NOT_CONNECTED: envoyez CONNECT","NOT_CONNECTED: send CONNECT"),'-2':tr("NOT_AUTHENTICATED: envoyez AUTH demo","NOT_AUTHENTICATED: send AUTH demo"),'-3':'AUTH_FAILED','-4':'INVALID_MODE','-5':'UNKNOWN_COMMAND'};
  function terminalLine(text,kind){
    mcpsHistory.push({text,kind});if(mcpsHistory.length>80)mcpsHistory=mcpsHistory.slice(-80);
    const log=$('mcps-lines');
    const line=document.createElement('span');line.className='terminal-line '+kind;line.textContent=text;
    log.append(line);
    if(log.children.length>80)log.firstElementChild?.remove();
    log.scrollTop=log.scrollHeight;
  }
  function renderMission(){
    const e=requireWasm();
    setText('mcps-session',e.mcps_connected()?tr("CONNECTEE","CONNECTED"):tr("FERMEE","CLOSED"));
    setText('mcps-auth',e.mcps_authorized()?tr("Authentifiee (fictif)","Authenticated (fictional)"):tr("Non authentifiee","Not authenticated"));
    setText('mcps-mode',['SAFE','ACTIVE','MAINTENANCE'][e.mcps_mode()]||tr("INCONNU","UNKNOWN"));
    setText('mcps-stream',e.mcps_stream()?tr("Flux simule actif","Simulated stream active"):tr("Flux arrete","Stream stopped"));
    setText('mcps-errors',e.mcps_errors());setText('mcps-count',e.mcps_commands()+(e.mcps_commands()===1?tr(' commande',' command'):tr(' commandes',' commands')));
  }
  function issueCommand(value){
    const e=requireWasm(),raw=value.trim().replace(/\s+/g,' '),text=raw.toUpperCase();
    if(!raw)return;
    terminalLine('> '+(text.startsWith('AUTH ')?tr("AUTH <masque>","AUTH <masked>"):text),'command');
    if(text==='HELP'){
      terminalLine('OK HELP CONNECT, AUTH demo, GET_STATUS, START_STREAM, STOP_STREAM, SET_MODE SAFE|ACTIVE|MAINTENANCE, PING, QUIT','success');
      return;
    }
    let command=0,arg=0;
    if(text==='CONNECT')command=1;
    else if(text.startsWith('AUTH ')){command=2;arg=text==='AUTH DEMO'?1:0;}
    else if(text==='GET_STATUS')command=3;
    else if(text==='START_STREAM')command=4;
    else if(text==='STOP_STREAM')command=5;
    else if(text.startsWith('SET_MODE ')){command=6;const m=text.slice('SET_MODE '.length);arg=({'SAFE':0,'ACTIVE':1,'MAINTENANCE':2}[m]??-1);}
    else if(text==='PING')command=7;
    else if(text==='QUIT')command=8;
    else {terminalLine(tr("ERR PARSE_ERROR (commande non prise en charge)","ERR PARSE_ERROR (unsupported command)"),'error');return;}
    const rc=e.mcps_command(command,arg);
    let response=commandResult[rc]||'UNKNOWN';
    if(rc===6)response+=' mode='+['SAFE','ACTIVE','MAINTENANCE'][e.mcps_mode()];
    if(rc===7)response+=' mode='+['SAFE','ACTIVE','MAINTENANCE'][e.mcps_mode()]+' active_stream='+Boolean(e.mcps_stream());
    terminalLine((rc>0?'OK ':'ERR ')+response,rc>0?'success':'error');renderMission();
  }
  function resetMission(){const e=requireWasm();e.mcps_reset();mcpsHistory=[];$('mcps-lines').replaceChildren();terminalLine(tr("MCPS/1.0 : session simulee. Essayez GET_STATUS avant CONNECT.","MCPS/1.0: simulated session. Try GET_STATUS before CONNECT."),'success');renderMission();}

  function renderQueue(message){
    const e=requireWasm();
    const count=e.queue_count(),max=e.queue_capacity(),track=$('queue-track');track.replaceChildren();
    for(let i=0;i<max;i++){
      const box=document.createElement('div');box.className='queue-slot';
      if(i<count){const priority=e.queue_at(i);box.classList.add('is-full');if(priority>=4)box.classList.add('is-critical');else if(priority===3)box.classList.add('is-warning');box.textContent='P'+priority;box.title=tr("Priorite ","Priority ")+priority;}
      else{box.textContent='--';box.title=tr("Emplacement libre","Empty slot");}
      track.append(box);
    }
    setText('queue-fill',count+' / '+max);setText('queue-written',e.queue_processed());setText('queue-dropped',e.queue_dropped());
    setText('queue-load',Math.round(count*100/max)+tr("% OCCUPATION","% FULL"));
    if(message){setText('queue-message',message);$('queue-message').classList.toggle('is-alert',e.queue_dropped()>0);}
  }
  function resetQueue(){const e=requireWasm();e.queue_reset(number('queue-size'));renderQueue(tr("File reinitialisee, aucun evenement en attente.","Queue reset, no pending events."));}
  function produceQueue(){
    const e=requireWasm();const n=Math.max(1,Math.min(64,number('queue-burst')||1));let accepted=0,rejected=0;
    for(let i=0;i<n;i++){
      const priority=[2,1,2,3,2,4,1,5][i%8];
      if(e.queue_enqueue(priority)===1)accepted++;else rejected++;
    }
    renderQueue(accepted+tr(" evenements acceptes, "," events accepted, ")+rejected+tr(" refuses : "," rejected: ")+(rejected?tr("la file est saturee.","the queue is full."):tr("encore de la capacite.","capacity remains.")));
  }
  function consumeQueue(){const e=requireWasm();const n=Math.max(1,Math.min(64,number('queue-drain-count')||1));const count=e.queue_drain(n);renderQueue(count+tr(" evenement(s) traites dans l ordre FIFO."," event(s) processed in FIFO order."));}

  const sampleData=[
    {name:tr("Atlas orbital","Orbital atlas"),genre:tr("Science-fiction","Science fiction"),author:tr("Bibliotheque locale","Local library"),abbr:'AO'},
    {name:tr("Structures et reseaux","Structures and networks"),genre:tr("Technologie","Technology"),author:'Documentation',abbr:'SR'},
    {name:tr("Journal de bord","Logbook"),genre:tr("Aventure","Adventure"),author:tr("Catalogue de test","Test catalogue"),abbr:'JB'},
    {name:tr("Univers profond","Deep universe"),genre:'Science',author:tr("Collection fictive","Fictional collection"),abbr:'UP'}
  ];
  function renderScan(){
    const grid=$('scan-grid'),query=$('scan-query').value.trim().toLocaleLowerCase(isEnglish ? 'en' : 'fr');
    const filtered=sampleData.filter(v=>[v.name,v.genre,v.author].some(s=>s.toLocaleLowerCase(isEnglish ? 'en' : 'fr').includes(query)));
    grid.replaceChildren();
    for(const b of filtered){
      const article=document.createElement('article');article.className='scan-item';
      const icon=document.createElement('span');icon.className='scan-icon';icon.textContent=b.abbr;
      const content=document.createElement('div');const name=document.createElement('strong');name.textContent=b.name;
      const meta=document.createElement('small');meta.textContent=b.genre+' / '+b.author;
      content.append(name,meta);article.append(icon,content);grid.append(article);
    }
    if(!filtered.length){const empty=document.createElement('p');empty.className='scan-empty';empty.textContent=tr("Aucun exemple ne correspond a votre recherche.","No sample matches your search.");grid.append(empty);}
    setText('scan-counter',filtered.length+(filtered.length===1?tr(' entrée',' entry'):tr(' entrées',' entries')));
    setText('scan-status',({local:tr("Source locale (donnees fictives)","Local source (fictional data)"),api:tr("API simulee (aucune requete reseau)","Simulated API (no network request)"),offline:tr("Cache hors-ligne fictif (en memoire)","Fictional offline cache (in memory)")}[scanMode]));
    for(const button of document.querySelectorAll('[data-scan-mode]')){
      const active=button.dataset.scanMode===scanMode;button.classList.toggle('is-active',active);button.setAttribute('aria-pressed',String(active));
    }
  }

  function navigate(panel,push=true){
    if(!sections.includes(panel))panel='telemetry';current=panel;
    for(const name of sections){
      $('panel-'+name).hidden=name!==panel;
      const button=$('tab-'+name);button.classList.toggle('is-selected',name===panel);button.setAttribute('aria-selected',String(name===panel));button.tabIndex=name===panel?0:-1;
    }
    if(push){const url=new URL(window.location.href);url.searchParams.set('demo',panel);history.pushState({demo:panel},'',url);window.dispatchEvent(new Event('portfolio:routechange'));}
    if(panel!=='scangui'&&!engineRequested){
      engineRequested=true;
      setText('engine-state',tr("Initialisation du moteur C++...","Initialising C++ engine..."));
      loadEngine();
    }else if(!engineRequested){
      setText('engine-state',tr("Maquette HTML — moteur non requis","HTML mock-up — no engine required"));
      setText('runtime-label',tr("HTML / JavaScript","HTML / JavaScript"));
    }
    document.title=titles[panel]+tr(" | Laboratoire C++ | Guillaume Lemonnier"," | C++ Lab | Guillaume Lemonnier");
    if(wasm && ['telemetry','bus','embedded'].includes(panel)){
      safeRun(()=>{if(panel==='telemetry')restoreTelemetry();else if(panel==='bus')buildBus();else buildEmbedded();});
    }
  }
  function initNavigation(){
    for(const button of document.querySelectorAll('[data-demo]')){
      button.addEventListener('click',()=>navigate(button.dataset.demo));
      button.addEventListener('keydown',event=>{
        if(!['ArrowRight','ArrowLeft','ArrowUp','ArrowDown','Home','End'].includes(event.key))return;
        event.preventDefault();const idx=sections.indexOf(button.dataset.demo),delta=(event.key==='ArrowRight'||event.key==='ArrowDown')?1:-1;
        const next=event.key==='Home'?sections[0]:event.key==='End'?sections[sections.length-1]:sections[(idx+sections.length+delta)%sections.length];navigate(next);$('tab-'+next).focus();
      });
    }
    const requested=new URLSearchParams(location.search).get('demo');navigate(requested||'telemetry',false);
    window.addEventListener('popstate',()=>navigate(new URLSearchParams(location.search).get('demo'),false));
  }
  function bindHandlers(){
    $('form-telemetry').addEventListener('submit',ev=>{ev.preventDefault();safeRun(buildTelemetry);});
    $('stgs-corrupt').addEventListener('click',()=>safeRun(corruptTelemetry));
    $('stgs-restore').addEventListener('click',()=>safeRun(restoreTelemetry));
    $('form-bus').addEventListener('submit',ev=>{ev.preventDefault();safeRun(buildBus);});
    $('bus-corrupt').addEventListener('click',()=>safeRun(()=>{requireWasm().frame_flip(16);renderBus();}));
    $('form-embedded').addEventListener('submit',ev=>{ev.preventDefault();safeRun(buildEmbedded);});
    $('edds-corrupt').addEventListener('click',()=>safeRun(()=>{requireWasm().frame_flip(10);renderEmbedded();}));
    $('form-mcps').addEventListener('submit',ev=>{ev.preventDefault();const v=$('mcps-input').value;$('mcps-input').value='';safeRun(()=>issueCommand(v));});
    $('mcps-clear').addEventListener('click',()=>{mcpsHistory=[];$('mcps-lines').replaceChildren();});
    $('mcps-reset').addEventListener('click',()=>safeRun(resetMission));
    for(const button of document.querySelectorAll('[data-command]'))button.addEventListener('click',()=>safeRun(()=>issueCommand(button.dataset.command)));
    $('queue-size').addEventListener('change',()=>safeRun(resetQueue));
    $('queue-produce').addEventListener('click',()=>safeRun(produceQueue));
    $('queue-consume').addEventListener('click',()=>safeRun(consumeQueue));
    $('queue-reset').addEventListener('click',()=>safeRun(resetQueue));
    $('scan-query').addEventListener('input',renderScan);
    for(const button of document.querySelectorAll('[data-scan-mode]'))button.addEventListener('click',()=>{scanMode=button.dataset.scanMode;renderScan();});
  }
  async function loadEngine(){
    try{
      if(location.protocol==='file:')throw new Error(tr("Le navigateur bloque le chargement WASM depuis file://. Utilisez un serveur HTTP local ou GitHub Pages.","The browser blocks WASM loading from file://. Use a local HTTP server or GitHub Pages."));
      const response=await fetch(new URL('../engine/labs.wasm', scriptURL));
      if(!response.ok)throw new Error(tr("Erreur HTTP ","HTTP error ")+response.status+tr(" sur labs.wasm"," for labs.wasm"));
      const bytes=await response.arrayBuffer();
      const module=await WebAssembly.instantiate(bytes,{});
      wasm=module.instance.exports;
      $('engine-led').classList.add('is-ready');
      setText('engine-state',tr("Moteur C++ initialise","C++ engine initialised"));setText('runtime-label',tr("WebAssembly / C++20 actif","WebAssembly / C++20 active"));
      for(const el of document.querySelectorAll('[data-wasm-action]'))el.disabled=false;
      safeRun(buildTelemetry);safeRun(buildBus);safeRun(buildEmbedded);safeRun(resetMission);safeRun(resetQueue);
      // All binary adapters share one frame buffer. The user creates/validates
      // a frame before modifying it. Initial hexdumps are only examples.
      safeRun(()=>{if(current==='telemetry')buildTelemetry();if(current==='bus')buildBus();if(current==='embedded')buildEmbedded();});
    }catch(err){
      $('engine-led').classList.add('is-error');
      setText('engine-state',tr("Moteur non disponible","Engine unavailable"));setText('runtime-label',tr("WebAssembly indisponible","WebAssembly unavailable"));
      $('wasm-error').hidden=false;setText('wasm-error',(err instanceof Error?err.message:String(err))+tr(" Les ateliers WASM ne peuvent pas fonctionner, mais la maquette ScanGUI reste accessible."," WASM workshops cannot run, but the ScanGUI mock-up remains available."));
    }
  }
  initNavigation();bindHandlers();renderScan();
  for(const el of document.querySelectorAll('[data-wasm-action]'))el.disabled=true;
})();
