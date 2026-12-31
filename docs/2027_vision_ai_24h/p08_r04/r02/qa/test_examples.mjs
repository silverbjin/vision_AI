import fs from 'node:fs';import vm from 'node:vm';import assert from 'node:assert/strict';
const r=new URL('../',import.meta.url);
const html=fs.readFileSync(new URL('student/simulations/Vision_AI_Interactive_Lab_KO_R02.html',r),'utf8');
const scripts=[...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);new vm.Script(scripts.join('\n')); // Parse entire UI, not just model.
const context=vm.createContext({});vm.runInContext(html.match(/<script id="model">([\s\S]*?)<\/script>/)[1],context);
const cases=JSON.parse(fs.readFileSync(new URL('cases.json',r),'utf8'));
assert.ok(!/<script[^>]+src=|<link[^>]+href=|https?:\/\//i.test(html),'external dependency');
console.log(JSON.stringify(cases.map(c=>({period:c.period,base:context.simulate(c.sim,c.params),change:context.simulate(c.sim,{...c.params,...c.change})}))));
