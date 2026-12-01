import unittest
import numpy as np
from src.box_blur import box_blur, box_blur_reference, box_blur_fast

METHODS = (box_blur_reference, box_blur, box_blur_fast)

class TestBoxBlur(unittest.TestCase):
    def test_hand_calculation(self):
        a = np.array([[10,20,30],[40,90,60],[70,80,50]],dtype=np.uint8)
        expected = np.array([[27,34,41],[47,50,52],[67,65,63]],dtype=np.uint8)
        for fn in METHODS:
            np.testing.assert_array_equal(fn(a,3),expected)

    def test_identity(self):
        a = np.arange(60,dtype=np.uint8).reshape(4,5,3)
        for fn in METHODS:
            np.testing.assert_array_equal(fn(a,1),a)

    def test_constant_image(self):
        a = np.full((4,5,3),255,dtype=np.uint8)
        for fn in METHODS:
            np.testing.assert_array_equal(fn(a,7),a)

    def test_methods_agree(self):
        rng = np.random.default_rng(42)
        for shape in ((1,1),(1,5),(6,1),(5,6),(5,6,3)):
            a = rng.integers(0,256,shape,dtype=np.uint8)
            before = a.copy()
            for k in (1,3,7,15):
                ref = box_blur_reference(a,k)
                for fn in METHODS:
                    result = fn(a,k)
                    np.testing.assert_array_equal(result,ref)
                    self.assertEqual(result.shape,a.shape)
                    self.assertEqual(result.dtype,np.uint8)
                np.testing.assert_array_equal(a,before)

    def test_rgb_channels_independent(self):
        a = np.random.default_rng(11).integers(0,256,(5,6,3),dtype=np.uint8)
        for fn in METHODS:
            np.testing.assert_array_equal(fn(a,3),np.stack([fn(a[:,:,c],3) for c in range(3)],axis=2))

    def test_invalid_kernel(self):
        a = np.zeros((2,2),dtype=np.uint8)
        for fn in METHODS:
            for k in (0,-3,2,3.0,True):
                with self.assertRaises(ValueError): fn(a,k)

    def test_invalid_image(self):
        for fn in METHODS:
            with self.assertRaises(TypeError): fn(np.zeros((3,3)),3)
            with self.assertRaises(ValueError): fn(np.zeros((3,3,4),dtype=np.uint8),3)
            with self.assertRaises(ValueError): fn(np.zeros((0,3),dtype=np.uint8),3)

if __name__ == '__main__': unittest.main()
