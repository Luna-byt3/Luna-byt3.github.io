"""Smoke tests for the downloadable examples."""
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / 'downloads'

def load(name):
    spec = importlib.util.spec_from_file_location(name, D / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class Examples(unittest.TestCase):
    def test_vesper(self):
        lex = load('vesper_lex')
        t = list(lex.tokens('fn main() -> i32 { let n: i32 = 3; return n; }'))
        self.assertEqual(len(t), 18)
        self.assertEqual(t[0], ('FN', 'fn', 0))
        self.assertEqual(t[-1][0], 'RBRACE')
        self.assertEqual(list(lex.tokens('a\t12'))[-1], ('INT', '12', 2))
        with self.assertRaises(ValueError):
            list(lex.tokens('@'))
    def test_lunalib(self):
        lib = load('lunalib')
        self.assertEqual(lib.normalize('a\t b \n c'), 'a b c')
        self.assertEqual(lib.trim('  a  '), 'a')
        self.assertEqual(lib.first_line('a\nb'), 'a')
        self.assertEqual(lib.nonempty(['', 'x', ' ']), ['x'])
    def test_littlefetch(self):
        env = dict(os.environ, USER='test-user', SHELL='/bin/sh')
        out = subprocess.check_output(['sh',str(D/'littlefetch.sh')],env=env,text=True)
        self.assertIn('user: test-user',out)
        self.assertNotIn('host:',out)
        self.assertIn('host:',subprocess.check_output(['sh',str(D/'littlefetch.sh'),'--host'],text=True))
        self.assertEqual(subprocess.run(['sh',str(D/'littlefetch.sh'),'--bad'],capture_output=True).returncode,2)
    def test_list_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);(p/'two words').touch();(p/'one').touch()
            out=subprocess.check_output(['sh',str(D/'list_dir.sh'),tmp],text=True)
            self.assertEqual(set(out.splitlines()),{str(p/'one'),str(p/'two words')})
            for x in p.iterdir():x.unlink()
            self.assertEqual(subprocess.check_output(['sh',str(D/'list_dir.sh'),tmp],text=True),'')
    def test_still(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);(p/'index.txt').write_text('a < b\n\nsecond & third',encoding='utf-8')
            subprocess.run([sys.executable,str(D/'still.py')],cwd=p,check=True)
            out=(p/'index.generated.html').read_text();self.assertIn('<p>a &lt; b</p>',out);self.assertIn('second &amp; third',out);self.assertIn('</html>',out)
    def test_kuro_and_murmur(self):
        with tempfile.TemporaryDirectory() as tmp:
            for file in ('kuro.py','murmur.py'):
                subprocess.run([sys.executable,str(D/file),'read notes'],cwd=tmp,check=True)
            self.assertEqual((Path(tmp)/'todo.txt').read_text(),'[ ] read notes\n')
            self.assertTrue((Path(tmp)/'murmur.txt').read_text().endswith(' read notes\n'))
    @unittest.skipUnless(shutil.which('cc'),'C compiler unavailable')
    def test_object_exercise(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'kernel.o'
            subprocess.run(['cc','-Wall','-Wextra','-ffreestanding','-c',str(D/'tinykernel.c'),'-o',str(out)],check=True)
            self.assertGreater(out.stat().st_size,0)
    @unittest.skipUnless(shutil.which('rustc'),'Rust compiler unavailable')
    def test_mothsh(self):
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'mothsh';subprocess.run(['rustc',str(D/'mothsh.rs'),'-o',str(exe)],check=True)
            out=subprocess.check_output([str(exe)],input='help\npwd\nexit\n',text=True,cwd=tmp)
            self.assertIn('help pwd exit',out);self.assertIn(tmp,out)
