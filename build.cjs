// Bundle the viewer and OpenCascade runtime for file:// use without a network.
const fs=require('node:fs')
const read=p=>fs.readFileSync(p,'utf8')
const dist='node_modules/occt-import-js/dist/'
const page=read('index.html')
const wasm=fs.readFileSync(dist+'occt-import-js.wasm').toString('base64')
const source=page.split('<script type="module">')[1].split('</script>')[0]
const bundle=require('esbuild').buildSync({
 stdin:{contents:source.replace(/locateFile:n=>[^}]+/,'wasmBinary:window.binary'),resolveDir:process.cwd()},
 bundle:true,minify:true,write:false,legalComments:'inline'
}).outputFiles[0].text
fs.mkdirSync('offline',{recursive:true})
fs.writeFileSync('offline/index.html',page.split('<script type="importmap">')[0]+
 '<script>window.binary=Uint8Array.from(atob("'+wasm+'"),c=>c.charCodeAt(0));'+
 read(dist+'occt-import-js.js')+'\n</script><script>'+bundle+'</script></html>')
fs.copyFileSync('files.html','offline/files.html')
for(const [name,path] of Object.entries({three:'three/LICENSE',bvh:'three-mesh-bvh/LICENSE',occt:'occt-import-js/dist/license.occt.txt',importer:'occt-import-js/dist/license.occt-import-js.txt'})){
 fs.copyFileSync('node_modules/'+path,'offline/'+name+'-license.txt')
}
