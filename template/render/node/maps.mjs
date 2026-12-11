import fs from 'fs';
import * as topo from 'topojson-client';
import {geoNaturalEarth1, geoMercator, geoPath} from 'd3-geo';
const w50=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json'));
const w110=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-110m.json'));
const c110=topo.feature(w110,w110.objects.countries), c50=topo.feature(w50,w50.objects.countries);
const out={};
// world map 1920x1080 natural earth
const pw=geoNaturalEarth1().fitExtent([[40,60],[1880,1040]],{type:'Sphere'});
const gw=geoPath(pw);
out.world=c110.features.map(f=>({id:f.id,n:f.properties.name,d:gw(f)}));
out.worldVN=gw(c50.features.find(f=>f.properties.name==='Vietnam'));
const P=(p,ll)=>p(ll).map(v=>Math.round(v*10)/10);
out.wpts={VN:P(pw,[106,16]),US:P(pw,[-93.3,44.9]),UK:P(pw,[-1.5,52.5]),AR:P(pw,[-58.4,-34.6]),HCM:P(pw,[106.7,10.8])};
// Vietnam map: fit VN into box 
const vn=c50.features.find(f=>f.properties.name==='Vietnam');
const pv=geoMercator().fitExtent([[0,0],[700,960]],vn);
const gv=geoPath(pv);
out.vn=gv(vn);
out.vnNeighbors=c50.features.filter(f=>['China','Laos','Cambodia','Thailand'].includes(f.properties.name)).map(f=>gv(f));
out.vpts={HCM:P(pv,[106.7,10.78]),HN:P(pv,[105.85,21.03]),CB:P(pv,[107.05,20.73]),QNg:P(pv,[108.8,15.12]),DN:P(pv,[108.2,16.05]),HS:P(pv,[111.6,16.5]),TS:P(pv,[114.3,10.0])};
fs.writeFileSync('../maps.js','window.MAPS='+JSON.stringify(out)+';');
console.log(Object.keys(out), out.vpts, out.wpts, (fs.statSync('../maps.js').size/1024|0)+'KB');
