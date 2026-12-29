const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const read=f=>fs.readFileSync(path.join(__dirname,f),'utf8');
const css=read('style.css'),runtime=read('runtime.js'),app=read('app.js');
const hash=s=>"'sha256-"+crypto.createHash('sha256').update(s,'utf8').digest('base64')+"'";
const policy="default-src 'none'; script-src "+hash(runtime)+" "+hash(app)+"; style-src "+hash(css)+"; connect-src 'none'; base-uri 'none'; form-action 'none'; object-src 'none'";
const html=read('index.template.html')
  .replace(/content="default-src[^"]+"/,()=>`content="${policy}"`)
  .replace('<link rel="stylesheet" href="style.css">',()=>'<style>'+css+'</style>')
  .replace('<script src="runtime.js"></script><script src="app.js"></script>',()=>'<script>'+runtime+'</script><script>'+app+'</script>');
fs.writeFileSync(path.join(__dirname,'index.html'),html,'utf8');
