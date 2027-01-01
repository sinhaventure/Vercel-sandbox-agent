import json, os, urllib.request as u
q = "Apollo Dental Care Patna owner CEO"
def P(a,b,h):
    r=u.Request(a,data=json.dumps(b).encode(),headers=dict(h,**{'content-type':'application/json','user-agent':'Mozilla/5.0'}))
    return json.loads(u.urlopen(r,timeout=40).read())
t=P('https://api.tavily.com/search',{'query':q,'max_results':5},{'X-Tavily-Access-Mode':'keyless'})
c="\n".join(x.get('title','')+' | '+x.get('content','')[:300] for x in t.get('results',[]))
k=os.environ.get('GROQ_API_KEY','')
o={}
if k:
    g=P('https://api.groq.com/openai/v1/chat/completions',{'model':'openai/gpt-oss-120b','max_tokens':300,'response_format':{'type':'json_object'},'messages':[{'role':'system','content':'JSON only: {"ceo":"name and role","bio":"who runs it, what they sell, area, contact"}'},{'role':'user','content':q+'\n'+c}]},{'authorization':'Bearer '+k})
    o=json.loads(g['choices'][0]['message']['content'])
print(json.dumps({'q':q,'ai':o,'web':c[:1500]}))
