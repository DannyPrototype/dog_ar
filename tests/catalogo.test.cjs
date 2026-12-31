const test=require("node:test"),assert=require("node:assert/strict"),{fit,filter}=require("../catalogo.js");
const p={name:"Prenda de prueba",category:"ropa",phase:5,approval:"approved",size_chart:[{label:"M",ranges_cm:{neck:[25,30],chest:[40,45]}}]};
test("compatibilidad usa medidas, no raza",()=>{assert.equal(fit(p,{neck:28,chest:42,breed:"otra"}).status,"match");assert.equal(fit(p,{neck:28,chest:50}).status,"no_match");assert.equal(fit(p,{neck:28}).status,"unknown");assert.equal(fit({},{}).status,"unknown")});
test("excluye productos no aprobados",()=>{assert.equal(filter([p,{...p,phase:2}],{category:"ropa"}).length,1);assert.equal(filter([p],{onlyFit:true,profile:{neck:28,chest:50}}).length,0)});
