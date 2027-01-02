// A lazy part (dashboard_parts.LAZY 'map'): the map above places under an answer in Chat (machine/app/answer_places.py), drawn on a canvas by Leaflet and
// protomaps-leaflet (/map.js) from pieces this Machine gives: the page asks nobody else. Pins have the numbers of the rows, and a press on one is
// a press on its row. It moves with two fingers, so one still scrolls the chat.
const AM_LIGHT={earth:'#f1efe9',water:'#bcd7e2',green:'#d5e5cf',wood:'#cfe0ca',quiet:'#ebe8e1',paved:'#ece9e2',sand:'#eee8d6',house:'#e4e0d8',edge:'#dcd8cf',road:'#ffffff',main:'#ffffff',rail:'#cfcbc3',line:'#b9b4aa',word:'#77736b',place:'#5d5a54',halo:'#f7f5f0',sea:'#5f8ea3'};
const AM_DARK={earth:'#242726',water:'#1c343e',green:'#27352c',wood:'#26332b',quiet:'#292c2b',paved:'#2a2d2c',sand:'#302f29',house:'#2d302f',edge:'#1d201f',road:'#3a3e3c',main:'#484d4a',rail:'#383c3a',line:'#565b58',word:'#969c98',place:'#b3b8b4',halo:'#222524',sea:'#6f97a6'};
// The names protomaps-leaflet has for its colors, in ours
const amColors=c=>({background:c.water,earth:c.earth,park_a:c.green,park_b:c.green,hospital:c.quiet,industrial:c.quiet,school:c.quiet,wood_a:c.wood,wood_b:c.wood,pedestrian:c.paved,scrub_a:c.wood,scrub_b:c.wood,glacier:c.quiet,sand:c.sand,beach:c.sand,aerodrome:c.quiet,runway:c.paved,water:c.water,zoo:c.green,military:c.quiet,buildings:c.house,pier:c.paved,railway:c.rail,boundaries:c.line,
 ...Object.fromEntries(['tunnel_','bridges_',''].flatMap(w=>['other','minor','link','major','highway'].flatMap(k=>[[w+k,/major|highway/.test(k)?c.main:c.road],[w+k+'_casing',c.edge]]))),minor_service:c.road,minor_service_casing:c.edge,minor_a:c.road,minor_b:c.road,major_casing_late:c.edge,highway_casing_late:c.edge,major_casing_early:c.edge,highway_casing_early:c.edge,
 roads_label_minor:c.word,roads_label_minor_halo:c.halo,roads_label_major:c.word,roads_label_major_halo:c.halo,ocean_label:c.sea,subplace_label:c.word,subplace_label_halo:c.halo,city_label:c.place,city_label_halo:c.halo,state_label:c.word,state_label_halo:c.halo,country_label:c.place,address_label:c.word,address_label_halo:c.halo,landcover:{grassland:c.green,barren:c.sand,urban_area:c.quiet,farmland:c.green,glacier:c.quiet,scrub:c.wood,forest:c.wood}});
// Names of towns, parts of a town, streets and water, and no others: the pins are what the map is for
function amLabels(c,lang){const P=protomapsL,props=[`name:${lang}`,'name'],font=(w,px)=>`${w} ${px}px Inter,system-ui,sans-serif`,kind=(...k)=>(z,f)=>k.includes(f.props.kind),
 text=(fill,f,more)=>new P.CenteredTextSymbolizer({labelProps:props,fill,stroke:c.city_label_halo,width:3,font:f,lineHeight:1.3,...more}),street=px=>new P.LineLabelSymbolizer({labelProps:props,fill:c.roads_label_major,stroke:c.roads_label_major_halo,width:3,font:font(500,px)});
 return [{dataLayer:'places',symbolizer:text(c.country_label,font(600,13)),maxzoom:6,filter:kind('country')},
  {dataLayer:'places',symbolizer:text(c.city_label,z=>font(600,z<9?13:15)),maxzoom:13,filter:kind('locality')},
  {dataLayer:'places',symbolizer:text(c.subplace_label,font(500,12)),minzoom:12,filter:(z,f)=>f.props.kind==='macrohood'||f.props.kind==='neighbourhood'&&z>14},
  {dataLayer:'roads',symbolizer:street(11.5),minzoom:14,filter:kind('highway','major_road')},{dataLayer:'roads',symbolizer:street(11),minzoom:15,filter:kind('minor_road')},
  {dataLayer:'water',symbolizer:text(c.ocean_label,font('italic 500',12)),filter:(z,f)=>f.geomType===1&&!!f.props.name}]}
let amLoad=null;const amDark=()=>document.documentElement.dataset.theme==='dark';
const amLibrary=()=>amLoad??=new Promise((ok,no)=>{const s=document.createElement('script');s.src='map.js';s.onload=ok;s.onerror=()=>{s.remove();amLoad=null;no(new Error('map'))};document.head.append(s)});
function amLayer(box){const am=box.am,colors=amColors(amDark()?AM_DARK:AM_LIGHT),lang=document.documentElement.lang.slice(0,2)||'en';am.dark=amDark();am.layer?.remove();
 am.layer=protomapsL.leafletLayer({url:new URL('api/map/',document.baseURI).href+'{z}/{x}/{y}',maxDataZoom:14,paintRules:protomapsL.paintRules(colors).map(r=>r.dataLayer==='boundaries'?{...r,maxzoom:9}:r),labelRules:amLabels(colors,lang),backgroundColor:colors.earth,lang,attribution:''});
 am.layer.on('load',()=>am.el.classList.add('in'));am.layer.addTo(am.map)}
async function amDraw(box,p,o,press){box.press=press;box.p=p;box.o=o;if(!box.am){if(box.busy)return;box.busy=true;await amLibrary();
  setHTML(box,html`<div class="am" aria-label="${t('Map')}"></div><a class="am-by" href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener noreferrer">© OpenStreetMap</a>`);
  const map=L.map(box.firstChild,{attributionControl:false,zoomControl:false,scrollWheelZoom:false,dragging:!matchMedia('(pointer:coarse)').matches,maxZoom:18,zoomSnap:.5});box.am={map,el:box.firstChild,pins:new Map()};p=box.p;o=box.o}
 const am=box.am,rows=p.rows.filter(r=>r.at),points=[...rows.map(r=>r.at),...(p.hub?.at?[p.hub.at]:[])],key=JSON.stringify(points);
 if(am.key!==key){am.key=key;am.map.fitBounds(L.latLngBounds(points),{paddingTopLeft:[24,44],paddingBottomRight:[44,28],maxZoom:16,animate:!!am.layer&&!rwStill()})}
 if(!am.layer||am.dark!==amDark())amLayer(box);
 if(p.hub?.at&&!am.hub)am.hub=L.marker(p.hub.at,{icon:L.divIcon({className:'am-hub',html:Object.assign(document.createElement('span'),{textContent:p.hub.name[0].toUpperCase()+p.hub.name.slice(1)}),iconSize:null,iconAnchor:[8,10]}),interactive:false,keyboard:false}).addTo(am.map);
 for(const [n,m] of am.pins)if(!rows.some(r=>r.n===n)){m.remove();am.pins.delete(n)}
 for(const r of rows){let m=am.pins.get(r.n);if(!m){m=L.marker(r.at,{icon:L.divIcon({className:'am-pin',html:String(r.n),iconSize:[32,32],iconAnchor:[2,31]}),title:r.name,alt:r.name}).on('click',()=>box.press(r.n)).addTo(am.map);am.pins.set(r.n,m)}
  const see=o.see===r.n,e=m.getElement();e.classList.toggle('see',see);e.setAttribute('aria-pressed',see);m.setZIndexOffset(see?1000:0)}}
new MutationObserver(()=>{for(const box of document.querySelectorAll('.rw-map'))if(box.am?.layer&&box.am.dark!==amDark())amLayer(box)}).observe(document.documentElement,{attributeFilter:['data-theme']});
