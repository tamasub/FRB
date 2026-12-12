'use strict';
const $ = id => document.getElementById(id);
const input = $('command'), button = $('run'), history = $('history');
const commands = []; let cursor = 0, draft = '';
function node(tag, text, cls) {
    const el = document.createElement(tag);
    if (text !== undefined) el.textContent = text;
    if (cls) el.className = cls;
    return el;
}
function renderResult(entry, result) {
    entry.append(node('div', `取得結果：${result.rows.length}件`, 'meta'));
    const wrap = node('div', undefined, 'table-wrap'), table = node('table');
    const thead = node('thead'), head = node('tr');
    ['No.', ...result.columns].forEach(c => head.append(node('th', c)));
    thead.append(head); table.append(thead);
    const body = node('tbody');
    result.rows.forEach((row, i) => {
        const tr = node('tr'); tr.append(node('td', i + 1));
        row.forEach(v => {
            const td = node('td');
            if (Array.isArray(v)) v.forEach(t => td.append(node('span', String(t), 'tag')));
            else td.textContent = v == null ? '' : String(v);
            tr.append(td);
        }); body.append(tr);
    }); table.append(body); wrap.append(table); entry.append(wrap);
    entry.append(node('div', '✓ 実行完了（読み取りのみ）', 'done'));
    const details = node('details'); details.append(node('summary', '実行ログ'));
    details.append(node('pre', result.trace.map(e => [e.step, e.path && !e.executor && `操作対象を設定: ${e.path}`, e.targets != null && `操作対象: ${e.targets}件`, e.executor && `個別プログラム: ${e.executor} / 呼び出し: ${e.calls}回`].filter(Boolean).join('\n')).join('\n\n')));
    entry.append(details);
}
$('prompt').addEventListener('submit', async e => {
    e.preventDefault(); if (button.disabled) return;
    const command = input.value.trim(); if (!command) return;
    commands.push(command); cursor = commands.length; draft = '';
    const entry = node('article', undefined, 'entry'), line = node('div', undefined, 'command-line');
    line.append(node('span', '❯', 'arrow'), node('span', command, 'command-text'));
    entry.append(line); history.append(entry);
    const pending = node('div', '実行中...', 'meta'); entry.append(pending);
    input.value = ''; input.disabled = button.disabled = true;
    try {
        const response = await fetch('/api/run', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({command})});
        const result = await response.json();
        if (!response.ok) throw new Error(result.error || '実行失敗');
        renderResult(entry, result);
    } catch (err) { entry.append(node('div', err.message, 'error')); }
    finally { pending.remove(); input.disabled = button.disabled = false; input.focus(); $('prompt').scrollIntoView({block:'nearest'}); }
});
input.addEventListener('keydown', e => {
    if (!['ArrowUp','ArrowDown'].includes(e.key) || e.isComposing || !commands.length) return;
    e.preventDefault();
    if (cursor === commands.length) draft = input.value;
    cursor = Math.max(0, Math.min(commands.length, cursor + (e.key === 'ArrowUp' ? -1 : 1)));
    input.value = cursor === commands.length ? draft : commands[cursor];
    input.setSelectionRange(input.value.length, input.value.length);
});
fetch('/api/config').then(r => {if (!r.ok) throw Error('設定取得失敗'); return r.json();}).then(config => {
    $('mode').textContent = config.mode; input.value = config.example; input.disabled = button.disabled = false; input.focus();
}).catch(err => {$('mode').textContent = err.message;});
