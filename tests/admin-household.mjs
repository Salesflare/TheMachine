// A made-up household for the Admin page (dashboard/admin.js), as machine/admin/page.py answers. Every shop and thing is invented.
export const TODAY='2026-12-28',NOW=new Date('2026-12-28T09:00:00Z');
let n=100;
const buy=(name,supplier,bought_on,total,more={})=>{const id='b:'+(++n),event=n*10;
 return {id,supplier,bought_on,items:name?[].concat(name).map(x=>typeof x==='string'?{name:x}:x):[],...(total?{total,currency:'EUR'}:{}),paid:{on:bought_on,event:event+1},side:'personal',side_by:'mailbox',
  papers:[{event,role:'order',at:bought_on},{event:event+1,role:'receipt',at:bought_on}],...more}};
const until=(day,how='stated',more={})=>({day,how,event:1700,...more});
const shoes=buy('Running shoes','Stridewell','2026-12-23','94.95',{number:'SW-20481',parcels:[{carrier:'DPD',number:'05225678901234',link:'https://www.dpdgroup.com/x',state:'out',at:'2026-12-28T07:10:00+00:00',event:1401,expected:'2026-12-28'}]}),
 lamp=buy('Floor lamp','Nordlys Home','2026-12-20','79.00',{parcels:[{state:'pickup',at:'2026-12-27T10:00:00+00:00',event:1402,place:'Corner Kiosk',code:'4821',until:'2027-01-02'}]}),
 grinder=buy('Coffee grinder','Kettle & Kin','2026-12-24','129.00',{parcels:[{state:'shipped',at:'2026-12-26T10:00:00+00:00',event:1403,expected:'2026-12-30'}]}),
 shelf=buy('Bookshelf','Holm & Elm Furniture and Interiors','2026-12-11','175.00',{parcels:[{state:'delayed',at:'2026-12-19T10:00:00+00:00',event:1404,expected:'2026-12-17'}]}),
 coat=buy('Wool coat','Fjordline','2026-12-09','189.00',{return:until('2026-12-30')}),
 chair=buy('Desk chair with armrests, headrest and wheels for hard floors','Holm & Elm Furniture and Interiors','2026-12-12','249.00',{return:until('2027-01-15','worked out',{return_days:30,from:'delivery'})}),
 speaker=buy('Bluetooth speaker','Voltaro','2026-05-15','59.95',{return:{how:'worked out',return_days:14,from:'delivery',event:1700}}),
 kettle=buy('Kettle','Kettle & Kin','2026-12-14','49.00',{return:until('2027-01-20')}),
 phone=buy([{name:'Phone, Voltaro P9',serial:'356938035643809',price:'699.00',qty:1},{name:'Case, clear',price:'5.95',qty:2}],'Voltaro','2026-06-03','704.95',{number:'BR-1001',warranty:until('2028-06-09','worked out',{warranty_months:24,from:'delivery',event:2001}),
  papers:[{event:2000,role:'order',at:'2026-06-03'},{event:2001,role:'invoice',at:'2026-06-04',number:'2026-88'}],parcels:[{carrier:'UPS',number:'1Z999AA10123456784',state:'delivered',at:'2026-06-09T10:00:00+00:00',delivered_on:'2026-06-09',event:2002}]});
const sub=(name,price,next,more={})=>{const id='c:'+(++n),event=n*10;return {id,kind:'subscription',name,supplier:name.split(' ')[0],price,currency:'EUR',period:'month',next:{day:next,how:'worked out'},side:'personal',side_by:'mailbox',payer:'personal',yearly:{total:String(price*12),currency:'EUR',how:'worked out',event},
  charges:['2026-10-05','2026-11-05','2026-12-05'].map((on,i)=>({on,total:price,currency:'EUR',event:event+i,paid:true})),papers:[{event,role:'receipt',at:'2026-12-05'}],...more}};
const trial=sub('Canvasly Pro','15.00','2027-01-02',{trial:true,ends:'2027-01-02',charges:[],yearly:undefined,papers:[{event:3001,role:'notice',at:'2026-12-20'}]}),
 film=sub('Streamly Standard','9.99','2027-01-05',{change:{price:'12.99',currency:'EUR',from:'2027-02-01',event:3002}}),
 power=sub('Wattly Comfort Vast','95.00','2027-01-04',{kind:'utility',utility:'electricity',power:'9.2 kVA',ends:'2027-02-28',notice_by:'2027-01-31',numbers:{customer:'771200'},usage:{usage:'3480',unit:'kWh',usage_from:'2025-11-01',usage_to:'2026-10-31'},yearly:{total:'1184.20',currency:'EUR',how:'settlement',event:3003}}),
 news=sub('Morning Paper Digital','29.00','2027-01-19',{canceled:true,ends:'2027-01-19'}),
 notes=sub('Notely Team with shared folders and history','12.00','2027-01-15',{currency:'USD',yearly:{total:'144.00',currency:'USD',how:'worked out'},before:{price:'10.00',on:'2026-12-05',rose:true},rose:2}),
 cloud=sub('Cloudvault Family','99.00','2027-09-12',{period:'year',yearly:{total:'99.00',currency:'EUR',how:'worked out'}});
const counts=(document,name,supplier,ends,more={})=>{const id='d:'+(++n);return {id,document,name,supplier,ends,side:'personal',side_by:'mailbox',papers:[{event:n*10,role:'notice',at:'2026-10-02'}],...more}};
const docs=[counts('inspection','Boiler inspection','Morel Heating','2027-01-18',{number:'MH-0918'}),counts('voucher','Harbor Books','Harbor Books','2027-06-20',{price:'50.00',currency:'EUR',number:'HB-4471'}),counts('certificate','First aid certificate','Riverside First Aid','2028-11-30',{number:'RFA-66120'})];
export const household=()=>structuredClone({today:TODAY,reading:null,bills:{rows:[],n:0,groups:[]},docs:{rows:docs,n:3,more:false},way:{rows:[lamp,shoes,shelf,grinder],n:4,more:false},maybe:{rows:[],n:0,more:false},back:{rows:[coat,chair,kettle],n:3,more:false},subs:{rows:[trial,power,film,notes,news,cloud],n:6,more:false,groups:[{id:'personal',name:'',n:6,yearly:'1518.28',currency:'EUR'}]},
 all:{rows:[grinder,shoes,buy('Notebooks and pens','Pine & Paper','2026-12-21','24.00',{currency:'$'}),buy('Garden service','Greenway Works','2026-12-18','310.00',{unconfirmed:true,paid:undefined,papers:[{event:1900,role:'invoice',at:'2026-12-18'}]}),shelf,coat,
  buy('Rain boots','Bramble Kids','2026-11-24','32.00',{refunds:[{total:'12.50',currency:'EUR',on:'2026-11-29',event:1950}]}),buy('Winter tires','Tern Tools','2026-11-02','412.00',{canceled:true}),phone,speaker],next:['2026-11-02','b:1']}});
// Bills with no thing named, by who pays
const bills=(name,...of)=>({id:'b:'+(++n),name,n:of.length,bills:of.map(([at,total])=>({event:++n*10,at,total,currency:'EUR'}))});
export const billed=()=>{const of=(payer,...rows)=>rows.map(r=>({...r,payer}));return {n:6,groups:[['work:Bluebird','Bluebird'],['work:Northwind','Northwind'],['personal','']].map(([id,name])=>({id,name,n:2})),rows:[...of('work:Bluebird',bills('Tallyworks Accountants',['2026-12-09','420.00'],['2026-09-08','420.00'],['2026-06-10','395.00']),bills('Corner Print',['2026-11-20','89.50'])),
 ...of('work:Northwind',bills('Morel Heating',['2026-12-02','186.00'],['2026-02-17','142.75']),bills('Harbor Couriers',['2026-10-28','34.20'])),...of('personal',bills('Garage Tern',['2026-11-05','318.45']),bills('Dentist Linde',['2026-10-14','62.00']))]}};
export const empty=reading=>({today:TODAY,reading,bills:{rows:[],n:0,groups:[]},way:{rows:[],n:0},maybe:{rows:[],n:0},back:{rows:[],n:0},subs:{rows:[],n:0,groups:[]},docs:{rows:[],n:0},all:{rows:[],next:null}});
// Two companies and Personal, with more lines than anyone wants to scroll past
export const companies=()=>{const d=household(),kinds=['Mailhub','Adreach Search','Payrolly','Deskspace','Hostway','Ticketly','Meetly','Signwell','Backlog','Statwise','Formly','Cardex'],more=(id,count)=>kinds.slice(0,count).map((name,i)=>({...sub(name,String(20+i*7)+'.00','2027-01-'+(10+i)),payer:id,...(i===1?{varies:true}:{})}));
 const north=more('work:Northwind',12),blue=more('work:Bluebird',4);Object.assign(d.subs.rows[3],{payer:'work:Northwind',look:true});
 d.subs={rows:[d.subs.rows[3],...d.subs.rows.filter((r,i)=>i!==3),...north,...blue],n:22,more:false,groups:[{id:'work:Bluebird',name:'Bluebird',n:4,yearly:'1068.00',currency:'EUR',months:[]},{id:'work:Northwind',name:'Northwind',n:13,yearly:'7992.00',currency:'EUR',monthly:'684.20',past:'7188.00',months:['0.00','634.40','861.90','641.35','655.00','662.80','658.10','671.75','664.50','689.30','702.90','346.00'].map((v,i)=>['2026-'+String(i+1).padStart(2,'0'),v])},{id:'personal',name:'',n:5,yearly:'1403.08',currency:'EUR'}]};return structuredClone(d)};
