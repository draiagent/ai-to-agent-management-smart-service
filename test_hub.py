import unittest
from hub import ROOT, json, plan, evidence

class Tests(unittest.TestCase):
    def test_reuse(self):
        j=json.loads((ROOT/'examples/content.json').read_text())
        r=plan(j)
        self.assertEqual(r['todo'],['依既有網誌分版','獨立審查與人工核准'])
        self.assertFalse(r['publish'])
        self.assertEqual(list(evidence(j['approved_versions'],j['receipts']).values()),['欄位一致，待 Duet 核實','待補證','版本不符'])
    def test_missing(self):
        j=dict(task='content',id='demo',need_video=True,receipts={'IG':{}})
        self.assertIn('補影片成品',plan(j)['todo'])
        self.assertIn('勿重送',plan(j)['platforms']['IG'])
    def test_channels(self):
        for channel,target in [('LINE','LineBiz → Gemini'),('WhatsApp','Muse AI')]:
            j=dict(task='service',channel=channel,risk='routine')
            self.assertEqual(plan(j)['draft_target'],target)
            self.assertFalse(plan(j)['send'])
            j['approved_faq_id']='Q1'
            self.assertIsNone(plan(j)['draft_target'])
            self.assertIn('FAQ',plan(j)['route'])
    def test_risk(self):
        for channel in ['LINE','WhatsApp','Messenger','IG']:
            for risk in (None,'complaint','medical','price','personal','dosage'):
                r=plan(dict(task='service',channel=channel,approved_faq_id='Q1',risk=risk))
                self.assertEqual(r['route'],'轉真人')
                self.assertIsNone(r['draft_target'])
    def test_pending(self):
        for channel in ['Messenger','IG']:
            self.assertIn('轉真人',plan(dict(task='service',channel=channel,risk='routine'))['route'])
