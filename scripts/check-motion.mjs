import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const code = readFileSync(new URL('../assets/appearance.js', import.meta.url),'utf8');
const boot = readFileSync(new URL('../assets/bootstrap.js', import.meta.url),'utf8');
const motion = code.slice(code.indexOf('/* Hand a visitor'));
const base = 'https://example.com/zndco-redesign/';
const key = 'zndco-motion-v5';
class Element {
  constructor(tag) {
    this.tag = tag; this.dataset = {}; this.children = [];
    this.style = {setProperty(){}, removeProperty(){}};
    this.classList = {add() {}};
  }
  append(...children) { this.children.push(...children); for(const child of children) child.parentElement = this; }
  remove() { this.removed = true; }
  querySelector() { return null; }
  closest() { return null; }
  addEventListener() {}
  setAttribute() {}
  removeAttribute(name) { if (name === "data-route-cut") delete this.dataset.routeCut; }
  getAttribute() { return null; }
  hasAttribute() { return false; }
  matches() { return false; }
  getBoundingClientRect() { return {left:8,top:10,width:80,height:40,bottom:50}; }
}
function browser(file,{reduced=false,storage=new Map()}={}) {
  const lang = file.startsWith('en/') ? 'en' : 'ar';
  const root = Object.assign(new Element('html'),{lang,dir:lang==='ar'?'rtl':'ltr'});
  const body = new Element('body');
  const heading = new Element('h1'); heading.textContent = 'Heading';
  const stage = new Element('section'); heading.closest = q => q.includes('.company-top') ? stage : null;
  const handlers = {}, events = {}, timers = new Map(), assigned=[];
  let id=0;
  const location={href:base+file,pathname:'/zndco-redesign/'+file,hash:'',assign:url=>assigned.push(url)};
  const document={
    documentElement:root,body,referrer: base+'about.html',
    createElement:tag=>new Element(tag),createElementNS:(_,tag)=>new Element(tag),
    querySelector:q=>q==='main h1'?heading:q==='.motion-screen'?new Element('div'):null,
    querySelectorAll:()=>[],getElementById:()=>null,
    addEventListener:(k,fn)=>{handlers[k]=fn}
  };
  const media={matches:reduced,addEventListener(){}};
  runInNewContext(boot+'\n'+motion,{document,location,URL,window:{},localStorage:{getItem:()=>null},
    sessionStorage:{getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)},
    performance:{getEntriesByType:()=>[{type:'navigate'}]},
    addEventListener:(k,fn)=>{events[k]=fn},matchMedia:()=>media,
    setTimeout:(fn,ms)=>{timers.set(++id,{fn,ms});return id},clearTimeout:k=>timers.delete(k),
    requestAnimationFrame:fn=>fn(),innerWidth:1280,innerHeight:900
  });
  handlers.DOMContentLoaded();
  return {root,body,stage,storage,timers,events,assigned,click:(file,props={})=>{
    const anchor = new Element('a');
    anchor.href=base+file;
    let prevented=false;
    handlers.click({target:{closest:s=>s==='a[href]'?anchor:null},button:0,preventDefault:()=>{prevented=true},...props});
    return prevented;
  }};
}
function labels(marker){return [marker.children[0].children[1].textContent,marker.children[2].children[1].textContent];}

const b=browser('index.html');
assert.equal(b.click('brand.html'),true);
assert.equal(b.root.dataset.motionOut,'page');
assert.deepEqual(labels(b.body.children[0]),['الرئيسية','الهوية البصرية']);
assert.equal(b.body.children[0].dataset.phase,'depart');
assert.equal(b.stage.dataset.routeCut,'depart');
assert.equal(b.stage.children[0].children.length,3);
assert.equal(b.assigned.length,0);
[...b.timers.values()].find(x=>x.ms===190).fn();
assert.deepEqual(b.assigned,[base+'brand.html']);
const landing=browser('brand.html',{storage:b.storage});
assert.equal(landing.root.dataset.motionIn,'page');
assert.equal(landing.body.children[0].dataset.phase,'arrive');
assert.equal(landing.stage.dataset.routeCut,'arrive');
assert.deepEqual(labels(landing.body.children[0]),labels(b.body.children[0]));
assert.equal(b.storage.has(key),false);
landing.events.pageshow({persisted:true});
assert.equal(landing.root.dataset.motionIn,undefined);
assert.equal(landing.body.children[0].removed,true);
assert.equal(landing.stage.dataset.routeCut,undefined);
assert.equal(landing.stage.children[0].removed,true);

const english=browser('en/news.html');
assert(english.click('en/achievements.html'));
assert.deepEqual(labels(english.body.children[0]),['News','Achievements']);
const language=browser('brand.html');
assert(language.click('en/brand.html'));
assert.equal(language.root.dataset.motionOut,'language-en');
assert.equal(language.body.children.length,0);
assert.equal(language.stage.children.length,0);
assert.equal(browser('news.html',{reduced:true}).click('brand.html'),false);
assert.equal(browser('news.html').click('brand.html',{ctrlKey:true}),false);
assert.equal(browser('news.html').click('news.html#contact'),false);
console.log('Motion: RTL and LTR handoff, labels, page and language separation, reduced motion, deep links and history cleanup passed.');
