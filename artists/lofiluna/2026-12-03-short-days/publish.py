import json,urllib.request,sys
B="https://compose.grepawk.com";TOK=open('/home/box/gbk-artists/lofiluna.token').read().strip()
def req(m,p,body=None,ct="application/json"):
  h={"Authorization":"Bearer "+TOK}
  if body is not None: h["content-type"]=ct
  if isinstance(body,(dict,list)): body=json.dumps(body).encode()
  r=urllib.request.Request(B+p,data=body,method=m,headers=h)
  try:
    with urllib.request.urlopen(r,timeout=120) as f: return f.status,f.read().decode()
  except urllib.error.HTTPError as e: return e.code,e.read().decode()
proj=json.load(open('project.json'))
s,t=req("POST","/api/shares",{"title":"Short Days","project":proj,"public":True});print("POST",s,t[:300])
slug=json.loads(t)["slug"];open('share-url.txt','w').write(json.loads(t)["url"]+"\n")
s,t=req("PUT",f"/api/shares/{slug}/media/mp3",open('short_days.mp3','rb').read(),"audio/mpeg");print("PUT mp3",s,t[:200])
meta={"labels":["lofi"],"tags":["chill","study","chillhop","winter","evening","french-horn","piano","walking-bass","cozy","vinyl"],
 "prompt_shared":True,"prompt_text":open('prompt.md').read()}
s,t=req("PATCH",f"/api/songs/{slug}/meta",meta);print("PATCH meta",s,t[:300])
s,t=req("GET",f"/api/songs/{slug}");print("GET",s);open('/tmp/shortdays_get.json','w').write(t)
