// A lazy part (dashboard_parts.LAZY 'map'): the map above places under an answer in Chat (machine/app/answer_places.py), drawn on a canvas by Leaflet and
// protomaps-leaflet (/map.js) from pieces this Machine gives: the page asks nobody else. Pins have the numbers of the rows, and a press on one is
// a press on its row. It moves with two fingers, so one still scrolls the chat.
const AM_LIGHT={earth:'#f1efe9',water:'#bcd7e2',green:'#d5e5cf',wood:'#cfe0ca',quiet:'#ebe8e1',paved:'#ece9e2',sand:'#eee8d6',house:'#e4e0d8',edge:'#dcd8cf',road:'#ffffff',main:'#ffffff',rail:'#cfcbc3',line:'#b9b4aa',word:'#77736b',place:'#5d5a54',halo:'#f7f5f0',sea:'#5f8ea3'};
const AM_DARK={earth:'#242726',water:'#1c343e',green:'#27352c',wood:'#26332b',quiet:'#292c2b',paved:'#2a2d2c',sand:'#302f29',house:'#2d302f',edge:'#1d201f',road:'#3a3e3c',main:'#484d4a',rail:'#383c3a',line:'#565b58',word:'#969c98',place:'#b3b8b4',halo:'#222524',sea:'#6f97a6'};
// The names protomaps-leaflet has for its colors, in ours
const amColors=c=>({background:c.water,earth:c.earth,park_a:c.green,park_b:c.green,hospital:c.quiet,industrial:c.quiet,school:c.quiet,wood_a:c.wood,wood_b:c.wood,pedestrian:c.paved,scrub_a:c.wood,scrub_b:c.wood,glacier:c.quiet,sand:c.sand,beach:c.sand,aerodrome:c.quiet,runway:c.paved,water:c.water,zoo:c.green,military:c.quiet,buildings:c.house,pier:c.paved,railway:c.rail,boundaries:c.line,
 ...Object.fromEntries(['tunnel_','bridges_',''].flatMap(w=>['other','minor','link','major','highway'].flatMap(k=>[[w+k,/major|highway/.test(k)?c.main:c.road],[w+k+'_casing',c.edge]]))),minor_service:c.road,minor_service_casing:c.edge,minor_a:c.road,minor_b:c.road,major_casing_late:c.edge,highway_casing_late:c.edge,major_casing_early:c.edge,highway_casing_early:c.edge,
 roads_label_minor:c.word,roads_label_minor_halo:c.halo,roads_label_major:c.word,roads_label_major_halo:c.halo,ocean_label:c.sea,subplace_label:c.word,subplace_label_halo:c.halo,city_label:c.place,city_label_halo:c.halo,state_label:c.word,state_label_halo:c.halo,country_label:c.place,address_label:c.word,address_label_halo:c.halo,landcover:{grassland:c.green,barren:c.sand,urban_area:c.quiet,farmland:c.green,glacier:c.quiet,scrub:c.wood,forest:c.wood}});
// Quiet names, to see where in a town it is: its districts, a few squares, parks and sights, the river and the main streets. Each keeps room around it,
// and none lies under a pin (amBlock)
function amLabels(c,lang){const P=protomapsL,props=[`name:${lang}`,'name'],font=(w,px,how='')=>how+w+' '+px+'px Inter',is=(f,...k)=>k.includes(f.props.kind),
 text=(fill,f,room)=>new P.Padding(room,new P.CenteredTextSymbolizer({labelProps:props,fill,stroke:c.city_label_halo,width:3,font:f,lineHeight:1.25})),line=(fill,f,stroke)=>new P.LineLabelSymbolizer({labelProps:props,fill,stroke,width:3,font:f}),
 place=(symbolizer,filter,more)=>({dataLayer:'places',symbolizer,filter,...more}),big=(a,b)=>(b.population_rank||0)-(a.population_rank||0);
 return [place(text(c.country_label,font(600,13),8),(z,f)=>is(f,'country'),{maxzoom:6}),place(text(c.city_label,font(600,14),14),(z,f)=>is(f,'locality')&&f.props.population_rank>(z>11?9:z>8?7:10),{maxzoom:13,sort:big}),
  {dataLayer:'water',symbolizer:line(c.ocean_label,font(500,13,'italic '),c.background),minzoom:9,filter:(z,f)=>is(f,'river','canal')},
  {dataLayer:'water',symbolizer:text(c.ocean_label,font(500,13,'italic '),10),filter:(z,f)=>f.geomType===1&&!!f.props.name},
  {dataLayer:'pois',symbolizer:text(c.subplace_label,font(500,12),10),minzoom:14,filter:(z,f)=>is(f,'attraction','square','park','castle','station')&&f.props.kind_detail!=='christian'&&f.props.min_zoom<=13&&f.props.name?.length<26},
  place(text(c.subplace_label,font(600,12.5),12),(z,f)=>is(f,'macrohood','neighbourhood')||is(f,'locality')&&f.props.population_rank>7,{minzoom:12}),
  {dataLayer:'roads',symbolizer:line(c.roads_label_major,font(500,11.5),c.roads_label_major_halo),minzoom:16,filter:(z,f)=>is(f,'highway','major_road')},{dataLayer:'roads',symbolizer:line(c.roads_label_minor,font(500,11),c.roads_label_minor_halo),minzoom:17,filter:(z,f)=>is(f,'minor_road')}]}
// A pin stands at one of the four corners of its point, where it lies over the fewest others: {row: [x, y]} of its middle, and where the hub's name goes
const AM_TURN=[[1,-1],[-1,-1],[1,1],[-1,1]];
function amTurns(am){const at=p=>am.map.latLngToContainerPoint(p),size=am.map.getSize(),R=am.pin/2-1,hub=am.hub&&at(am.hub.getLatLng()),name=[];let side=1;
 if(hub){const wide=am.hub.getElement().offsetWidth;side=hub.x+wide>size.x-4&&hub.x>wide?-1:1;for(let x=0;x<wide;x+=12)name.push([hub.x+side*x,hub.y,x?8:12])}
 const points=[...am.pins].map(([n,m])=>[n,at(m.getLatLng())]),ways=p=>AM_TURN.map(([sx,sy],i)=>{const x=p.x+sx*R,y=p.y+sy*R;return {x,y,sx,sy,i,off:x<R||y<R||x>size.x-R||y>size.y-R}}),out=new Map();
 for(let round=0;round<4;round++)for(const [n,p] of points){const others=[...name,...[...out].filter(([k])=>k!==n).map(([,b])=>[b.x,b.y,R])],cost=w=>others.reduce((s,[x,y,r])=>s+Math.max(0,r+R+2-Math.hypot(x-w.x,y-w.y))**2,w.off*900+w.i*3);out.set(n,ways(p).reduce((a,b)=>cost(b)<cost(a)?b:a))}
 return {out,side}}
function amTurn(box){const am=box.am,{out,side}=amTurns(am);am.hub?.getElement().classList.toggle('left',side<0);for(const [n,b] of out){const e=am.pins.get(n).getElement();e.dataset.at=(b.sy<0?'b':'t')+(b.sx>0?'l':'r')}am.turns=out}
// The room the pins take, kept free of names: laid in the map's own index of names before it puts any there
function amBlock(box){const am=box.am,all=am.layer.labelers,add=all.add.bind(all);all.add=(z,tiles)=>{if(!all.labelers.has(z)){add(z,new Map());const k=2**(z-am.map.getZoom()),AM_PIN=am.pin,free=(ll,x,y,X,Y)=>{const p=am.map.project(ll,z);all.getIndex(z).insert({anchor:p,bboxes:[{minX:p.x+x*k,minY:p.y+y*k,maxX:p.x+X*k,maxY:p.y+Y*k}],draw(){}},-1,'pins')};
  for(const [n,m] of am.pins){const {sx,sy}=am.turns.get(n);free(m.getLatLng(),sx>0?0:-AM_PIN,sy>0?0:-AM_PIN,sx>0?AM_PIN:0,sy>0?AM_PIN:0)}
  if(am.hub){const e=am.hub.getElement(),w=e.offsetWidth,l=e.classList.contains('left');free(am.hub.getLatLng(),l?-w:-8,-11,l?8:w,11)}
  // and the edges, so no name is cut in two where the map begins
  const {x:w,y:h}=am.map.getSize(),c=am.map.getCenter();for(const s of [-1,1]){free(c,s*w/2,-h/2,s*w/2,h/2);free(c,-w/2,s*h/2,w/2,s*h/2)}free(c,w/2-130,h/2-22,w/2,h/2)}return add(z,tiles)}}
let amLoad=null;const amDark=()=>document.documentElement.dataset.theme==='dark';
const amLibrary=()=>amLoad??=new Promise((ok,no)=>{const s=document.createElement('script');s.src='map.js';s.onload=ok;s.onerror=()=>{s.remove();amLoad=null;no(new Error('map'))};document.head.append(s)});
function amLayer(box){const am=box.am,colors=amColors(amDark()?AM_DARK:AM_LIGHT),lang=document.documentElement.lang.slice(0,2)||'en';am.dark=amDark();am.layer?.remove();
 am.layer=protomapsL.leafletLayer({url:new URL('api/map/',document.baseURI).href+'{z}/{x}/{y}',maxDataZoom:14,paintRules:protomapsL.paintRules(colors).map(r=>r.dataLayer==='boundaries'?{...r,maxzoom:9}:r),labelRules:amLabels(colors,lang),backgroundColor:colors.earth,lang,attribution:''});
 amBlock(box);am.layer.on('load',()=>am.el.classList.add('in'));am.layer.addTo(am.map)}
async function amDraw(box,p,o,press){box.press=press;box.p=p;box.o=o;if(!box.am){if(box.busy)return;box.busy=true;box.classList.add('am-map');await amLibrary();
  setHTML(box,html`<div class="am" aria-label="${t('Map')}"></div><a class="am-by" href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener noreferrer">© OpenStreetMap</a>`);
  const map=L.map(box.firstChild,{attributionControl:false,zoomControl:false,scrollWheelZoom:false,dragging:!matchMedia('(pointer:coarse)').matches,maxZoom:18,zoomSnap:.5});map.on('zoomend',()=>box.am.layer&&amTurn(box));box.am={map,pin:p.rows.length>5?28:32,el:box.firstChild,pins:new Map()};p=box.p;o=box.o}
 const am=box.am,rows=p.rows.filter(r=>r.at),points=[...rows.map(r=>r.at),...(p.hub?.at?[p.hub.at]:[])],key=JSON.stringify(points);
 if(am.key!==key){am.key=key;am.map.fitBounds(L.latLngBounds(points),{paddingTopLeft:[24,44],paddingBottomRight:[44,28],maxZoom:16,animate:!!am.layer&&!rwStill()})}
 if(p.hub?.at&&!am.hub)am.hub=L.marker(p.hub.at,{icon:L.divIcon({className:'am-hub',html:Object.assign(document.createElement('span'),{textContent:p.hub.name[0].toUpperCase()+p.hub.name.slice(1)}),iconSize:null,iconAnchor:[8,10]}),interactive:false,keyboard:false}).addTo(am.map);
 for(const [n,m] of am.pins)if(!rows.some(r=>r.n===n)){m.remove();am.pins.delete(n)}
 for(const r of rows){let m=am.pins.get(r.n);if(!m){m=L.marker(r.at,{icon:L.divIcon({className:'am-pin',html:String(r.n),iconSize:[am.pin,am.pin],iconAnchor:[0,0]}),title:r.name,alt:r.name}).on('click',()=>box.press(r.n)).addTo(am.map);m.getElement().onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();box.press(r.n)}};am.pins.set(r.n,m)}
  const see=o.see===r.n,e=m.getElement();e.classList.toggle('see',see);e.setAttribute('aria-pressed',see);e.setAttribute('aria-label',r.name);m.setZIndexOffset(see?1000:0)}
 amTurn(box);if(!am.layer||am.dark!==amDark())amLayer(box)}
new MutationObserver(()=>{for(const box of document.querySelectorAll('.rw-map'))if(box.am?.layer&&box.am.dark!==amDark())amLayer(box)}).observe(document.documentElement,{attributeFilter:['data-theme']});
