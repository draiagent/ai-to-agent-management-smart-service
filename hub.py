"""Offline planning and explicit read-only GitHub retrieval. No outbound posting."""
import json,sys,hashlib,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sources=json.loads((ROOT/'sources.json').read_text())
platforms=('FB','IG','Threads')
def verify(data,sha):
    if hashlib.sha1(b'blob %d\0'%len(data)+data).hexdigest()!=sha:
        raise ValueError('來源版本不符，停止交接')
def fetch(key,cache):
    s=sources[key]
    p=Path(cache)/(s['sha']+'.md')
    if p.exists():
        verify(p.read_bytes(),s['sha'])
    else:
        url='https://raw.githubusercontent.com/{repo}/{ref}/{path}'.format(**s)
        with urllib.request.urlopen(url,timeout=20) as r:
            data=r.read()
        verify(data,s['sha'])
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(data)
    return str(p)
def plan(job):
    task=job['task']
    if task=='service':
        if job['channel'] not in ('Messenger','IG','WhatsApp','LINE'):raise ValueError('管道未登錄')
        risk=job.get('risk')
        if risk!='routine':route='轉真人'
        elif job.get('approved_faq_id'):route='核對核准 FAQ 原文'
        else:route='AI 擬稿待核准'
        return dict(route=route,send=False,source='service' if job['channel']=='LINE' else '管道需個別驗證')
    if task!='content':raise ValueError('未知任務')
    assets=job.get('assets',{})
    ids=['cost']
    if not assets.get('copy'):ids.append('social')
    if not assets.get('images'):ids.append('visual')
    if job.get('need_video') and not assets.get('video'):ids.append('video')
    if job.get('food') is not False:ids.append('food')
    ids.append('review')
    return dict(task_id=job['id'],reuse=list(k for k,v in assets.items() if v),
        sources=ids,platforms={k:'待讀回核對，勿重送' if job.get('receipts',{}).get(k) else '待審核與人工核准' for k in platforms},
        publish=False)
def evidence(expected,records):
    result={}
    for k in platforms:
        r=records.get(k,{})
        if not expected.get(k) or not all(r.get(f) for f in ('url','backup','readback','log')):state='待補證'
        elif r['readback']!=expected[k]:state='版本不符'
        else:state='欄位一致，待 Duet 核實'
        result[k]=state
    return result
if __name__=='__main__':
    job=json.loads(Path(sys.argv[1]).read_text())
    result=plan(job)
    if '--fetch' in sys.argv:
        ids=result.get('sources',['service'] if result.get('source')=='service' else [])
        result['files']={k:fetch(k,ROOT/'.cache') for k in ids}
    if 'approved_versions' in job:result['evidence']=evidence(job['approved_versions'],job.get('receipts',{}))
    print(json.dumps(result,ensure_ascii=False,indent=2))
