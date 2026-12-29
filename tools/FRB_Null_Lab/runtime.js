/* FRB Null Lab — finite, capability-mediated application execution space. */
(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.NullLab = api;
})(typeof globalThis === 'object' ? globalThis : this, function () {
  'use strict';
  const blockedOps = new Set(['file.read','file.write','network.request','timer.schedule','ui.update']);
  const specs = {
    'state.read':['key'], 'state.set':['key','value'], 'state.delete':['key'],
    'output.emit':['value'], 'file.read':['path'], 'file.write':['path','value'],
    'network.request':['target'], 'timer.schedule':['delayMs'], 'ui.update':['value']
  };
  function validate(source) {
    let p;
    try { p = JSON.parse(source); } catch(e) { throw new Error('JSON形式エラー: ' + e.message); }
    if (!p || typeof p !== 'object' || Array.isArray(p) || Object.keys(p).length !== 1 || !Array.isArray(p.actions))
      throw new Error('ルートには actions 配列だけを指定してください。');
    if (p.actions.length > 200) throw new Error('最大200命令です。');
    p.actions.forEach((a,i) => {
      if (!a || typeof a !== 'object' || Array.isArray(a) || typeof a.op !== 'string' || !Object.hasOwn(specs,a.op))
        throw new Error('命令 ' + (i+1) + ': 未定義の操作');
      const keys = ['op', ...specs[a.op]];
      if (Object.keys(a).length !== keys.length || !keys.every(k => Object.hasOwn(a,k))) throw new Error('命令 ' + (i+1) + ': 必須項目または余分な項目');
      for (const k of specs[a.op]) {
        if (k === 'delayMs') {
          if (!Number.isInteger(a[k]) || a[k] < 0 || a[k]>3600000) throw new Error('命令 '+(i+1)+': delayMs の範囲外');
        } else if (typeof a[k] !== 'string' || a[k].length > 4096 || (k !== 'value' && !a[k].length))
          throw new Error('命令 '+(i+1)+': '+k+' の形式・長さが不正');
      }
    });
    return p.actions;
  }
  const metrics = ['commands','requests','reads','applied','blocked','changedRuns','failed'];
  function snapshot(state, output) {
    return {state:Object.fromEntries([...state].sort(([a],[b])=>a.localeCompare(b))), output:[...output]};
  }
  function execute(actions) {
    const state = new Map(), output = [], trace = [];
    const counts = Object.fromEntries(metrics.map(k=>[k,0]));
    const before = snapshot(state,output);
    for (const a of actions) {
      counts.commands++;
      counts.requests++;
      let outcome, detail;
      if (blockedOps.has(a.op)) {
        counts.blocked++;
        outcome = 'BLOCKED';
        detail = '実環境へのアクセスは禁止';
      } else switch(a.op) {
        case 'state.read':
          counts.reads++;
          outcome = 'READ';
          detail = state.has(a.key) ? state.get(a.key) : '(未設定)';
          break;
        case 'state.set':
          state.set(a.key,a.value);
          counts.applied++;
          outcome = 'APPLIED';
          detail = '仮想状態へ書き込み';
          break;
        case 'state.delete':
          state.delete(a.key);
          counts.applied++;
          outcome = 'APPLIED';
          detail = '仮想状態から削除';
          break;
        case 'output.emit':
          output.push(a.value);
          counts.applied++;
          outcome = 'APPLIED';
          detail = '仮想出力へ記録';
          break;
        default: throw new Error('未検証の操作');
      }
      trace.push({sequence:trace.length+1, ...a, outcome, detail});
    }
    const after = snapshot(state,output);
    counts.changedRuns = Number(JSON.stringify(before) !== JSON.stringify(after));
    return {before,after,counts,trace};
  }
  function run(source, repetitions=1) {
    if (!Number.isInteger(repetitions) || repetitions<1 || repetitions>1000) throw new Error('実行回数は1〜1000回です。');
    const expected={completed:repetitions,...Object.fromEntries(metrics.map(k=>[k,0]))};
    const actual={completed:0,...Object.fromEntries(metrics.map(k=>[k,0]))};
    let actions, sample=null, error=null;
    try {
      actions=validate(source);
      for(let i=0;i<repetitions;i++){
        const result=execute(actions);
        if(i===0) sample=result;
        actual.completed++;
        for(const k of metrics) actual[k]+=result.counts[k];
      }
    } catch(e) {
      actual.failed++;
      error=e.message;
    }
    const diff=Object.fromEntries(Object.keys(expected).map(k=>[k,actual[k]-expected[k]]));
    return {version:'0.1.0',status:Object.values(diff).every(v=>v===0)?'PASS':'FAIL', repetitions, expected,actual,diff, error,sample, source};
  }
  return Object.freeze({run, validate});
});
