import unittest
import numpy as np
from collapse_coherence import fields, smooth, phase_surrogate, correlation, euler_periodic, components_periodic, advance, top_mask

class GeometryTests(unittest.TestCase):
    def test_matched_fields(self):
        fs,n=fields(32)
        for a in fs.values():
            self.assertEqual(a.sum(),n)
            self.assertAlmostEqual(a.var(),fs['ring'].var())
    def test_periodic_topology(self):
        m=np.zeros((8,)*3,bool);m[0,2,2]=m[-1,2,2]=True
        self.assertEqual(components_periodic(m),1)
        self.assertEqual(euler_periodic(m),1)
        m[:]=True;self.assertEqual(euler_periodic(m),0)
    def test_geometry(self):
        fs,_=fields(64)
        for name,chi in [('ring',0),('shell',2),('blob',1),('filament',1)]:
            self.assertEqual(components_periodic(fs[name].astype(bool)),1)
            self.assertEqual(euler_periodic(fs[name]),chi)
    def test_phase(self):
        x=fields(32)[0]['ring'];y=phase_surrogate(x,7)
        np.testing.assert_allclose(abs(np.fft.fftn(x)),abs(np.fft.fftn(y)),atol=1e-10)
        np.testing.assert_allclose(correlation(x),correlation(y),atol=1e-12)
        np.testing.assert_allclose(correlation(smooth(x,2)),correlation(smooth(y,2)),atol=1e-12)
        with self.assertRaises(ValueError):correlation(np.ones((8,)*3))
    def test_memory(self):
        fs,_=fields(32);a=fs['ring'];b=fs['shuffled'];z=np.zeros_like(a)
        for D in (0,.5,2):
            aa=advance(z,a,4,diff=D);bb=advance(z,b,4,diff=D)
            self.assertAlmostEqual(aa.mean(),bb.mean())
            self.assertAlmostEqual(aa.mean(),a.mean()*(-np.expm1(-.8))/.2)
            np.testing.assert_allclose(advance(advance(z,a,2,diff=D),a,2,diff=D),aa,atol=1e-12)
        np.testing.assert_allclose(advance(z,a,2,beta=0,diff=0),2*a,atol=1e-12)
    def test_translation(self):
        fs,_=fields(32);m=fs['ring'].astype(bool);s=np.roll(m,(16,8,5),axis=(0,1,2))
        self.assertEqual(components_periodic(m),components_periodic(s));self.assertEqual(euler_periodic(m),euler_periodic(s))
        np.testing.assert_allclose(correlation(m),correlation(s),atol=1e-12)

if __name__=='__main__':unittest.main()
