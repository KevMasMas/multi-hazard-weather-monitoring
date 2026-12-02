/** Editable scientific slides from the shared, recorded publication facts. */
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const OUT = path.join(ROOT, 'final_project');
const BUILD = path.join(ROOT, 'data/curated/static_presentation_build');
const MODULES = process.env.CODEX_RUNTIME_NODE_MODULES;
const SKILL = process.env.CODEX_PRESENTATION_SKILL;
const PYTHON = process.env.CODEX_RUNTIME_PYTHON;
if (!MODULES || !SKILL || !PYTHON) throw new Error('Set the documented bundled runtime paths.');
process.env.RUNTIME_NODE_MODULES = MODULES;
const require = createRequire(import.meta.url);
const { Presentation, PresentationFile, registerPdfFontFace } = await import(pathToFileURL(require.resolve('@oai/artifact-tool', {paths:[MODULES]})).href);
const { finalizePresentation, applyPresentationChartFont } = await import(pathToFileURL(path.join(SKILL, 'container_tools/artifact_tool_utils.mjs')).href);
const F = JSON.parse(await fs.readFile(path.join(OUT, 'evidence/publication_facts.json'), 'utf8'));
const C = {ink:'#2D2D2D', blue:'#285C41', orange:'#967044', gray:'#465247', pale:'#DDECC7', white:'#FCFCFD', green:'#CFE3B1', lime:'#B9D96A'};
await fs.mkdir(BUILD, {recursive:true});
for (const face of [
  {file:'arial.ttf',weight:400,style:'normal'},
  {file:'arialbd.ttf',weight:700,style:'normal'},
  {file:'ariali.ttf',weight:400,style:'italic'},
  {file:'arialbi.ttf',weight:700,style:'italic'},
]) registerPdfFontFace({family:'Arial',weight:face.weight,style:face.style,source:new Uint8Array(await fs.readFile('C:/Windows/Fonts/'+face.file))});


function text(s, value, x, y, w, h, size=26, color=C.ink, bold=false) {
  const box=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});
  box.text=value;box.text.insets=0;box.text.style={fontFamily:'Arial',fontSize:size,color,bold};return box;
}
function slide(p, title, index, source, section='PROJECT DEFENSE') {
  const s=p.slides.add();s.background.fill=C.white;
  text(s,section,58,29,1150,26,15,C.blue,true);
  text(s,title,58,77,1164,72,39,C.ink,true);
  rect(s,0,654,1184,2,C.green);
  rect(s,58,662,1222,2,C.green);
  text(s,source,58,673,1100,26,12,C.gray);
  text(s,String(index).padStart(2,'0'),1178,670,45,30,17,C.gray);
  s.speakerNotes.text='Source: '+source+'\nData: final_project/evidence/publication_facts.json.';
  return s;
}
function chart(s,type,x,y,w,h,categories,series,options={}) {
  const ch=s.charts.add(type,{position:{left:x,top:y,width:w,height:h},categories,series,hasLegend:series.length>1,
    legend:{position:'bottom',overlay:false,textStyle:{typeface:'Arial',fontSize:18,fill:C.ink}},
    chartFill:C.white,plotAreaFill:C.white,
    xAxis:{tickLabelPosition:'low',textStyle:{typeface:'Arial',fontSize:17,fill:C.gray},line:{fill:'#CAD6DE',width:1},majorGridlines:null},
    yAxis:{textStyle:{typeface:'Arial',fontSize:17,fill:C.gray},majorGridlines:{fill:'#DFE7ED',width:1},numberFormatCode:'0.0'},...options});
  applyPresentationChartFont(ch,{fontFamily:'Arial'});return ch;
}
async function finish(p,name,size,nativeCharts) {
  const dir=path.join(BUILD,name);await fs.mkdir(dir,{recursive:true});
  for (const [i,s] of p.slides.items.entries()) {
    await fs.writeFile(path.join(dir,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await (await p.export({slide:s,format:'png',scale:2})).arrayBuffer()));
  }
  const draft=path.join(dir,'candidate.pptx');await (await PresentationFile.exportPptx(p)).save(draft);
  await fs.mkdir(path.join(dir,'final'),{recursive:true});
  const final=path.join(dir,'final','validated-'+Date.now()+'.pptx');
  await finalizePresentation({workspaceDir:BUILD,candidatePath:draft,finalPath:final,pythonExecutable:PYTHON,
    integrityValidatorPath:path.join(SKILL,'container_tools/inspect_presentation_package_integrity.py'),
    layoutValidatorPath:path.join(SKILL,'container_tools/inspect_presentation_layout_geometry.py'),
    layoutArgs:['--expected-slide-size-emu',`${Math.round(size[0]*9525)},${Math.round(size[1]*9525)}`,'--validate-heading-fit'],
    explicitTotalSlideCount:p.slides.items.length,requiredNativeChartOwnerSlides:nativeCharts,
    fontPolicy:{basis:'design',families:['Arial']},materializeLiteralChartWorkbooks:true,
    verifyArtifactToolImport:true,receiptPath:path.join(dir,'validation-'+Date.now()+'.json')});
  await fs.copyFile(final,path.join(OUT,name+'.pptx'));
  execFileSync(PYTHON,[path.join(ROOT,'scripts/final_project/render_pdf_copy.py'),dir,path.join(OUT,name+'.pdf'),String(size[0]),String(size[1])],{stdio:'inherit'});
  console.log(name+': '+p.slides.items.length+' slides, editable charts, PPTX and PDF saved.');
}


function rect(s,x,y,w,h,fill){return s.shapes.add({geometry:'rect',position:{left:x,top:y,width:w,height:h},fill,line:{fill:'none',width:0}});}
function label(s,value,x,y,w,color=C.blue){text(s,value,x,y,w,32,20,color,true);}
function panel(s,x,y,w,h,fill=C.pale) {
  return s.shapes.add({geometry:'roundRect',position:{left:x,top:y,width:w,height:h},fill,line:{fill:'none',width:0}});
}
function node(s,a,b,x,y,w=225) {
  panel(s,x,y,w,110);
  text(s,a,x+18,y+18,w-36,34,25,C.ink,true);
  text(s,b,x+18,y+59,w-36,42,20,C.gray);
}
async function image(s,file,x,y,w,h,alt){s.images.add({blob:new Uint8Array(await fs.readFile(file)),contentType:file.endsWith('.jpg')?'image/jpeg':'image/png',fit:'contain',alt,position:{left:x,top:y,width:w,height:h}});}
const evidence = path.join(OUT,'evidence/business_dashboard_20261201');
const review = JSON.parse(await fs.readFile(path.join(evidence,'browser_review.json'),'utf8'));
const demo = review.prepared_demo;
const p=Presentation.create({slideSize:{width:1280,height:720}});
let s=p.slides.add();s.background.fill=C.white;
rect(s,0,654,1280,2,C.green);rect(s,58,662,1222,2,C.green);
panel(s,896,34,360,584,C.pale);
panel(s,952,107,270,437,C.green);
panel(s,1019,184,171,280,C.lime);
panel(s,1035,249,141,129,C.white);
await image(s,path.join(ROOT,'workshop_4/report/assets/Escudo.png'),1045,257,121,112,'University shield');
text(s,'TEAM 9  /  DATA ANALYSIS PROGRAMMING 2026-III',65,57,765,32,19,C.blue,true);
text(s,'Oklahoma\nweather history',65,147,795,220,80,C.ink,true);
text(s,'What did Oklahoma report and what did we measure?',67,392,782,67,27,C.blue,true);
text(s,'Kevin David Rincon Valencia  ·  Pablo Garzón Gómez',67,526,785,43,25,C.ink,true);
text(s,'Universidad Distrital Francisco José de Caldas',67,578,775,40,22,C.gray);
s.speakerNotes.text='Course project, Team 9. Saved historical data and dashboard evidence.';

s=slide(p,'The analyst’s view of Oklahoma',2,'Sources: NOAA Storm Events and GHCN-Daily · Historical coverage: 2021–2025.','BUSINESS DASHBOARD  /  SCOPE');
panel(s,66,183,1148,96);
text(s,'Case study  /  April–June 2025',88,212,1100,45,34,C.ink,true);
text(s,'Reported across Oklahoma',68,327,544,57,34,C.blue,true);
text(s,'NOAA Storm Events',68,404,530,41,26,C.ink,true);
text(s,'Event types and counts for the selected months.',68,465,505,89,25,C.gray);
text(s,'Measured at Will Rogers',655,327,550,57,34,C.blue,true);
text(s,'GHCN-Daily',655,404,530,41,26,C.ink,true);
text(s,'Rain and temperature from one station in Oklahoma City.',655,465,520,89,25,C.gray);
text(s,'Use the same dates to read each source within its geographic scope.',68,587,1125,50,24,C.gray);

s=slide(p,'Hail was the most reported event type',3,
  'Saved Storytelling captures · April–June 2025 · Oklahoma NOAA reports.','BUSINESS DASHBOARD  /  REPORTED EVENTS');
const staticEvidence=path.join(OUT,'evidence/business_static_demo');
text(s,'ALL REPORTED TYPES',67,168,412,34,18,C.blue,true);
await image(s,path.join(staticEvidence,'all-types.jpg'),65,209,412,139,'All reported types KPI showing 1,320 records');
text(s,'HAIL FILTER APPLIED',67,375,412,34,18,C.blue,true);
await image(s,path.join(staticEvidence,'hail-only.jpg'),65,416,412,139,'Hail KPI showing 675 records');
text(s,'April–June 2025',67,578,412,38,24,C.ink,true);
text(s,'The ranking compares all types in both views',531,172,681,43,25,C.ink,true);
await image(s,path.join(staticEvidence,'event-ranking.jpg'),518,228,692,344,'NOAA report type ranking with hail highlighted');
text(s,'Several records can describe the same storm.',534,578,682,38,22,C.gray);

s=slide(p,'The station recorded more rain than a year earlier',4,
  'GHCN-Daily Gold · USW00013967 · April–June comparisons.','BUSINESS DASHBOARD  /  STATION MEASUREMENTS');
chart(s,'bar',54,185,610,365,['Apr–Jun 2024','Apr–Jun 2025'],
  [{name:'Recorded rainfall',values:[demo.previous_year_same_months_mm,demo.total_mm],fill:C.blue}],
  {barOptions:{direction:'column'},yAxis:{title:'Total precipitation (mm)',min:0,numberFormatCode:'0',textStyle:{typeface:'Arial',fontSize:18}},
    dataLabels:{showValue:true,position:'outEnd',numberFormatCode:'0.0',textStyle:{typeface:'Arial',fontSize:22}}});
text(s,'Monthly rainfall in 2025',713,216,495,60,31,C.ink,true);
for (const [i, month] of ['April','May','June'].entries()) {
  text(s,month,714,306+73*i,230,51,29,C.gray);
  text(s,`${demo.precipitation_mm_by_month[i].toFixed(1)} mm`,946,306+73*i,243,51,31,C.blue,true);
}
text(s,'+378.8 mm  /  +139.4%',70,568,600,55,30,C.blue,true);
text(s,'91 measured days in each period',70,615,600,35,22,C.gray);
text(s,'Will Rogers station',713,566,495,45,27,C.ink,true);
text(s,'USW00013967 · Oklahoma City',713,611,495,36,20,C.gray);

s=slide(p,'How we prepared the data',5,'Sources: Workshops 1–3 · canonical mapping, Airflow runs and verified PySpark Gold.','METHOD  /  DATA PREPARATION');
node(s,'Bronze','Save the original files',66,188,355);
node(s,'Silver','Check and organize the records',463,188,355);
node(s,'Gold','Count reports and total rain',860,188,355);
text(s,'→',426,218,36,55,30,C.blue,true);text(s,'→',824,218,36,55,30,C.blue,true);
text(s,'Airflow runs the steps. PostgreSQL stores the checked records. PySpark builds the Gold tables for Dash.',66,326,1140,69,25,C.gray);
panel(s,66,428,548,171);
panel(s,646,428,568,171,'#E7F0DA');
text(s,'Keep the meaning of each time field',86,448,505,61,26,C.ink,true);
text(s,'Event times use UTC. Daily readings keep their calendar date.',86,516,500,69,22,C.gray);
text(s,'Count each source record once',666,448,525,51,26,C.ink,true);
text(s,'A second run of saved NWS alerts and observations added zero records.',666,510,510,71,22,C.gray);

s=slide(p,'Clipping would remove over one third of recorded rain',6,
  'Workshop 3 clipping_experiment.csv · P5–P95 trial on a copy of the 2021–2025 daily series.','DATA CURATION  /  DECISION');
chart(s,'bar',45,181,745,360,['Recorded values','Clipping trial'],
  [{name:'Accumulated rain',values:[Number(F.clipping_experiment.original_total_mm.toFixed(1)),Number(F.clipping_experiment.trial_total_mm.toFixed(1))],fill:C.blue,points:[{idx:1,fill:C.orange}]}],
  {barOptions:{direction:'column'},yAxis:{title:'Total precipitation (mm)',min:0,numberFormatCode:'#,##0',textStyle:{typeface:'Arial',fontSize:18}},
    dataLabels:{showValue:true,position:'outEnd',numberFormatCode:'#,##0.0',textStyle:{typeface:'Arial',fontSize:22}}});
text(s,'78.64%',842,193,370,75,57,C.blue,true);
text(s,'of station days had zero rain.',842,278,365,90,26,C.ink);
text(s,'We checked unusually high values on rainy days and kept the original readings.',842,405,365,145,27,C.ink,true);
text(s,'The trial reduced the accumulated total by 35.53%. The dashboard uses the recorded values.',65,591,1150,62,24,C.gray);

s=slide(p,'How to assess an unusually wet month',7,
  'Historical reference from GHCN-Daily Gold · USW00013967.','USING THE DASHBOARD');
await image(s,path.join(evidence,'02-precipitation-heatmap.jpg'),54,185,735,363,'Station rainfall heatmap, 2021 through 2025');
text(s,'April 2025  /  318.7 mm',68,577,699,54,31,C.blue,true);
text(s,'1. Compare the same month',815,207,395,72,27,C.ink,true);
text(s,'2. Check the measured days',815,324,395,72,27,C.ink,true);
text(s,'3. Review the daily readings',815,441,395,72,27,C.ink,true);
text(s,'Historical reference for one station',815,558,395,72,22,C.gray);

s=slide(p,'What the analyst can take from the dashboard',8,
  'Workshop 4 Airflow and Gold evidence · December 1 business dashboard browser review.','CONCLUSION');
text(s,'Compare reported events and station measurements with their dates and coverage visible.',66,177,1145,132,42,C.ink,true);
await image(s,path.join(OUT,'assets/ieee_governance_cards.png'),67,367,1142,91,'Governance cards showing 19,039 unique records and structural checks');
text(s,'Governance checks the data behind the business view.',68,484,1140,53,26,C.blue,true);
text(s,'Historical prototype · regional compound hazard score remains a design.',68,585,1143,51,24,C.gray);
await finish(p,'Final_Presentation',[1280,720],[4,6]);
