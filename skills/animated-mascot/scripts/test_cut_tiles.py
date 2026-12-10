import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

from cut_tiles import tiles


class TileCrop(unittest.TestCase):
    def test_center_edge_on_a_staggered_sheet(self):
        for color in ('firebrick', 'black', 'cornflowerblue'):
            with self.subTest(color=color), tempfile.TemporaryDirectory() as tmp:
                sheet = Image.new('RGB', (240, 180), 'white')
                pen = ImageDraw.Draw(sheet)
                pen.rectangle((20, 20, 90, 130), fill=color)
                pen.rectangle((130, 32, 200, 142), fill=color)
                path = Path(tmp) / 'sheet.png'
                sheet.save(path)
                left, right = tiles(path, 64, 64)
                expected = sheet.getpixel((160, 32))
                self.assertEqual(left.getpixel((32, 0)), expected)
                self.assertEqual(right.getpixel((32, 0)), expected)


if __name__ == '__main__':
    unittest.main()
