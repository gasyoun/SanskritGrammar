import {readFileSync} from 'node:fs';
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {prepareAttempt, assess, matches, normalize} from '../../static/emeneau/app.mjs';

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
