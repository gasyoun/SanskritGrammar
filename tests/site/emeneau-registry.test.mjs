import {readFileSync} from 'node:fs';
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {prepareAttempt, assess, matches, normalize, boot} from '../../static/emeneau/app.mjs';

const data=JSON.parse(readFileSync(new URL('../../static/emeneau/registry.json',import.meta.url),'utf8'));
const practice=id=>data.practice.find(x=>x.id===id);
test('complete public projection and exact search filters',()=>{
  assert.deepEqual(data.counts,{groups:536,crosswalk_groups:57,mapped_groups:54,rules:71,findings:38,cards:7,supplemental:10,practice:97});
  for(const n of ['groups','rules','findings','cards','practice'])assert.equal(data[n].length,data.counts[n]);
  assert.equal(normalize('jñāneśa'),'jnanesa');
  const groups=data.groups.filter(x=>matches(x,'groups',{query:'jnanesa',exercise:'11',rule:'43'}));
  assert.deepEqual(groups.map(x=>x.group_id),['208']);
  assert.deepEqual(groups[0].drill_ids,['ESD-0096']);
  assert.equal(data.groups.filter(x=>!x.mapping_known).length,479);
  assert.equal(data.groups.filter(x=>!x.mapping_known&&matches(x,'groups',{rule:'43'})).length,0);
  assert.deepEqual(data.practice.filter(x=>matches(x,'practice',{query:'ESD-0096',exercise:'11',rule:'43'})).map(x=>x.id),['ESD-0096']);
  const rule=data.rules.filter(x=>matches(x,'rules',{rule:'42'}));
  assert.equal(rule.length,1);
  assert.equal(rule[0].concordance.status,'CITATION_CONFLICT');
  assert.deepEqual(rule[0].concordance.panini,['6.1.88']);
});
test('all learner attempts: every permutation and free-of-position grading',()=>{
  let permutations=0,comparisons=0;
  for(const item of data.practice){
    const expected=JSON.stringify(item.choices);
    const orders=new Set(),positions=new Set();
    for(let a=0;a<4;a++)for(let b=0;b<3;b++)for(let c=0;c<2;c++){
      const values=[(a+.5)/4,(b+.5)/3,(c+.5)/2];
      const attempt=prepareAttempt(item,()=>values.shift());
      assert.deepEqual([...attempt.options].sort(),[...item.choices].sort());
      orders.add(JSON.stringify(attempt.options));positions.add(attempt.options.indexOf(item.answer));
      for(const choice of attempt.options){
        const result=assess(attempt,choice);
        if(item.grade_status==='REVIEW_REQUIRED'){assert.equal(result.kind,'review');assert.equal(result.counted,false);}
        else if(item.grade_status==='PUNCTUATION'){assert.equal(result.kind,'punctuation');assert.equal(result.counted,false);}
        else if(choice===item.answer){assert.equal(result.kind,'correct');assert.equal(result.right,true);assert.equal(result.counted,true);}
        else if(item.errors[choice].kind==='notation-only'){assert.equal(result.kind,'notation');assert.equal(result.counted,false);}
        else {assert.equal(result.kind,'wrong');assert.equal(result.right,false);assert.equal(result.counted,true);}
        comparisons++;
      }
      permutations++;
      assert.equal(JSON.stringify(item.choices),expected);
      assert.throws(()=>assess(attempt,'not offered'));
    }
    assert.equal(orders.size,24);
    assert.equal(positions.size,4);
  }
  assert.equal(permutations,2328);assert.equal(comparisons,9312);
});
test('diagnostic first difference and grading exclusions',()=>{
  const choose=(id,choice)=>assess(prepareAttempt(practice(id),()=>.5),choice);
  assert.match(choose('ESD-0096','jñānīśa').detail.first_error,/guṇa e/);
  assert.equal(choose('ESD-0096','jñāneśa').kind,'correct');
  assert.equal(choose('ESD-0078','itas-tatas').kind,'notation');
  assert.equal(choose('ESD-0067',practice('ESD-0067').answer).kind,'punctuation');
  assert.equal(choose('ESD-0093',practice('ESD-0093').answer).kind,'review');
  assert.throws(()=>prepareAttempt({answer:'a',choices:['a','b','b','d']}));
  assert.throws(()=>prepareAttempt(practice('ESD-0096'),()=>1));
});

/* Exercise the actual boot/renderQuiz listeners without adding a browser dependency.
 * This is a DOM contract double, not CSS, browser navigation or focus acceptance. */
class ElementDouble {
  constructor(tag='div'){
    this.tagName=tag;this.children=[];this.dataset={};this.attributes=new Map();
    this.listeners=new Map();this.disabled=false;this.hidden=false;
    this.className='';this.textContent='';this.value='';
  }
  get firstChild(){return this.children[0];}
  append(...nodes){this.children.push(...nodes);}
  replaceChildren(...nodes){this.children=[...nodes];this.textContent='';}
  setAttribute(name,value){this.attributes.set(name,value);}
  removeAttribute(name){this.attributes.delete(name);}
  addEventListener(name,listener){this.listeners.set(name,listener);}
  dispatch(name,target=this){this.listeners.get(name)?.({target});}
  click(){if(!this.disabled)this.dispatch('click');}
  focus(){}
  scrollIntoView(){}
  closest(selector){
    return selector==='button[data-view]'&&this.tagName==='button'&&this.dataset.view?this:null;
  }
  descendants(){return this.children.flatMap(c=>[c,...c.descendants()]);}
  querySelectorAll(selector){
    return this.descendants().filter(e=>selector==='button'
      ?e.tagName==='button':selector.startsWith('.')&&e.className.split(' ').includes(selector.slice(1)));
  }
  querySelector(selector){return this.querySelectorAll(selector)[0]||null;}
}

async function withPractice(run){
  const ids=['exercise','rule','summary','tabs','query','clear','quiz','coverage',
    'resultsTitle','count','results','prev','nextPage','page'];
  const elements=new Map(ids.map(id=>[id,new ElementDouble()]));
  for(const view of ['groups','rules','findings','cards','practice']){
    const button=new ElementDouble('button');
    button.dataset.view=view;elements.get('tabs').append(button);
  }
  const saved={document:globalThis.document,Option:globalThis.Option,
    fetch:globalThis.fetch,location:globalThis.location};
  const present=Object.keys(saved).filter(key=>Object.hasOwn(globalThis,key));
  const $$=id=>elements.get(id);
  const button=(box,label)=>{
    const hits=$$(box).querySelectorAll('button').filter(b=>b.textContent===label);
    assert.equal(hits.length,1,`expected one ${label}`);return hits[0];
  };
  const query=value=>{$$('query').value=value;$$('query').dispatch('input');};
  const next=()=>button('quiz','Следующее задание →');
  const heading=()=>$$('quiz').children.find(c=>c.tagName==='h2')?.textContent;
  const score=()=>$$('quiz').children.find(c=>c.className==='meta')?.textContent;
  const answer=id=>button('quiz',practice(id).answer).click();
  try{
    globalThis.document={getElementById:$$,createElement:tag=>new ElementDouble(tag)};
    globalThis.Option=class extends ElementDouble {
      constructor(label,value){super('option');this.textContent=label;this.value=value;}
    };
    globalThis.fetch=async url=>{
      assert.equal(url,'./registry.json');
      return {ok:true,json:async()=>data};
    };
    globalThis.location={href:'https://example.invalid/SanskritGrammar/emeneau/index.html',
      origin:'https://example.invalid'};
    await boot();
    query('jnanesa');
    assert.equal($$('count').textContent,'1 результатов');
    button('results','Тренажёр ESD-0096').click();
    assert.equal(heading(),'Разберите стык · ESD-0096');
    assert.equal(next().disabled,true,'cannot advance an unanswered item');
    answer('ESD-0096');
    assert.equal(score(),'Баллы сандхи: 1/1; без балла: 0');
    await run({$$,button,query,next,heading,score,answer});
  }finally{
    for(const key of Object.keys(saved)){
      if(present.includes(key))globalThis[key]=saved[key];else delete globalThis[key];
    }
  }
}

test('Next cannot escape an empty filter; repeat stays explicit',async()=>{
  await withPractice(({ $$,button,query,next,heading,score })=>{
    query('zz-no-matches-999');
    assert.equal($$('count').textContent,'0 результатов');
    assert.equal(next().disabled,true,'empty filter must disable Next');
    next().click();
    assert.equal(heading(),'Разберите стык · ESD-0096');
    assert.equal(score(),'Баллы сандхи: 1/1; без балла: 0');
    button('quiz','Повторить с перемешиванием').click();
    assert.equal(heading(),'Разберите стык · ESD-0096');
    assert.equal(score(),'Баллы сандхи: 1/1; без балла: 0');
  });
});

test('Next cannot silently replay the only matching current item',async()=>{
  await withPractice(({ $$,query,next,heading,score })=>{
    query('ESD-0096');
    assert.equal($$('count').textContent,'1 результатов');
    assert.equal(next().disabled,true,'the only current match is not a next item');
    next().click();
    assert.equal(heading(),'Разберите стык · ESD-0096');
    assert.equal(score(),'Баллы сандхи: 1/1; без балла: 0');
  });
});

test('Next advances within multiple results and to a different sole match',async()=>{
  await withPractice(({ $$,query,next,heading,score,answer })=>{
    query('ESD-009');
    const pool=data.practice.filter(item=>matches(item,'practice',{query:'ESD-009'}));
    assert.ok(pool.length>1);
    assert.equal($$('count').textContent,`${pool.length} результатов`);
    assert.equal(next().disabled,false);
    next().click();
    assert.equal(heading(),'Разберите стык · ESD-0097');
    assert.equal($$('query').value,'ESD-009','preserve filter');
    assert.equal(score(),'Баллы сандхи: 1/1; без балла: 0');
    assert.equal(next().disabled,true);
    answer('ESD-0097');
    query('ESD-0098');
    assert.equal($$('count').textContent,'1 результатов');
    assert.equal(next().disabled,false,'different sole result may be advanced to');
    next().click();
    assert.equal(heading(),'Разберите стык · ESD-0098');
    assert.equal($$('query').value,'ESD-0098');
    assert.equal(score(),'Баллы сандхи: 2/2; без балла: 0');
    assert.equal(next().disabled,true);
  });
});
