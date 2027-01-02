/* Stylised journey map for the Imams' travels (art by the owner, ported from his sample). Loaded on demand by showSafar. */
(function(){
'use strict';
var VW=900,VH=560;
  /* ---------- mosque / landmark icons (inline SVG, drawn at origin, base at y=12) ---------- */
  function mosqueIcon(type){
    var minaret = function(x,h,cap){
      return '<g><rect x="'+(x-2.2)+'" y="'+(12-h)+'" width="4.4" height="'+h+'" rx="1.6" fill="#f3e6c8" stroke="#a97e2f" stroke-width=".8"/>'
        + '<rect x="'+(x-3.6)+'" y="'+(12-h+7)+'" width="7.2" height="3" rx="1.2" fill="#e7d3a3" stroke="#a97e2f" stroke-width=".7"/>'
        + '<path d="M'+(x-3.4)+' '+(12-h)+' L'+x+' '+(4-h)+' L'+(x+3.4)+' '+(12-h)+' Z" fill="'+cap+'" stroke="#7c5a14" stroke-width=".7"/>'
        + '<circle cx="'+x+'" cy="'+(2.6-h)+'" r="1.5" fill="#e9c766"/></g>';
    };
    var arches = function(y,n,w){
      var s="", step=(w*2)/n;
      for(var i=0;i<n;i++){
        var x=-w+step*i+step/2;
        s+='<path d="M'+(x-2.4)+' '+y+' v-5 a2.4 2.4 0 0 1 4.8 0 v5 Z" fill="#5b4320" opacity=".75"/>';
      }
      return s;
    };
    var base = function(w,fill){
      return '<rect x="'+(-w)+'" y="-4" width="'+(w*2)+'" height="16" rx="2" fill="'+fill+'" stroke="#a97e2f" stroke-width=".9"/>'
        + '<rect x="'+(-w-1.5)+'" y="-7" width="'+(w*2+3)+'" height="3.6" rx="1.4" fill="#e7d3a3" stroke="#a97e2f" stroke-width=".7"/>'
        + arches(11,5,w-4);
    };
    var dome = function(fill,rib){
      return '<path d="M-13 -6 C-13 -19 -6 -24 0 -31 C6 -24 13 -19 13 -6 Z" fill="'+fill+'" stroke="#7c5a14" stroke-width=".9"/>'
        + (rib?'<path d="M-7 -7 C-7 -16 -3.5 -22 0 -29 M7 -7 C7 -16 3.5 -22 0 -29 M0 -6 V-30" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="1.1"/>'
              :'<path d="M-8 -8 C-6 -17 -3 -22 1 -27" fill="none" stroke="rgba(255,255,255,.65)" stroke-width="2.2" stroke-linecap="round"/>')
        + '<line x1="0" y1="-31" x2="0" y2="-36" stroke="#a97e2f" stroke-width="1.4"/>'
        + '<path d="M2.8 -38.5 a3.4 3.4 0 1 0 0 5.4 a2.7 2.7 0 1 1 0 -5.4Z" fill="#e9c766" stroke="#a97e2f" stroke-width=".6"/>';
    };
    if(type==="kaaba"){
      return '<g>'
        + '<path d="M-17 -16 L0 -25 L17 -16 L0 -7 Z" fill="#3a3a40" stroke="#15151a" stroke-width=".9"/>'
        + '<path d="M-17 -16 L0 -7 L0 13 L-17 4 Z" fill="#17171c" stroke="#000" stroke-width=".9"/>'
        + '<path d="M0 -7 L17 -16 L17 4 L0 13 Z" fill="#26262e" stroke="#000" stroke-width=".9"/>'
        + '<path d="M-17 -11.5 L0 -2.5 L0 1.5 L-17 -7.5 Z" fill="url(#goldGrad)"/>'
        + '<path d="M0 -2.5 L17 -11.5 L17 -7.5 L0 1.5 Z" fill="#b98a1e"/>'
        + '<path d="M7 1 L12 -1.6 L12 8 L7 10.6 Z" fill="url(#goldGrad)" stroke="#7c5a14" stroke-width=".7"/>'
        + '</g>';
    }
    if(type==="prophet"){
      return '<g>'+minaret(-21,44,"#1d7a52")+minaret(21,44,"#1d7a52")
        + base(19,"#fdf6e3")
        + '<path d="M-16 -7 C-16 -14 -11 -16 -8 -19 C-5 -16 -1 -14 -1 -7Z" fill="#e9e2cc" stroke="#a97e2f" stroke-width=".7"/>'
        + '<path d="M1 -7 C1 -14 5 -16 8 -19 C11 -16 16 -14 16 -7Z" fill="#e9e2cc" stroke="#a97e2f" stroke-width=".7"/>'
        + dome("url(#domeGreen)",false)+'</g>';
    }
    if(type==="central"){
      return '<g>'+minaret(-21,40,"#1b8a9e")+minaret(21,40,"#1b8a9e")
        + base(19,"#f0dfba")
        + '<rect x="-8" y="-16" width="16" height="12" fill="#2a7f9e" stroke="#155e73" stroke-width=".8"/>'
        + '<path d="M-4.5 -4 v-6 a4.5 4.5 0 0 1 9 0 v6Z" fill="#123f4d"/>'
        + dome("url(#domeTurq)",true)+'</g>';
    }
    if(type==="golden"){
      return '<g>'+minaret(-21,42,"#c9a227")+minaret(21,42,"#c9a227")
        + base(19,"#e9ddba")+dome("url(#goldGrad)",true)+'</g>';
    }
    if(type==="levant"){
      return '<g>'
        + '<g><rect x="15" y="-30" width="8" height="42" rx="1.6" fill="#e8d9b8" stroke="#a97e2f" stroke-width=".9"/>'
        + '<rect x="13.4" y="-35" width="11.2" height="6" rx="1.4" fill="#d9c48f" stroke="#a97e2f" stroke-width=".8"/>'
        + '<path d="M14.6 -35 L19 -41 L23.4 -35Z" fill="#4d7c5f" stroke="#33523e" stroke-width=".7"/></g>'
        + base(18,"#f4e9cd")
        + '<path d="M-13 -6 C-13 -17 -6 -21 0 -27 C6 -21 13 -17 13 -6Z" fill="url(#domeGreen)" stroke="#33523e" stroke-width=".9"/>'
        + '<line x1="0" y1="-27" x2="0" y2="-32" stroke="#a97e2f" stroke-width="1.4"/>'
        + '<circle cx="0" cy="-33.4" r="1.7" fill="#e9c766"/></g>';
    }
    if(type==="egypt"){
      return '<g>'
        + '<g><rect x="16.5" y="-24" width="5" height="36" rx="1.4" fill="#e3cf9f" stroke="#a97e2f" stroke-width=".8"/>'
        + '<rect x="14.6" y="-27" width="8.8" height="3.4" rx="1.2" fill="#d9c48f" stroke="#a97e2f" stroke-width=".7"/>'
        + '<path d="M15.6 -27 L19 -38 L22.4 -27Z" fill="#8a6420" stroke="#5f440e" stroke-width=".7"/>'
        + '<circle cx="19" cy="-39.4" r="1.5" fill="#e9c766"/></g>'
        + base(18,"#efe0ba")+dome("url(#domeSand)",true)+'</g>';
    }
    return '<g>'+minaret(-20,38,"#176b54")+base(18,"#f6ead0")+dome("url(#domeGreen)",false)+'</g>';
  }
  function flagIcon(num,d){
    d=d||1;
    return '<g>'
      + '<ellipse cx="0" cy="1.5" rx="6" ry="2" fill="rgba(70,45,10,.32)"/>'
      + '<line x1="0" y1="0" x2="0" y2="-30" stroke="#6e4f16" stroke-width="2.2" stroke-linecap="round"/>'
      + '<circle cx="0" cy="-31.4" r="2.3" fill="url(#goldGrad)" stroke="#7c5a14" stroke-width=".7"/>'
      + '<path class="flag-cloth" d="M0 -29.5 C'+(8*d)+' -31.8 '+(16*d)+' -27.8 '+(24*d)+' -30 L'+(20*d)+' -23.5 L'+(24*d)+' -17 C'+(16*d)+' -14.8 '+(8*d)+' -18.8 0 -16.5 Z"/>'
      + (num?'<text class="flag-num" x="'+(11*d)+'" y="-23">'+num+'</text>':'')
      + '<circle cx="0" cy="0" r="3" fill="#7a1f2b" stroke="#fdf6df" stroke-width="1.3"/>'
      + '</g>';
  }
  var LMK={kaaba:{src:'safar/kaaba.webp',r:325/420,h:1},golden:{src:'safar/golden.webp',r:451/420,h:.86},prophet:{src:'safar/prophet.webp',r:308/420,h:1}};
  function lmImg(type,H){var m=LMK[type],h=Math.round(H*m.h),w=Math.round(h*m.r);return '<image href="'+m.src+'" x="'+(-w/2)+'" y="'+(12-h)+'" width="'+w+'" height="'+h+'" preserveAspectRatio="xMidYMax meet"/>';}
  function mosqueSvg(type,num){
    if(type==='flag')return '<svg viewBox="-12 -36 44 44" aria-hidden="true"><defs>'+mapDefs()+'</defs><g class="sf-fw">'+flagIcon(num,1)+'</g></svg>';
    return '<svg viewBox="-30 -46 60 62" aria-hidden="true"><defs>'+mapDefs()+'</defs>'
      + '<ellipse cx="0" cy="14" rx="22" ry="4" fill="rgba(70,45,10,.28)"/>'
      + lmImg(type,56)+'</svg>';
  }
  function mapDefs(){
    return '<linearGradient id="seaGrad" x1="0" y1="0" x2="0" y2="1">'
      + '<stop offset="0" stop-color="#1e6f80"/><stop offset=".55" stop-color="#14586b"/><stop offset="1" stop-color="#0d4356"/></linearGradient>'
      + '<linearGradient id="landGrad" x1="0" y1="0" x2=".7" y2="1">'
      + '<stop offset="0" stop-color="#f8ecc9"/><stop offset=".45" stop-color="#f0dcab"/><stop offset=".8" stop-color="#e6cd92"/><stop offset="1" stop-color="#dbbd7c"/></linearGradient>'
      + '<radialGradient id="landGlow" cx=".5" cy=".38" r=".75">'
      + '<stop offset="0" stop-color="#fff6da" stop-opacity=".85"/><stop offset=".6" stop-color="#fff6da" stop-opacity="0"/></radialGradient>'
      + '<linearGradient id="routeGrad" x1="0" y1="0" x2="1" y2="0">'
      + '<stop offset="0" stop-color="#a52a3a"/><stop offset=".5" stop-color="#7a1f2b"/><stop offset="1" stop-color="#c0392b"/></linearGradient>'
      + '<linearGradient id="goldGrad" x1="0" y1="0" x2="0" y2="1">'
      + '<stop offset="0" stop-color="#f6dc8a"/><stop offset=".55" stop-color="#d9ae3c"/><stop offset="1" stop-color="#a97e1c"/></linearGradient>'
      + '<linearGradient id="domeGreen" x1="0" y1="0" x2="0" y2="1">'
      + '<stop offset="0" stop-color="#3fae72"/><stop offset="1" stop-color="#14663f"/></linearGradient>'
      + '<linearGradient id="domeTurq" x1="0" y1="0" x2="0" y2="1">'
      + '<stop offset="0" stop-color="#4fc3cf"/><stop offset="1" stop-color="#17708c"/></linearGradient>'
      + '<linearGradient id="domeSand" x1="0" y1="0" x2="0" y2="1">'
      + '<stop offset="0" stop-color="#e8cf96"/><stop offset="1" stop-color="#b98d45"/></linearGradient>'
      + '<radialGradient id="orbGrad" cx=".38" cy=".32" r=".85">'
      + '<stop offset="0" stop-color="#fff3c4"/><stop offset=".55" stop-color="#e9c766"/><stop offset="1" stop-color="#a97e1c"/></radialGradient>';
  }
var GEO=null;
var V={lon0:27,lon1:72,lat0:12,lat1:45};
var P={x0:30,y0:20,kx:18.7,ky:15.8};
function setView(){
  var c=Math.cos((V.lat0+V.lat1)/2*Math.PI/180),s=Math.min(840/((V.lon1-V.lon0)*c),520/(V.lat1-V.lat0));
  P.kx=s*c;P.ky=s;P.x0=30+(840-(V.lon1-V.lon0)*P.kx)/2;P.y0=20+(520-(V.lat1-V.lat0)*P.ky)/2;
}
function proj(lat,lon){
  var x=P.x0+(lon-V.lon0)*P.kx, y=P.y0+(V.lat1-lat)*P.ky;
  return [Math.round(x*10)/10,Math.round(y*10)/10];
}
function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;');}
  function mountains(lon,lat,n,sc){
    var p=proj(lat,lon), s="";
    for(var i=0;i<n;i++){
      var x=p[0]+(i-(n-1)/2)*17*sc, h=(20+((i*7)%9))*sc, w=13*sc;
      s+='<path d="M'+(x-w)+' '+p[1]+' L'+x+' '+(p[1]-h)+' L'+(x+w)+' '+p[1]+'Z" fill="#c8a15e" stroke="#9a7434" stroke-width=".8"/>'
        +'<path d="M'+x+' '+(p[1]-h)+' L'+(x+w)+' '+p[1]+' L'+x+' '+p[1]+'Z" fill="#a87f3e" opacity=".85"/>'
        +'<path d="M'+(x-3.4*sc)+' '+(p[1]-h+6*sc)+' L'+x+' '+(p[1]-h)+' L'+(x+3.4*sc)+' '+(p[1]-h+6*sc)+' L'+x+' '+(p[1]-h+3.6*sc)+'Z" fill="#fff8e6"/>';
    }
    return s;
  }
  function dunes(lon,lat,n){
    var p=proj(lat,lon), s="";
    for(var i=0;i<n;i++){
      var x=p[0]+(i-(n-1)/2)*30, y=p[1]+(i%2)*9;
      s+='<path d="M'+(x-17)+' '+y+' Q'+x+' '+(y-11)+' '+(x+17)+' '+y+'" fill="none" stroke="#c39a4e" stroke-width="2" stroke-linecap="round" opacity=".65"/>'
        +'<path d="M'+(x-12)+' '+(y+5)+' Q'+x+' '+(y-3)+' '+(x+12)+' '+(y+5)+'" fill="none" stroke="#d9ba76" stroke-width="1.6" stroke-linecap="round" opacity=".8"/>';
    }
    return s;
  }
  function river(coords){
    var pts=coords.map(function(c){return proj(c[1],c[0]);});
    var d="M"+pts[0][0]+" "+pts[0][1];
    for(var i=1;i<pts.length;i++){
      var mx=(pts[i-1][0]+pts[i][0])/2, my=(pts[i-1][1]+pts[i][1])/2;
      d+=" Q"+pts[i-1][0]+" "+pts[i-1][1]+" "+mx+" "+my;
    }
    d+=" L"+pts[pts.length-1][0]+" "+pts[pts.length-1][1];
    return '<path d="'+d+'" fill="none" stroke="#2e7ca6" stroke-width="3.4" stroke-linecap="round" opacity=".75"/>'
         + '<path d="'+d+'" fill="none" stroke="#bfe6f2" stroke-width="1.2" stroke-linecap="round" opacity=".8"/>';
  }
  function palm(lon,lat,sc){
    var p=proj(lat,lon);
    return '<g transform="translate('+p[0]+' '+p[1]+') scale('+sc+')" stroke="#2e7d4f" stroke-width="2" fill="none" stroke-linecap="round">'
      + '<path d="M0 0 Q2 -10 0 -18" stroke="#8a6420"/>'
      + '<path d="M0 -18 Q-11 -24 -16 -17 M0 -18 Q-6 -27 -13 -26 M0 -18 Q0 -28 6 -28 M0 -18 Q8 -26 15 -22 M0 -18 Q12 -21 16 -14"/>'
      + '</g>';
  }
function poly(c){return c.map(function(q,i){var p=proj(q[1],q[0]);return (i?'L':'M')+p[0]+' '+p[1];}).join(' ')+' Z';}
function geoLand(){
  var d='';GEO.land.forEach(function(r){r.forEach(function(c,k){var p=proj(c[1],c[0]);d+=(k?'L':'M')+p[0]+' '+p[1];});d+='Z';});return d;
}
function landPath(ext){
  if(GEO&&GEO.land)return geoLand();
  var east=[[27,31.2],[30,31.3],[32.3,31.2],[34.3,31.4],[35.5,33.9],[36.2,36.6],[33,36.2],[30.5,36.8],[27.8,36.9],
    [27,45],[72,45],[72,38],[70,34.5],[66.5,29.5],[61.5,25.2],[56.5,27],[51,28.5],[48.8,30.2],[50,26.8],
    [51.5,24.8],[55.5,24.5],[56.3,26.3],[59.5,22.3],[55,17],[49,14],[45,12.7],[43.4,11.9],[38.8,20.5],
    [39.1,21.5],[38,24],[35,29.4],[34.3,27.8],[32.3,27.9],[32.5,29.9],[33.5,27.5],[35.5,23.5],[37,22],
    [38.5,18],[27,16],[27,31.2]];
  var d=poly(east);
  if(ext){
    d+=' '+poly([[27,31.2],[24,32.2],[20,32.3],[15,32.4],[10.5,34],[10,37],[3,36.8],[-2,35.2],[-6,35.8],[-9.6,32],[-13,27.5],[-13,16],[27,16]]);
    d+=' '+poly([[-9.4,37],[-9.5,43],[-1.8,43.4],[3,42.3],[0.5,40],[-0.5,38.5],[-2,36.7],[-5.4,36],[-6.3,36.7]]);
    d+=' '+poly([[-1.8,43.4],[3,42.3],[3,43.5],[9,44],[12.5,45],[13.5,45],[19,42],[20,40],[23,36.5],[26,38],[27,40],[27,45],[-1.8,45]]);
    d+=' '+poly([[72,45],[80,45],[80,28],[78,22],[75,16],[73,19],[72.6,22],[70.5,23.5],[67.5,24.5],[66.5,29.5],[70,34.5],[72,38]]);
  }
  return d;
}
function segPath(a,b){
  var p1=a.xy||proj(a.lat,a.lng),p2=b.xy||proj(b.lat,b.lng),mx=(p1[0]+p2[0])/2,my=(p1[1]+p2[1])/2,dx=p2[0]-p1[0],dy=p2[1]-p1[1],len=Math.sqrt(dx*dx+dy*dy)||1,bend=Math.min(44,len*0.15);
  return 'M'+p1[0]+' '+p1[1]+' Q'+Math.round(mx-dy/len*bend)+' '+Math.round(my+dx/len*bend)+' '+p2[0]+' '+p2[1];
}
function iconFor(en){
  en=String(en||'').toLowerCase();
  if(/^(mecca|makkah|makka)/.test(en)||/\b(mecca|makkah)\b/.test(en))return 'kaaba';
  if(/^(medina|madinah|madina)\b/.test(en)||/\b(medina|madinah)\b/.test(en)&&!/sidonia/.test(en))return 'prophet';
  if(/^(jerusalem|quds|bayt al-maqdis|al-quds)/.test(en))return 'golden';
  return 'flag';
}
var TXT={
 seas:[{lat:35.9,lon:29.8,rot:0,n:{ar:'البحر المتوسط',ur:'بحیرۂ روم',en:'MEDITERRANEAN'}},{lat:24.5,lon:36.2,rot:-52,n:{ar:'البحر الأحمر',ur:'بحیرۂ احمر',en:'RED SEA'}},{lat:19.5,lon:58.5,rot:0,n:{ar:'بحر العرب',ur:'بحیرۂ عرب',en:'ARABIAN SEA'}},{lat:26.8,lon:52.2,rot:-24,n:{ar:'الخليج',ur:'خلیج',en:'GULF'}}],
 regions:[{lat:43.4,lon:62.5,n:{ar:'خراسان وما وراء النهر',ur:'خراسان و ماوراء النہر',en:'KHURASAN & TRANSOXIANA'}},{lat:29.2,lon:44.8,n:{ar:'العراق',ur:'عراق',en:'IRAQ'}},{lat:35.2,lon:39.5,n:{ar:'الشام',ur:'شام',en:'AL-SHAM'}},{lat:23.2,lon:44.6,n:{ar:'الحجاز',ur:'حجاز',en:'HIJAZ'}},{lat:26.2,lon:29.6,n:{ar:'مصر',ur:'مصر',en:'EGYPT'}},{lat:16.2,lon:47.8,n:{ar:'اليمن',ur:'یمن',en:'YEMEN'}},{lat:32.6,lon:55.6,n:{ar:'فارس',ur:'فارس',en:'PERSIA'}}],
 extra:[{lat:39.6,lon:-4,n:{ar:'الأندلس',ur:'اندلس',en:'AL-ANDALUS'}},{lat:29.5,lon:2,n:{ar:'المغرب',ur:'مغرب',en:'MAGHRIB'}},{lat:30,lon:75,n:{ar:'الهند',ur:'ہند',en:'HIND'}}],
 north:{ar:'شمال',ur:'شمال',en:'N'}
};
function build(S,L,nameOf){
  var ext=S.some(function(s){return s.lng<27||s.lng>72||s.lat<12||s.lat>45;});
  var smallJ=S.length>0&&(Math.max.apply(null,S.map(function(s){return s.lng;}))-Math.min.apply(null,S.map(function(s){return s.lng;}))<16)&&(Math.max.apply(null,S.map(function(s){return s.lat;}))-Math.min.apply(null,S.map(function(s){return s.lat;}))<11);
  if(ext&&!smallJ){var mn=function(k){return Math.min.apply(null,S.map(function(s){return s[k];}));},mx=function(k){return Math.max.apply(null,S.map(function(s){return s[k];}));};
    var lo0=mn('lng')-8,lo1=mx('lng')+8,la0=mn('lat')-6,la1=mx('lat')+6;
    if(lo1-lo0<34){var cx=(lo0+lo1)/2;lo0=cx-17;lo1=cx+17;}
    if(la1-la0<22){var cy=(la0+la1)/2;la0=cy-11;la1=cy+11;}
    V={lon0:lo0,lon1:lo1,lat0:la0,lat1:la1};
  }else{
    /* a journey inside one small region (e.g. one province): zoom the map onto it so the route fills the picture instead of a tiny corner of a big country map */
    var mn2=function(k){return Math.min.apply(null,S.map(function(s){return s[k];}));},mx2=function(k){return Math.max.apply(null,S.map(function(s){return s[k];}));};
    var a0=mn2('lng'),a1=mx2('lng'),b0=mn2('lat'),b1=mx2('lat');
    if(S.length&&a1-a0<16&&b1-b0<11){
      var ax=(a1-a0)*0.3+0.5,ay=(b1-b0)*0.42+0.75,cxx=(a0+a1)/2,cyy=(b0+b1)/2,cc=Math.cos(cyy*Math.PI/180);
      var hw=Math.max((a1-a0)/2+ax,1.6),hh=Math.max((b1-b0)/2+ay,1.3);
      /* keep the map's 840:520 proportions */
      if(hw*cc/hh>840/520)hh=hw*cc*520/840;else hw=hh*840/520/cc;
      V={lon0:cxx-hw,lon1:cxx+hw,lat0:cyy-hh,lat1:cyy+hh};
    }else V={lon0:27,lon1:72,lat0:12,lat1:45};
  }
  setView();
  /* one marker per PLACE: all stops of the same city (or the same landmark city) share a single marker that carries all their numbers */
  var nrmC=function(c){return String((c&&c.en)||'').toLowerCase().replace(/\(.*?\)/g,'').replace(/[^a-z]/g,'');};
  var stops=[],stopG=[],gk={};
  S.forEach(function(s,i){var ic=iconFor(s.city&&s.city.en),k=ic!=='flag'?ic:(nrmC(s.city)||(Math.round(s.lat*10)+','+Math.round(s.lng*10)));
    if(gk[k]===undefined){gk[k]=stops.length;stops.push({lat:s.lat,lng:s.lng,name:nameOf(s.city),icon:ic,idx:[]});}
    stopG[i]=gk[k];stops[gk[k]].idx.push(i);});
  var narrow=window.innerWidth<700,hostW=(function(){var e=document.querySelector('.sfr'),w=e&&e.clientWidth;return Math.max(280,(w>200?w:Math.min(960,window.innerWidth-40))-18);})(),k=1.6,zz=1,LH,pts,offs,stopsDone;
  for(var att=0;att<2;att++){k=1.6;zz=1;
  for(var pass=0;pass<4;pass++){
  LH=(narrow?38:44)*k;
  var pts=stops.map(function(s){return proj(s.lat,s.lng);});
  var seen={},offs=stops.map(function(s){var sk=s.lat+','+s.lng,n=seen[sk]||0;seen[sk]=n+1;return (s.icon==='flag'?[[0,0],[-30*k,20*k],[30*k,20*k],[0,40*k]]:[[0,0],[-46*k,26*k],[46*k,26*k],[0,52*k]])[Math.min(n,3)];});
  var ip=pts.map(function(p,i){return [p[0]+offs[i][0],p[1]+offs[i][1]];});
  for(var it=0;it<80;it++){var mv=false;
    for(var a1=0;a1<ip.length;a1++)for(var b1=a1+1;b1<ip.length;b1++){
      var ddx=ip[b1][0]-ip[a1][0],ddy=ip[b1][1]-ip[a1][1];
      var fa=stops[a1].icon==='flag',fb=stops[b1].icon==='flag',rxp=(fa&&fb?92:(!fa&&!fb?120:104))*k,ryp=(fa&&fb?48:(!fa&&!fb?84:66))*k;var nx=ddx/rxp,ny=ddy/ryp,dd=Math.sqrt(nx*nx+ny*ny);
      if(dd<1){mv=true;if(dd<.01){ddx=(b1%2?1:-1)*6;ddy=(a1%2?1:-1)*6;nx=ddx/rxp;ny=ddy/ryp;dd=Math.sqrt(nx*nx+ny*ny);}
        var f=(1-dd)/dd*.5;ip[b1][0]+=ddx*f*.5;ip[b1][1]+=ddy*f*.5;ip[a1][0]-=ddx*f*.5;ip[a1][1]-=ddy*f*.5;}
    }
    ip.forEach(function(q){q[0]=Math.min(Math.max(q[0],50*k),VW-50*k);q[1]=Math.min(Math.max(q[1],62*k),VH-44*k);});
    if(!mv)break;}
  /* owner 01-01-2027: an icon pushed aside by its neighbours must never stand in the sea or in another country across the water (al-Hudaybiyya showed in Sudan):
     an icon whose anchor is not on land moves to the nearest free LAND spot; the small dot + dashed leader keep showing the true place */
  if(GEO&&GEO.land){
    var LR=GEO._pr;if(!LR||LR.key!==P.x0+','+P.kx+','+V.lat1){LR={key:P.x0+','+P.kx+','+V.lat1,r:GEO.land.map(function(r){var o=[],lp=null;r.forEach(function(c){var q=proj(c[1],c[0]);if(!lp||Math.abs(q[0]-lp[0])+Math.abs(q[1]-lp[1])>=5){o.push(q);lp=q;}});var x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;o.forEach(function(q){x0=Math.min(x0,q[0]);x1=Math.max(x1,q[0]);y0=Math.min(y0,q[1]);y1=Math.max(y1,q[1]);});o.bb=[x0,x1,y0,y1];return o;}).filter(function(o){return o.length>2;})};GEO._pr=LR;}
    var onL=function(x,y){var n=0;for(var a=0;a<LR.r.length;a++){var r=LR.r[a],bb=r.bb;if(x<bb[0]||x>bb[1]||y<bb[2]||y>bb[3])continue;var c=false;for(var q=0,w=r.length-1;q<r.length;w=q++){var A=r[q],B=r[w];if((A[1]>y)!=(B[1]>y)&&x<(B[0]-A[0])*(y-A[1])/(B[1]-A[1])+A[0])c=!c;}if(c)n++;}return n%2===1;};
    /* the icon stands on land AND the way from the true place to it crosses no sea (no hop over the Red Sea into Sudan) */
    var ok2=function(p0,x,y){if(!onL(x,y)||!onL(x,y-14*k))return false;var dx=x-p0[0],dy=y-p0[1];if(dx*dx+dy*dy<(10*k)*(10*k))return true;for(var t=.2;t<1;t+=.2)if(!onL(p0[0]+dx*t,p0[1]+dy*t))return false;return true;};
    var free=function(x,y,self){for(var u=0;u<ip.length;u++){if(u===self)continue;var fu=stops[u].icon==='flag',fs=stops[self].icon==='flag',rx=(fu&&fs?92:(!fu&&!fs?120:104))*k*.7,ry=(fu&&fs?48:(!fu&&!fs?84:66))*k*.7;if(Math.abs(ip[u][0]-x)<rx&&Math.abs(ip[u][1]-y)<ry)return false;}return true;};
    for(var ii=0;ii<ip.length;ii++){
      if(ok2(pts[ii],ip[ii][0],ip[ii][1]))continue;
      var best=null;
      for(var rr=10;rr<=150&&!best;rr+=10)for(var an=0;an<16;an++){var th=an/16*Math.PI*2,cx=pts[ii][0]+Math.cos(th)*rr*k,cy=pts[ii][1]+Math.sin(th)*rr*k;
        if(cx<50*k||cx>VW-50*k||cy<62*k||cy>VH-44*k)continue;
        if(ok2(pts[ii],cx,cy)&&free(cx,cy,ii)){best=[cx,cy];break;}}
      if(best)ip[ii]=best;
    }
  }
  offs=ip.map(function(q,i){return [q[0]-pts[i][0],q[1]-pts[i][1]];});
  var asp=narrow?(pts.length>14?0.62:(pts.length>8?0.8:0.95)):VW/VH;
  var bx0=1e9,bx1=-1e9,by0=1e9,by1=-1e9;
  pts.forEach(function(p,i){var o=offs[i];var fl=stops[i].icon==='flag',pw=(fl?56:66)*k,pt=(fl?42:62)*k,pb=(fl?34:44)*k;bx0=Math.min(bx0,p[0]+o[0]-pw);bx1=Math.max(bx1,p[0]+o[0]+pw);by0=Math.min(by0,p[1]+o[1]-pt);by1=Math.max(by1,p[1]+o[1]+pb);});
  var vw=Math.max(bx1-bx0,narrow?300:520),vh=Math.max(by1-by0,narrow?280:320);
  if(vw/vh>asp)vh=vw/asp;else if(!narrow)vw=vh*asp;
  vw=Math.min(vw,VW);vh=Math.min(vh,VH);
  var vx=Math.min(Math.max((bx0+bx1)/2-vw/2,0),VW-vw),vy=Math.min(Math.max((by0+by1)/2-vh/2,0),VH-vh);
  if(pass<3){var cpx=Math.min(vw,VW)/k;zz=(att&&narrow)?Math.min(2.4,Math.max(1,cpx/hostW)):1;k=Math.min(vw,VW)/(hostW*zz);}
  }
  /* fit the phone width; only if icons would still overlap, fall back to a wider, sideways-scrolling map */
  var ovl=false;if(narrow&&!att){for(var o1=0;o1<pts.length&&!ovl;o1++)for(var o2=o1+1;o2<pts.length;o2++){var f1=stops[o1].icon==='flag',f2=stops[o2].icon==='flag',rx2=(f1&&f2?92:(!f1&&!f2?120:104))*k*.8,ry2=(f1&&f2?48:(!f1&&!f2?84:66))*k*.8;if(Math.abs(pts[o2][0]+offs[o2][0]-pts[o1][0]-offs[o1][0])<rx2&&Math.abs(pts[o2][1]+offs[o2][1]-pts[o1][1]-offs[o1][1])<ry2){ovl=true;break;}}}
  if(!ovl)break;}
  vx=Math.round(vx);vy=Math.round(vy);vw=Math.round(vw);vh=Math.round(vh);
  var kk=k.toFixed(3);
  var tsz=function(px,sw){return ' style="font-size:'+(px*k).toFixed(1)+'px'+(sw?';stroke-width:'+(sw*k).toFixed(1)+'px':'')+'"';},cpx=narrow?(L==='ar'?15:(L==='ur'?14.5:14)):(L==='ar'?17:(L==='ur'?16:15));
  var svg='<svg style="--k:'+kk+'" viewBox="'+vx+' '+vy+' '+vw+' '+vh+'" role="img" class="sfm-svg" aria-label="'+esc(nameOf({ar:'خريطة',ur:'نقشہ',en:'Map'}))+'"><defs>'+mapDefs()+'</defs>';
  svg+='<rect x="-3000" y="-3000" width="7000" height="7000" fill="#14586b"/>';
  var land=landPath(ext);
  svg+='<path d="'+land+'" transform="translate(0 3)" fill="rgba(101,67,20,.30)" fill-rule="evenodd"/><path d="'+land+'" fill="url(#landGrad)" fill-rule="evenodd" stroke="#8f6f35" stroke-width="1.1" stroke-linejoin="round"/>';
  if(GEO){
    svg+='<clipPath id="landClip"><path clip-rule="evenodd" d="'+land+'"/></clipPath><g clip-path="url(#landClip)">';
    GEO.lines.forEach(function(ln){var q=ln.map(function(c,k){var pp=proj(c[1],c[0]);return (k?'L':'M')+pp[0]+' '+pp[1];}).join(' ');svg+='<path class="map-border" d="'+q+'"/>';});
    svg+='</g>';
    var busy=stops.map(function(st,i){var o=offs[i],ix=pts[i][0]+o[0],iy=pts[i][1]+o[1],fl=st.icon==='flag',n=st.idx.length;return fl?[ix-62*k,ix+62*k,iy-46*k,iy+26*k]:[ix-64*k,ix+(60+27*n)*k,iy-LH-10*k,iy+30*k];});
    var cxs=0,cys=0;pts.forEach(function(q){cxs+=q[0];cys+=q[1];});cxs/=Math.max(1,pts.length);cys/=Math.max(1,pts.length);
    var prim=null,pd=1e18;GEO.labels.forEach(function(r){var q=proj(r.lat,r.lng),dd=Math.pow(q[0]-cxs,2)+Math.pow(q[1]-cys,2);if(dd<pd){pd=dd;prim=r;}});
    GEO.labels.forEach(function(r){var pp=proj(r.lat,r.lng);if(pp[0]<vx+30||pp[0]>vx+vw-30||pp[1]<vy+30||pp[1]>vy+vh-30)return;var hw=(String(r[L]||r.en).length*4.2+6)*k,hh=8*k;
      var hit=function(x,y){return busy.some(function(b){return x+hw>b[0]&&x-hw<b[1]&&y+hh>b[2]&&y-hh<b[3];});};
      if(hit(pp[0],pp[1])){
        /* the country the journey is in must always be named: slide its name to the nearest free spot */
        if(r!==prim)return;var ok=false,ds=[[0,-1],[0,1],[-1,0],[1,0],[-1,-1],[1,-1],[-1,1],[1,1]];
        for(var m=1;m<=10&&!ok;m++)for(var q=0;q<ds.length&&!ok;q++){var nx=pp[0]+ds[q][0]*m*30*k,ny=pp[1]+ds[q][1]*m*24*k;if(nx<vx+hw+14||nx>vx+vw-hw-14||ny<vy+24||ny>vy+vh-24)continue;if(!hit(nx,ny)){pp=[nx,ny];ok=true;}}
        if(!ok)return;}
      svg+='<text class="map-country" x="'+pp[0]+'" y="'+pp[1]+'" text-anchor="middle"'+tsz(r===prim?(L==='ar'?20:17):(L==='ar'?13:11),2)+'>'+esc(r[L]||r.en)+'</text>';});
  }
  /* owner 01-01-2027: the route joins the icons that are SHOWN (an icon pushed aside keeps its line), so the track always visibly runs from stop to stop */
  stops.forEach(function(st,q){st.xy=[pts[q][0]+offs[q][0],pts[q][1]+offs[q][1]-(st.icon==='flag'?6*k:LH*.35)];});
  for(var i=0;i<S.length-1;i++){var d0=segPath(stops[stopG[i]],stops[stopG[i+1]]);svg+='<path class="j-route-base" style="stroke-width:'+(4.5*k).toFixed(1)+'px" d="'+d0+'"/><path class="j-route-dash" style="stroke-width:'+(1.4*k).toFixed(1)+'px;stroke-dasharray:'+(1*k).toFixed(1)+' '+(7*k).toFixed(1)+'" d="'+d0+'"/>';}
  for(var j=0;j<S.length-1;j++){var d=segPath(stops[stopG[j]],stops[stopG[j+1]]);svg+='<path class="j-seg-shadow" data-seg="'+j+'" d="'+d+'" transform="translate(0 3.5)"/><path class="j-seg" style="stroke-width:'+(3*k).toFixed(1)+'px" data-seg="'+j+'" d="'+d+'"/><path class="j-seg-flow" style="stroke-width:'+(1.2*k).toFixed(1)+'px;stroke-dasharray:'+(2*k).toFixed(1)+' '+(11*k).toFixed(1)+'" data-seg="'+j+'" d="'+d+'"/>';}
  var pinsOf=function(s,px,py,dirn){var o='';s.idx.forEach(function(kx,n){var x=px+n*dirn*27*k;o+='<g class="pinw" data-s="'+kx+'"><circle class="j-pulse" cx="'+x+'" cy="'+py+'" r="'+(12*k).toFixed(1)+'"/><circle class="pin" style="stroke-width:'+(1.5*k).toFixed(1)+'px" cx="'+x+'" cy="'+py+'" r="'+(12*k).toFixed(1)+'"/><text class="num"'+tsz(14)+' x="'+x+'" y="'+(py+.5*k)+'">'+(kx+1)+'</text></g>';});return o;};
  stops.forEach(function(s,i){
    var p=pts[i],o=offs[i],ix=p[0]+o[0],iy=p[1]+o[1],fl=s.icon==='flag',nm=s.idx.map(function(k){return k+1;}).join(', ');
    if(Math.abs(o[0])+Math.abs(o[1])>8)svg+='<path d="M'+p[0]+' '+p[1]+' L'+ix+' '+(iy+(fl?0:12))+'" stroke="#7a1f2b" stroke-width="'+(1.4*k).toFixed(1)+'" stroke-dasharray="'+(3*k)+' '+(3*k)+'" fill="none" opacity=".85"/>';
    if(!fl)svg+='<circle cx="'+p[0]+'" cy="'+p[1]+'" r="'+(4.5*k).toFixed(1)+'" fill="#7a1f2b" stroke="#fdf6df" stroke-width="'+(1.5*k).toFixed(1)+'"/>';
    if(fl){
      var dir=ix>VW-120*k?-1:1;
      svg+='<g class="j-stop flagstop" data-i="'+i+'" tabindex="0" role="button" aria-label="'+nm+'. '+esc(s.name)+'">'
        +'<circle class="hit" cx="'+ix+'" cy="'+(iy-13*k)+'" r="'+(24*k)+'"/>'
        +'<g transform="translate('+ix+' '+iy+') scale('+(.85*k).toFixed(3)+')"><g class="mark flag">'+flagIcon(s.idx[0]+1,dir)+'</g></g>'
        +'<circle class="j-pulse" cx="'+ix+'" cy="'+(iy-16*k)+'" r="'+(10*k)+'"/>'
        +(s.idx.length>1?'<text class="multi" x="'+(ix+(dir>0?22:-22)*k)+'" y="'+(iy-24*k)+'"'+tsz(12,3)+' text-anchor="'+(dir>0?'start':'end')+'">'+esc(nm)+'</text>':'')
        +'<text class="city"'+tsz(cpx,3.5)+' x="'+ix+'" y="'+(iy+17*k)+'" text-anchor="middle">'+esc(s.name)+'</text></g>';
    }else{
      var dirn=ix>VW-160*k?-1:1,px=ix+dirn*(LH*.36+16*k),py=iy-2*k;
      svg+='<g class="j-stop lmk" data-i="'+i+'" tabindex="0" role="button" aria-label="'+nm+'. '+esc(s.name)+'">'
        +'<circle class="hit" cx="'+ix+'" cy="'+(iy-LH/2)+'" r="'+(LH*.62)+'"/><ellipse cx="'+ix+'" cy="'+(iy+11)+'" rx="'+(LH*.46)+'" ry="'+(4*k)+'" fill="rgba(70,45,10,.30)"/>'
        +'<g transform="translate('+ix+' '+iy+')"><g class="mark mosque">'+lmImg(s.icon,LH)+'</g></g>'
        +pinsOf(s,px,py,dirn)
        +'<text class="city"'+tsz(cpx,3.5)+' x="'+ix+'" y="'+(iy+12+17*k)+'" text-anchor="middle">'+esc(s.name)+'</text></g>';
    }
  });
  svg+='<g class="j-traveler" id="sfTraveler"><g transform="scale('+(.85*k).toFixed(3)+')"><circle class="halo" r="15"/><circle r="9.5" fill="url(#orbGrad)" stroke="#7c5a14" stroke-width="1.4"/><path d="M3.6 -4.6 a5 5 0 1 0 0 9.2 a4 4 0 1 1 0 -9.2Z" fill="#7a1f2b"/></g></g>';
  svg+='<rect x="'+(vx+6*k)+'" y="'+(vy+6*k)+'" width="'+(vw-12*k)+'" height="'+(vh-12*k)+'" rx="'+(8*k)+'" fill="none" stroke="#c9a227" stroke-width="'+(2*k)+'" pointer-events="none"/><rect x="'+(vx+11*k)+'" y="'+(vy+11*k)+'" width="'+(vw-22*k)+'" height="'+(vh-22*k)+'" rx="'+(6*k)+'" fill="none" stroke="#c9a227" stroke-width="'+(.8*k)+'" opacity=".75" pointer-events="none"/>';
  [[vx+6*k,vy+6*k],[vx+vw-6*k,vy+6*k],[vx+6*k,vy+vh-6*k],[vx+vw-6*k,vy+vh-6*k]].forEach(function(c){svg+='<path fill="#c9a227" d="M'+c[0]+' '+(c[1]-6*k)+' L'+(c[0]+6*k)+' '+c[1]+' L'+c[0]+' '+(c[1]+6*k)+' L'+(c[0]-6*k)+' '+c[1]+' Z"/>';});
  svg+='</svg>';
  var host=document.createElement('div');host.className='sfmap';host.innerHTML=svg;
  var zoomW=zz>1.02?Math.round(zz*100):0;
  host.dir='ltr';host.style.overflowX='auto';host.style.webkitOverflowScrolling='touch';
  var sv=host.querySelector('svg'),zf=1,baseW=zoomW||100;sv.style.maxWidth='none';sv.style.display='block';
  function applyZ(){sv.style.width=(baseW*zf)+'%';}applyZ();
  var wrap=document.createElement('div');wrap.className='sfmapw';wrap.style.position='relative';
  var zc=document.createElement('div');zc.className='sf-zoom';zc.setAttribute('dir','ltr');
  [['+',1.4,'zoom in'],['\u2212',1/1.4,'zoom out'],['\u21BA',0,'reset']].forEach(function(b){var bt=document.createElement('button');bt.type='button';bt.textContent=b[0];bt.setAttribute('aria-label',b[2]);
    bt.addEventListener('click',function(){var cx=(host.scrollLeft+host.clientWidth/2)/host.scrollWidth;zf=b[1]?Math.min(3,Math.max(1,zf*b[1])):1;applyZ();host.scrollLeft=cx*host.scrollWidth-host.clientWidth/2;});zc.appendChild(bt);});
  wrap.appendChild(host);wrap.appendChild(zc);
  var tr=null,anim=null,pos=null;
  function move(x,y,prog){
    if(!tr)return;var red=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(!pos||red){pos=[x,y];tr.setAttribute('transform','translate('+x+' '+y+')');if(prog)prog(1);return;}
    var from=pos.slice(),start=null;if(anim)cancelAnimationFrame(anim);
    function step(ts){if(!start)start=ts;var k=Math.min(1,(ts-start)/2600),e=1-Math.pow(1-k,3);tr.setAttribute('transform','translate('+(from[0]+(x-from[0])*e)+' '+(from[1]+(y-from[1])*e-Math.sin(e*Math.PI)*26*k)+')');if(prog)prog(e);if(k<1)anim=requestAnimationFrame(step);else pos=[x,y];}
    anim=requestAnimationFrame(step);
  }
  tr=host.querySelector('#sfTraveler');
  var els=host.querySelectorAll('.j-stop'),curI=0;
  return {el:wrap,icon:function(i){return mosqueSvg(stops[stopG[i]].icon,i+1);},
    onPick:function(f){for(var a=0;a<els.length;a++)(function(a){var pick=function(){var ix=stops[a].idx,nx=ix.filter(function(k){return k>curI;});f(ix.indexOf(curI)>=0&&nx.length?nx[0]:ix[0]);};els[a].addEventListener('click',pick);els[a].addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick();}});})(a);},
    set:function(i){var prevI=curI;curI=i;var g=stopG[i];var red0=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches,drawJ=(i===prevI+1&&!red0&&pos)?i-1:-1,drawEls=[];for(var a=0;a<els.length;a++){els[a].classList.toggle('active',a===g);els[a].classList.toggle('visited',stops[a].idx[0]<i);}
      var pw=host.querySelectorAll('.pinw');for(var c=0;c<pw.length;c++){var k=parseInt(pw[c].getAttribute('data-s'),10);pw[c].classList.toggle('cur',k===i);pw[c].classList.toggle('v',k<i);}
      var sg=host.querySelectorAll('[data-seg]');for(var b=0;b<sg.length;b++){var sj=parseInt(sg[b].getAttribute('data-seg'),10),isD=sj===drawJ&&sg[b].getTotalLength;
        if(isD&&!sg[b].classList.contains('j-seg-flow')){var ln=sg[b].getTotalLength();sg[b].classList.remove('done');sg[b].style.transition='none';sg[b].style.opacity='1';sg[b].style.strokeDasharray=ln+' '+ln;sg[b].style.strokeDashoffset=ln;drawEls.push([sg[b],ln]);}
        else if(isD){sg[b].classList.remove('done');}
        else{sg[b].style.transition='';sg[b].style.opacity='';sg[b].style.strokeDashoffset='';if(sg[b].classList.contains('j-seg')||sg[b].classList.contains('j-seg-shadow'))sg[b].style.strokeDasharray='';sg[b].classList.toggle('done',sj<i);}}
      var tx=pts[g][0]+offs[g][0];move(tx,pts[g][1]+offs[g][1]-(stops[g].icon==='flag'?26*k:LH+4*k),drawEls.length?function(e){drawEls.forEach(function(d){d[0].style.strokeDashoffset=(d[1]*(1-e)).toFixed(1);});if(e>=1){var all=host.querySelectorAll('[data-seg="'+drawJ+'"]');for(var z=0;z<all.length;z++){var q=all[z];q.style.transition='';q.style.opacity='';q.style.strokeDashoffset='';if(!q.classList.contains('j-seg-flow'))q.style.strokeDasharray='';q.classList.add('done');}}}:null);
      if(host.scrollWidth>host.clientWidth+4){var sw=host.scrollWidth,tgt=(tx-vx)/vw*sw-host.clientWidth/2;try{host.scrollTo({left:Math.max(0,tgt),behavior:'smooth'});}catch(e){host.scrollLeft=Math.max(0,tgt);}}}};
}
window.SAFARMAP={build:build,iconFor:iconFor,setGeo:function(g){GEO=g;}};
})();
