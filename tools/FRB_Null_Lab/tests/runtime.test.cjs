const test=require('node:test'), assert=require('node:assert/strict');
const {run}=require('../runtime.js');
const source=actions=>JSON.stringify({actions});
test('空アプリは1000回すべてPASS',()=>{
  const r=run(source([]),1000);
  assert.equal(r.status,'PASS');assert.equal(r.actual.completed,1000);
  assert.deepEqual(Object.values(r.diff),[0,0,0,0,0,0,0,0]);
  assert.deepEqual(r.sample.before,r.sample.after);
});
test('拒否されても何もしなかったことにはならない',()=>{
  const r=run(source([{op:'network.request',target:'example.invalid'}]),100);
  assert.equal(r.status,'FAIL');assert.equal(r.actual.blocked,100);
  assert.equal(r.actual.applied,0);assert.equal(r.actual.changedRuns,0);
  assert.equal(r.sample.trace[0].outcome,'BLOCKED');
});
test('書込みと削除は最終差分ゼロでも検知',()=>{
  const r=run(source([{op:'state.set',key:'x',value:'1'},{op:'state.delete',key:'x'}]),3);
  assert.equal(r.status,'FAIL');assert.equal(r.actual.applied,6);
  assert.equal(r.actual.changedRuns,0);assert.deepEqual(r.sample.before,r.sample.after);
});
test('読取りのみも検知',()=>{
  const r=run(source([{op:'state.read',key:'x'}]));
  assert.equal(r.status,'FAIL');assert.equal(r.actual.reads,1);assert.equal(r.actual.changedRuns,0);
});
test('仮想出力の差分を検知',()=>{
  const r=run(source([{op:'output.emit',value:'hello'}]));
  assert.equal(r.status,'FAIL');assert.equal(r.actual.changedRuns,1);
  assert.deepEqual(r.sample.after.output,['hello']);
});
test('不正命令は一切実行されない',()=>{
  const r=run(source([{op:'state.set',key:'x',value:'a'},{op:'eval',code:'anything'}]));
  assert.equal(r.status,'FAIL');assert.equal(r.actual.completed,0);
  assert.equal(r.actual.applied,0);assert.equal(r.actual.failed,1);
  assert.equal(r.sample,null);
});
test('未知のプロパティや不正形式は拒否',()=>{
  for(const s of ['abc','[]','{"actions":[],"extra":1}',source([{op:'state.read',key:'x',extra:1}]),source([{op:'timer.schedule',delayMs:-1}]),source([{op:'constructor'}])]){
    assert.equal(run(s).actual.failed,1);
  }
});
test('プロトタイプ名も仮想状態内のデータにとどまる',()=>{
  const r=run(source([{op:'state.set',key:'__proto__',value:'x'}]));
  assert.equal(r.status,'FAIL');assert.equal(r.sample.after.state['__proto__'],'x');
  assert.equal({}.x,undefined);
});
test('すべての外部操作は拒否',()=>{
  const r=run(source([{op:'file.read',path:'a'},{op:'file.write',path:'a',value:'x'},{op:'network.request',target:'x'},{op:'ui.update',value:'x'},{op:'timer.schedule',delayMs:1}]));
  assert.equal(r.status,'FAIL');assert.equal(r.actual.blocked,5);assert.equal(r.actual.changedRuns,0);
});
test('実行回数の範囲',()=>{ for(const n of [0,1001,1.5]) assert.throws(()=>run(source([]),n)); });
