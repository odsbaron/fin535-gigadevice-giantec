// Scope is limited to this project. The page itself queues, verifies and caches MP4s.
const root=self.registration.scope
const release='19878930cd8010'
const prefix='fin535-gigadevice-giantec-shell-'
const shell=prefix+release
const cover=new URL('assets/cover.efa0989481.webp',root).href
const index=new URL('index.html',root).href
async function copy(cache,url,digest){
 const known=await cache.match(url)
 if(known)return
 for(const mode of ['force-cache','reload']){
  const resp=await fetch(url,{cache:mode,priority:'low'})
  if(!resp.ok)continue
  const key=await crypto.subtle.digest('SHA-256',await resp.clone().arrayBuffer())
  if(Array.from(new Uint8Array(key),b=>b.toString(16).padStart(2,'0')).join('')===digest){
   await cache.put(url,resp)
   return
  }
 }
 throw new Error('Incomplete offline copy')
}
self.addEventListener('install',e=>e.waitUntil((async()=>{
 const cache=await caches.open(shell)
 await Promise.all([copy(cache,root,'fcf896067acb801bdc6fe2279ef872ab4532dd27c12749982c0bc07aaa5e2764'),copy(cache,cover,'efa098948177f46904d733ad886e74faffcce73bd9ed874654eda62ee3395193')])
 await self.skipWaiting()
})()))
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 await self.clients.claim()
 for(const key of await caches.keys()){
  if(key.startsWith(prefix)&&key!==shell)await caches.delete(key)
 }
})()))
async function page(request){
 const saved=await caches.match(root,{cacheName:shell})
 if(!saved)return fetch(request)
 if(self.navigator.onLine===false)return saved
 const network=fetch(request,{cache:'no-cache'}).then(res=>res.ok?res:saved).catch(()=>saved)
 return Promise.race([network,new Promise(resolve=>setTimeout(()=>resolve(saved),2200))])
}
self.addEventListener('fetch',e=>{
 if(e.request.method!=='GET')return
 const url=new URL(e.request.url)
 url.search='';url.hash=''
 if(e.request.mode==='navigate'&&(url.href===root||url.href===index))e.respondWith(page(e.request))
 else if(url.href===cover)e.respondWith(caches.match(cover,{cacheName:shell}).then(res=>res||fetch(e.request)))
})
