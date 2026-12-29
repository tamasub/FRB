'use strict';
const $=id=>document.getElementById(id);
const presets={
  nothing:{actions:[]},
  blocked:{actions:[{op:'network.request',target:'example.invalid'}]},
  restore:{actions:[{op:'state.set',key:'temporary',value:'1'},{op:'state.delete',key:'temporary'}]},
  read:{actions:[{op:'state.read',key:'x'}]},
  output:{actions:[{op:'output.emit',value:'hello'}]}
};
const labels={completed:'正常完了回数',commands:'実行命令数',requests:'能力要求数',reads:'仮想読み取り数',applied:'仮想操作適用数',blocked:'拒否要求数',changedRuns:'前後差分のある回数',failed:'検証・実行エラー数'};
let latest=null;
function invalidate(){
  latest=null;
  $('verdict').className='verdict idle';$('status').textContent='未実行';
  $('verdict-text').textContent='実行結果を待っています。';
  $('export').disabled=true;
  for(const key of ['commands','requests','blocked','changedRuns']) $('m-'+key).textContent='—';
  $('result').replaceChildren();
  for (const key of Object.keys(labels)) {
    const tr=document.createElement('tr');
    for(const val of [labels[key],'—','—','—']) {
      const td=document.createElement('td');td.textContent=val;tr.append(td);
    }
    $('result').append(tr);
  }
  $('before').textContent=$('after').textContent='—';
  $('snap-result').textContent='未実行';$('trace-count').textContent='—';
  $('trace').textContent='実行結果を待っています。';
  $('error').hidden=true;
}
function selectPreset(){
  const p=presets[$('preset').value];if(p)$('source').value=JSON.stringify(p,null,2);
  invalidate();
}
$('preset').addEventListener('change',selectPreset);
$('source').addEventListener('input',()=>{
  $('preset').value='custom';invalidate();
});
$('repeat').addEventListener('change',invalidate);
function draw(report){
  const pass=report.status==='PASS';
  $('verdict').className='verdict '+report.status.toLowerCase();
  $('status').textContent=report.status;
  $('verdict-text').textContent=pass?'定義された実行空間で、対象は何もしなかった。':'対象が何もしなかった、という期待値を満たしません。';
  for(const key of ['commands','requests','blocked','changedRuns']) $('m-'+key).textContent=report.actual[key].toLocaleString('ja-JP');
  $('result').replaceChildren();
  for(const key of Object.keys(labels)){
    const tr=document.createElement('tr');
    [labels[key],report.expected[key],report.actual[key],report.diff[key]].forEach((val,i)=>{
      const td=document.createElement('td');td.textContent=String(val);
      if(i===3)td.className=val===0?'ok':'bad';
      tr.append(td);
    });
    $('result').append(tr);
  }
  for(const id of ['before','after'])$(id).textContent=report.sample?JSON.stringify(report.sample[id],null,2):'—';
  $('snap-result').textContent=report.sample?(report.sample.counts.changedRuns?'差分あり':'差分なし'):'未実行';
  $('trace-count').textContent=report.sample?report.sample.trace.length+' 件':'—';
  $('trace').replaceChildren();
  if(!report.sample || !report.sample.trace.length) $('trace').textContent=report.sample?'能力要求はありません。':'実行対象は検証エラーのため未実行です。';
  else for(const row of report.sample.trace){
    const div=document.createElement('div');div.className='entry';
    const line=document.createElement('strong');line.textContent=row.sequence+'. '+row.op+' · ';
    const tag=document.createElement('span');tag.textContent=row.outcome;tag.className=row.outcome.toLowerCase();
    const detail=document.createElement('div');detail.textContent=row.detail;
    div.append(line,tag,detail);$('trace').append(div);
  }
  $('error').hidden=!report.error;$('error').textContent=report.error||'';
  $('export').disabled=false;
}
$('run').addEventListener('click',()=>{
  latest=NullLab.run($('source').value,Number($('repeat').value));
  draw(latest);
});
$('export').addEventListener('click',()=>{
  if(!latest)return;
  const record={...latest, observedAt:new Date().toISOString(), proofScope:'finite-command-model-only'};
  const url=URL.createObjectURL(new Blob([JSON.stringify(record,null,2)],{type:'application/json'}));
  const a=document.createElement('a');a.href=url;a.download='frb-null-lab-evidence.json';
  document.body.append(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
});
selectPreset();
