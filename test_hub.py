from hub import *
import unittest
class Tests(unittest.TestCase):
    def test_content(self):
        j=json.loads((ROOT/'examples/content.json').read_text())
        r=plan(j)
        self.assertEqual(r['sources'],['cost','social','review'])
        self.assertFalse(r['publish'])
        self.assertEqual(list(evidence(j['approved_versions'],j['receipts']).values()),['欄位一致，待 Duet 核實','待補證','版本不符'])
        j.update(assets={},food=True)
        self.assertEqual(plan(j)['sources'],['cost','social','visual','video','food','review'])
    def test_service(self):
        for channel in ['LINE','Messenger','IG','WhatsApp']:
            j=dict(task='service',channel=channel,approved_faq_id='Q1')
            for risk in (None,'complaint','medical','price','personal','dosage'):
                self.assertEqual(plan(dict(j,risk=risk))['route'],'轉真人')
            j.update(risk='routine')
            self.assertIn('FAQ',plan(j)['route'])
            del j['approved_faq_id']
            self.assertFalse(plan(j)['send'])
            self.assertIn('AI',plan(j)['route'])
    def test_changed_source(self):
        with self.assertRaises(ValueError):verify(b'changed',sources['social']['sha'])
