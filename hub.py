"""Offline planning only. Never downloads projects, posts or sends replies."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
platforms = ('FB', 'IG', 'Threads')
routes = {'LINE': 'LineBiz → Gemini', 'WhatsApp': 'Muse AI',
          'Messenger': None, 'IG': None}

def plan(job):
    if job['task'] == 'service':
        channel = job['channel']
        if channel not in routes:
            raise ValueError('管道未登錄')
        target = routes[channel]
        if job.get('risk') != 'routine':
            route = '轉真人'
        elif not target:
            route = '管道待驗證，轉真人'
        elif job.get('approved_faq_id'):
            route = '核對核准 FAQ 原文'
        else:
            route = 'AI 擬稿待核准'
        return dict(channel=channel, route=route, send=False,
                    draft_target=target if route == 'AI 擬稿待核准' else None)
    if job['task'] != 'content':
        raise ValueError('未知任務')
    assets = job.get('assets', {})
    todo = []
    if not assets.get('copy'):
        todo.append('依既有網誌分版' if assets.get('blog') else '確認來源並準備文案')
    if not assets.get('images'):
        todo.append('核對可用視覺素材')
    if job.get('need_video') and not assets.get('video'):
        todo.append('補影片成品')
    todo.append('獨立審查與人工核准')
    receipts = job.get('receipts', {})
    return dict(task_id=job['id'], reuse=[k for k,v in assets.items() if v],
                todo=todo, platforms={k:'待讀回核對，勿重送' if k in receipts
                else '待審核與人工核准' for k in platforms}, publish=False)

def evidence(expected, records):
    result = {}
    for k in platforms:
        r = records.get(k) or {}
        if not expected.get(k) or not all(r.get(f) for f in ('url','backup','readback','log')):
            result[k] = '待補證'
        elif r['readback'] != expected[k]:
            result[k] = '版本不符'
        else:
            result[k] = '欄位一致，待 Duet 核實'
    return result

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('用法：python hub.py 任務.json')
    job = json.loads(Path(sys.argv[1]).read_text())
    result = plan(job)
    if job['task']=='content' and 'approved_versions' in job:
        result['evidence'] = evidence(job['approved_versions'], job.get('receipts', {}))
    print(json.dumps(result, ensure_ascii=False, indent=2))
