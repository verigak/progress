from __future__ import unicode_literals

from unittest import TestCase

from progress.bar import Bar, IncrementalBar


class LineWidthTest(TestCase):
    def render(self, bar, index):
        lines = []
        bar.writeln = lines.append
        bar.goto(index)
        return lines[0]

    def test_suffix_grows(self):
        for cls in (Bar, IncrementalBar):
            bar = cls('Job', file=None, width=32, max=100, max_line_width=44)
            for index in (9, 10, 99, 100):
                line = self.render(bar, index)
                self.assertEqual(len(line), 44)
                self.assertTrue(line.endswith('| %d/100' % index))
            self.assertEqual(bar.width, 32)

    def test_keep_labels_when_no_room_for_fill(self):
        bar = Bar('Job', file=None, max_line_width=4)
        self.assertEqual(self.render(bar, 50), 'Job || 50/100')

    def test_never_expand_requested_width(self):
        for limit in (None, 80):
            bar = Bar(file=None, width=4, max_line_width=limit)
            self.assertEqual(self.render(bar, 50), ' |##  | 50/100')
