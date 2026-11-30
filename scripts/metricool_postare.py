# Construieste info JSON pentru Metricool createScheduledPost (postarea principala + Pinterest) din spec + manifest.
# Folosire: python scripts/metricool_postare.py <id_clip> <v>   (v = numarul randarii, pus ca ?v=<v> pe URL-ul MP4)
# 01.12: refacut dupa formatul spec-ului din fac_spec.py (fara youtube.tags; hashtagurile din textul Instagram).
import json,sys
cid=sys.argv[1]; v=sys.argv[2] if len(sys.argv)>2 else "1"
d=cid.split("_")[1]; data=f"{d[:4]}-{d[4:6]}-{d[6:]}"
s=json.load(open(f"clipuri/{data}/{cid}.json")); m=json.load(open(f"publicat/{cid}.json"))
pl=s["platforme"]; dt=f"{data}T{s['programare']['ora']}:00"
tags=[t.lstrip('#') for t in pl["instagram"]["text"].split() if t.startswith('#')]
url=m["video_url"]+f"?v={v}"
main={"autoPublish":True,"draft":False,"descendants":[],"hasNotReadNotes":False,"shortener":False,"smartLinkData":{"ids":[]},
 "text":pl["instagram"]["text"],"firstCommentText":pl.get("first_comment",""),"media":[url],"mediaAltText":[],
 "providers":[{"network":n} for n in ("tiktok","instagram","facebook","youtube","threads")],
 "publicationDate":{"dateTime":dt,"timezone":"Europe/Bucharest"},
 "tiktokData":{"title":s["titlu_scurt"][:90],"isAigc":True,"commercialContentOwnBrand":True,"privacyOption":"PUBLIC_TO_EVERYONE"},
 "instagramData":{"type":"REEL","showReelOnFeed":True,"isAiGenerated":True},
 "facebookData":{"type":"REEL","title":s["titlu_scurt"]},
 "youtubeData":{"title":pl["youtube"]["titlu"][:100],"type":"short","privacy":"public","tags":tags,"category":"HOWTO_STYLE","madeForKids":False,"isAiGeneratedContent":True},
 "threadsData":{}}
pin={"autoPublish":True,"draft":False,"descendants":[],"hasNotReadNotes":False,"shortener":False,"smartLinkData":{"ids":[]},
 "text":pl["pinterest"]["text"][:500],"firstCommentText":"","media":[url],"mediaAltText":[],"providers":[{"network":"pinterest"}],
 "publicationDate":{"dateTime":dt,"timezone":"Europe/Bucharest"},
 "pinterestData":{"boardId":"267823577779759925","pinTitle":s["titlu_scurt"][:100],"pinLink":pl["pinterest"]["link"],"pinNewFormat":True,"isAiGenerated":True,"isAiGeneratedPerson":False}}
assert len(main["text"])<=500
print(dt+"+02:00"); print(json.dumps(main,ensure_ascii=False)); print(json.dumps(pin,ensure_ascii=False))
