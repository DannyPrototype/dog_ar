(function(root){
  "use strict";
  const valid = v => v!==null && v!==undefined && v!=="" && Number.isFinite(Number(v)) && Number(v)>0;
  function fit(product,profile){
    const tables=product.size_chart;
    if(!Array.isArray(tables)||!tables.length) return {status:"unknown",message:"Sin tabla de tallas verificada"};
    if(!profile) return {status:"unknown",message:"Completa las medidas"};
    let incomplete=false;
    const matches=tables.filter(t=>{
      const ranges=Object.entries(t.ranges_cm||{});
      if(!ranges.length) { incomplete=true; return false; }
      if(ranges.some(([k,r])=>!Array.isArray(r)||r.length!==2||!valid(r[0])||!valid(r[1])||Number(r[0])>Number(r[1]))) {incomplete=true;return false;}
      if(ranges.some(([k])=>!valid(profile[k]))) {incomplete=true;return false;}
      return ranges.every(([k,r])=>Number(profile[k])>=Number(r[0])&&Number(profile[k])<=Number(r[1]));
    });
    if(matches.length) return {status:"match",message:"Talla orientativa: "+matches.map(t=>t.label).join(" / ")};
    if(incomplete) return {status:"unknown",message:"Medidas o tabla incompletas"};
    return {status:"no_match",message:"Sin talla compatible en la tabla disponible"};
  }
  function filter(products,{category="all",query="",onlyFit=false,profile={}}={}){
    return products.filter(p=>(p.approval==="approved" && p.phase>=5) &&
      (category==="all"||p.category===category) &&
      (p.name||"").toLocaleLowerCase("es").includes(query.toLocaleLowerCase("es")) &&
      (!onlyFit||fit(p,profile).status==="match"));
  }
  const api={fit,filter}; if(typeof module!=="undefined")module.exports=api;else root.DogAR=api;
})(typeof window!=="undefined"?window:globalThis);
