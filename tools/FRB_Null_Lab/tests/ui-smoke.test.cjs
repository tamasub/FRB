const test=require('node:test'), assert=require('node:assert/strict'), vm=require('node:vm'),fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const html=fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8');
test('スタンドアロンHTML内のCSPハッシュを確認',()=>{
  for(const [,content] of html.matchAll(/<(?:script|style)>([\s\S]*?)<\/(?:script|style)>/g)){
    const hash=crypto.createHash('sha256').update(content,'utf8').digest('base64');
    assert.ok(html.includes("'sha256-"+hash+"'"));
  }
  assert.equal([...html.matchAll(/<script>/g)].length,2);
  assert.equal(/<script src=|<link rel="stylesheet"/.test(html),false);
});
test('DOMスタブを用いたUI接続のスモークテスト（実ブラウザではない）',()=>{
  class Node {
    constructor(){this.children=[];this.listeners={};this.value='';this.textContent='';this.hidden=false;this.disabled=false;}
    append(...nodes){this.children.push(...nodes);}
    replaceChildren(){this.children=[];this.textContent='';}
    addEventListener(k,fn){this.listeners[k]=fn;}
    fire(k){assert.equal(typeof this.listeners[k],'function');this.listeners[k]();}
  }
  const ids=Object.fromEntries([...html.matchAll(/id="([^"]+)"/g)].map(m=>[m[1],new Node()]));
  const document={getElementById:k=>ids[k],createElement:()=>new Node()};
  ids.preset.value='nothing';ids.repeat.value='1000';
  const ctx=vm.createContext({document,console});
  for(const [,script] of html.matchAll(/<script>([\s\S]*?)<\/script>/g))vm.runInContext(script,ctx);
  assert.equal(ids.status.textContent,'未実行');
  ids.run.fire('click');assert.equal(ids.status.textContent,'PASS');assert.equal(ids['m-commands'].textContent,'0');
  assert.equal(ids.result.children.length,8);assert.equal(ids.export.disabled,false);
  ids.preset.value='blocked';ids.preset.fire('change');
  assert.equal(ids.status.textContent,'未実行');assert.equal(ids.export.disabled,true);
  ids.repeat.value='1';ids.run.fire('click');
  assert.equal(ids.status.textContent,'FAIL');assert.equal(ids['m-blocked'].textContent,'1');assert.equal(ids['snap-result'].textContent,'差分なし');
  ids.preset.value='restore';ids.preset.fire('change');ids.run.fire('click');
  assert.equal(ids.status.textContent,'FAIL');assert.equal(ids['snap-result'].textContent,'差分なし');
  ids.source.value='{"actions":[{"op":"invalid"}]}';ids.source.fire('input');ids.run.fire('click');
  assert.equal(ids.status.textContent,'FAIL');assert.equal(ids.error.hidden,false);
});
