const TITLES={groups:"Упражнения",rules:"Правила",findings:"Замечания",cards:"Учебные карточки",practice:"Тренажёр"};
export const normalize = value => String(value ?? "").normalize("NFD").replace(/\p{M}/gu,"").toLocaleLowerCase().trim();
export function prepareAttempt(item, random=Math.random) {
  if (!item || typeof item.answer!=="string" || !Array.isArray(item.choices) ||
      item.choices.length!==4 || new Set(item.choices).size!==4 || !item.choices.includes(item.answer)) {
    throw new Error("Invalid learner choices");
  }
  const options=[...item.choices];
  for(let i=options.length-1;i>0;i--){
    const u=random();if(!Number.isFinite(u)||u<0||u>=1)throw new Error("Invalid shuffle RNG");
    const j=Math.floor(u*(i+1));[options[i],options[j]]=[options[j],options[i]];
  }
  return Object.freeze({item,options:Object.freeze(options)});
}
export function assess(attempt,choice) {
  if(!attempt.options.includes(choice))throw new Error("Choice was not offered");
  const item=attempt.item,right=choice===item.answer,detail=right?null:item.errors[choice];
  if(item.grade_status==="REVIEW_REQUIRED")return {kind:"review",counted:false,right:false,detail};
  if(item.grade_status==="PUNCTUATION")return {kind:"punctuation",counted:false,right,detail};
  if(right)return {kind:"correct",counted:true,right:true,detail:null};
  if(!detail)throw new Error("Missing feedback for offered option");
  if(detail.kind==="notation-only")return {kind:"notation",counted:false,right:false,detail};
  return {kind:"wrong",counted:true,right:false,detail};
}
const flatten=value=>Array.isArray(value)?value.map(flatten).join(" "):typeof value==="object"&&value!==null?Object.values(value).map(flatten).join(" "):String(value??"");
export function matches(item,view,{query="",exercise="",rule=""}={}) {
  if(exercise&&(view==="groups"||view==="practice")&&String(item.exercise)!==String(exercise))return false;
  if(rule) {
    let rules=[];
    if(view==="groups")rules=item.rule_mentions.map(String);
    else if(view==="practice")rules=(item.rule.match(/\d+/g)||[]);
    else if(view==="rules")rules=[String(item.rule)];
    if(["groups","practice","rules"].includes(view)&&!rules.includes(String(rule)))return false;
  }
  const tokens=normalize(query).split(/\s+/).filter(Boolean);
  let text=flatten(item);
  if(view==="groups")text+=" "+item.rule_mentions.map(n=>"E"+n+" §"+n).join(" ");
  if(view==="rules")text+=" E"+item.rule+" §"+item.rule;
  // In the practice list, do not reveal the answer in the displayed card.
  return tokens.every(t=>normalize(text).includes(t));
}
const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;};
const btn=(label,callback,cls="")=>{const n=el("button",cls,label);n.type="button";n.addEventListener("click",callback);return n;};
const p=(text,cls="")=>el("p",cls,text);
const append=(node,...children)=>{node.append(...children);return node;};
const link=(label,url)=>{
  const a=el("a","",label);
  try{const u=new URL(url,location.href);if(u.protocol!=="https:"&&u.origin!==location.origin)throw new Error("invalid link");a.href=u.href;a.target="_blank";a.rel="noopener noreferrer";}catch{a.removeAttribute("href");}
  return a;
};
function references(item,rules){
  const box=el("div","links");
  if(item.references)for(const ref of item.references){
    ref.whitney.forEach((u,i)=>box.append(link("Уитни §"+u.split("#").at(-1),u)));
    const known=rules.find(r=>Number(r.rule)===ref.rule)?.concordance.panini||[];
    ref.panini.forEach((u,i)=>box.append(link("Панини "+(known[i]||"E"+ref.rule),u)));
  }
  return box;
}
export async function boot(){
  const $=id=>document.getElementById(id);
  const data=await fetch("./registry.json",{cache:"no-store"}).then(r=>{if(!r.ok)throw new Error("Registry HTTP "+r.status);return r.json();});
  if(data.schema!==1)throw new Error("Unsupported registry schema");
  const state={view:"groups",query:"",exercise:"",rule:"",page:0,attempt:null,selected:null,outcome:null,score:{right:0,checked:0,ungraded:0}};
  const pageSize=24;
  for(let i=1;i<=29;i++)$("exercise").append(new Option("№"+i,String(i)));
  for(let i=1;i<=71;i++)$("rule").append(new Option("§"+i,String(i)));
  for(const [label,n] of [["групп",data.counts.groups],["правил",data.counts.rules],["замечаний",data.counts.findings],["заданий тренажёра",data.counts.practice]])$("summary").append(el("span","badge",n+" "+label));
  $("summary").firstChild?.nodeType===3&&$("summary").firstChild.remove();
  function filterItems(){
    const view=state.view;
    const rows=view==="cards"?[...data.cards.map(x=>({...x,type:"original"})),...data.rules.filter(x=>x.supplemental).map(x=>({...x.supplemental,id:"E"+x.rule,type:"supplemental"}))]:data[view];
    return rows.filter(x=>matches(x,view,state));
  }
  function switchView(view){
    state.view=view;state.page=0;
    if(!["groups","practice"].includes(view)){state.exercise="";$("exercise").value="";}
    if(!["groups","practice","rules"].includes(view)){state.rule="";$("rule").value="";}
    if(view==="practice"&&!state.attempt){const item=filterItems()[0];if(item)start(item);}
    render();
  }
  function start(item){
    state.attempt=prepareAttempt(item);state.selected=null;state.outcome=null;
  }
  function openDrill(id){
    const item=data.practice.find(x=>x.id===id);if(!item)return;
    state.view="practice";state.page=0;
    if(!matches(item,"practice",state)){
      state.query="";state.exercise="";state.rule="";
      $("query").value="";$("exercise").value="";$("rule").value="";
    }
    start(item);render();$("quiz").scrollIntoView({block:"start",behavior:"smooth"});
  }
  function groupCard(g){
    const card=el("article","card");
    append(card,el("h3","",`Упражнение ${g.exercise} · ${g.ru_items}`),p(`Группа ${g.group_id} · с. ${g.ru_page}; изд. 1968 с. ${g.page_1968}`,"meta"),p(g.prompt,"form"),p(g.ru_key,"answer"));
    if(g.mapping_known){
      append(card,p(g.rules_note?"Правила, упомянутые в карте: "+g.rules_note:"Правила не уточнены.","meta"));
      if(g.mapping_note)append(card,p(g.mapping_note,"meta"));
    }else append(card,p("Правила группы вне проверенного crosswalk: неизвестно.","meta"));
    if(g.drill_ids.length){
      const actions=el("div","actions");g.drill_ids.forEach(id=>actions.append(btn("Тренажёр "+id,()=>openDrill(id))));card.append(actions);
    }else if(g.mapping_known)append(card,p("Нет автоматического задания по этой группе.","warn"));
    return card;
  }
  function ruleCard(r){
    const card=el("article","card");
    append(card,el("h3","","Правило §"+r.rule),p("с. "+r.ru_page+" · "+r.role,"meta"),p(r.analysis),p("Первый пример: "+r.first_example,"meta"));
    if(r.supplemental)append(card,p("Дополнительная карточка: "+r.supplemental.question),p(r.supplemental.answer,"answer"));
    const c=r.concordance;append(card,p("Указатель: "+c.status,"meta"),p(c.scope));
    const links=el("div","links");
    c.whitney_urls.forEach(u=>links.append(link("Уитни §"+u.split("#").at(-1),u)));
    c.panini_urls.forEach((u,i)=>links.append(link("Панини "+c.panini[i],u)));
    card.append(links,btn("Найти связанные группы",()=>{state.query="";$("query").value="";state.rule=r.rule;$("rule").value=r.rule;switchView("groups");}));
    return card;
  }
  function findingCard(r){
    return append(el("article","card"),el("h3","",r.id+" · "+r.kind),p(r.priority+" · "+r.location,"meta"),p(r.observation),p(r.action,"answer"),p(r.evidence,"meta"));
  }
  function lessonCard(r){
    return append(el("article","card"),el("h3","",r.id),p(r.reference||r.status,"meta"),p(r.prompt||r.question),p(r.feedback||r.answer,"answer"),p(r.origin||r.note,"meta"));
  }
  function practiceCard(r){
    return append(el("article","card"),el("h3","",r.id+" · "+r.rule),p("Упр. "+r.exercise+" · "+r.ru_items,"meta"),p(r.question,"form"),btn("Начать",()=>openDrill(r.id),"primary"));
  }
  function renderQuiz(){
    const box=$("quiz");box.replaceChildren();box.hidden=state.view!=="practice"||!state.attempt;
    if(box.hidden)return;
    const a=state.attempt,item=a.item;const checked=state.selected!==null;
    append(box,el("h2","","Разберите стык · "+item.id),p(`Баллы сандхи: ${state.score.right}/${state.score.checked}; без балла: ${state.score.ungraded}`,"meta"),p(item.question,"form"));
    if(item.grade_status!=="SANDHI")append(box,p(item.grade_status==="PUNCTUATION"?"Контроль пунктуации, вне балла сандхи.":"Источники расходятся: разбор без автоматической оценки.","warn"));
    if(!matches(item,"practice",state))append(box,p("Текущее задание сохранено, но не входит в новый фильтр. Выберите другое в результатах.","meta"));
    const options=el("div","options");
    for(const option of a.options){
      let cls="";
      if(checked){
        const k=state.outcome.kind;
        if(k==="review")cls=option===state.selected?"neutral":"";
        else if(option===item.answer)cls="correct";
        else if(option===state.selected)cls=(k==="notation"||k==="punctuation"?"neutral":"wrong");
      }
      const b=btn(option,()=>{
        if(state.selected!==null)return;
        state.selected=option;state.outcome=assess(a,option);
        if(state.outcome.counted){state.score.checked++;if(state.outcome.right)state.score.right++;}
        else state.score.ungraded++;
        renderQuiz();
        box.querySelector(".feedback")?.focus();
      },cls);
      b.disabled=checked;b.dataset.option="";options.append(b);
    }
    box.append(options);
    if(checked){
      const o=state.outcome;const labels={correct:"Верно",wrong:"Не совпадает с ключом",notation:"Различие записи, без штрафа сандхи",review:"Источник требует проверки, без балла",punctuation:"Контроль пунктуации, без балла сандхи"};
      const fb=el("div","feedback");fb.setAttribute("role","status");fb.tabIndex=-1;
      append(fb,el("strong","",labels[o.kind]),p("Ключ: "+item.answer,"answer"));
      if(o.detail)append(fb,p("Первое диагностируемое различие: "+o.detail.first_error));
      const ol=el("ol","");item.steps.forEach(s=>ol.append(el("li","",s)));fb.append(ol,p(item.context,"meta"),references(item,data.rules));box.append(fb);
    }
    const actions=el("div","actions");
    const pool=filterItems();
    const idx=pool.findIndex(x=>x.id===item.id);
    const nextItem=pool.length ? pool[(idx+1)%pool.length] : null;
    const canAdvance=Boolean(nextItem && nextItem.id!==item.id);
    const next=btn("Следующее задание →",()=>{
      if(!canAdvance)return;
      start(nextItem);renderQuiz();
    },"primary");next.disabled=!checked||!canAdvance;
    append(actions,next,btn("Повторить с перемешиванием",()=>{start(item);renderQuiz();}),btn("Обнулить счёт",()=>{state.score={right:0,checked:0,ungraded:0};start(item);renderQuiz();}));
    box.append(actions);
  }
  function render(){
    const rows=filterItems(),view=state.view;
    $("tabs").querySelectorAll("button").forEach(b=>{if(b.dataset.view===view)b.setAttribute("aria-current","page");else b.removeAttribute("aria-current");});
    $("exercise").disabled=!["groups","practice"].includes(view);$("rule").disabled=!["groups","practice","rules"].includes(view);
    $("coverage").textContent=view==="groups"?"Правила нанесены в crosswalk для "+data.counts.crosswalk_groups+" из "+data.counts.groups+" групп; это упоминания, не всегда применение. Отсутствие метки — неизвестно, а не отсутствие правила.":view==="practice"?"Порядок вариантов меняется при каждом новом показе. Пунктуация, спорная редакция и различие записи не штрафуют балл сандхи.":"Статус источника и редакционное предложение не считаются автоматически принятым правилом.";
    $("resultsTitle").textContent=TITLES[view];$("count").textContent=rows.length+" результатов";
    const max=Math.max(0,Math.ceil(rows.length/pageSize)-1);state.page=Math.max(0,Math.min(state.page,max));
    const list=$("results");list.replaceChildren();
    const renderer={groups:groupCard,rules:ruleCard,findings:findingCard,cards:lessonCard,practice:practiceCard}[view];
    for(const item of rows.slice(state.page*pageSize,(state.page+1)*pageSize))list.append(renderer(item));
    if(!rows.length)list.append(p("Нет результатов по выбранным условиям. Попробуйте изменить фильтр."));
    $("prev").disabled=state.page===0;$("nextPage").disabled=state.page>=max;$("page").textContent=String(state.page+1)+" / "+(max+1);
    renderQuiz();
  }
  $("tabs").addEventListener("click",e=>{const b=e.target.closest("button[data-view]");if(b)switchView(b.dataset.view);});
  $("query").addEventListener("input",e=>{state.query=e.target.value;state.page=0;render();});
  $("exercise").addEventListener("change",e=>{state.exercise=e.target.value;state.page=0;render();});
  $("rule").addEventListener("change",e=>{state.rule=e.target.value;state.page=0;render();});
  $("clear").addEventListener("click",()=>{state.query=state.exercise=state.rule="";$("query").value=$("exercise").value=$("rule").value="";state.page=0;render();});
  $("prev").addEventListener("click",()=>{state.page--;render();});$("nextPage").addEventListener("click",()=>{state.page++;render();});
  render();
}
if(typeof document!=="undefined"){
  boot().catch(error=>{document.getElementById("summary").textContent="Не удалось открыть реестр: "+error.message;document.getElementById("coverage").textContent="Сверьте сгенерированный registry.json и обновите страницу.";});
}
