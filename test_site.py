import unittest
from pathlib import Path
from html.parser import HTMLParser

class Inspector(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags=[]
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag,dict(attrs)))

class SiteTests(unittest.TestCase):
    def setUp(self):
        self.parser=Inspector()
        self.parser.feed(Path("index.html").read_text(encoding="utf-8"))
    def test_one_h1(self):
        self.assertEqual(sum(t=="h1" for t,a in self.parser.tags),1)
    def test_language(self):
        self.assertIn(("html",{"lang":"pt-BR"}),self.parser.tags)
    def test_stylesheet(self):
        self.assertTrue(Path("style.css").is_file())
        self.assertTrue(any(t=="link" and a.get("href")=="style.css" for t,a in self.parser.tags))
    def test_no_forms_or_scripts(self):
        self.assertFalse(any(t in ("form","script") for t,a in self.parser.tags))
    def test_nav_label(self):
        self.assertTrue(any(t=="nav" and a.get("aria-label") for t,a in self.parser.tags))

if __name__=="__main__": unittest.main()
