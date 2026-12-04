import unittest
import pay_v1
import pay_v2


V1_BOUNDARY_CASES = [
    ({'id': 'A1', 'subtotal': 0, 'shipping': 30_000}, (0, 0, 30_000, 30_000)),
    ({'id': 'A2', 'subtotal': 500_000, 'shipping': 30_000}, (0, 0, 30_000, 530_000)),
    ({'id': 'A3', 'subtotal': 500_001, 'shipping': 30_000}, (40_000, 0, 30_000, 490_001)),
    ({'id': 'A4', 'subtotal': 1_049_999, 'shipping': 30_000}, (83_999, 0, 30_000, 996_000)),
    ({'id': 'A5', 'subtotal': 1_050_000, 'shipping': 30_000}, (84_000, 0, 0, 966_000)),
    ({'id': 'A6', 'subtotal': 2_000_000, 'shipping': 30_000}, (90_000, 0, 0, 1_910_000)),
    ({'id': 'A7', 'subtotal': 1_000_000_000, 'shipping': 0, 'extra': 123}, (90_000, 0, 0, 999_910_000)),
]

V1_INVALID_ROWS = [
    {'id': 'E1', 'subtotal': -1, 'shipping': 0},
    {'id': 'E2', 'subtotal': 1_000_000_001, 'shipping': 0},
    {'id': 'E3', 'subtotal': True, 'shipping': 0},
    {'id': 'E4', 'subtotal': 100.5, 'shipping': 0},
    {'id': 'E5', 'subtotal': '100', 'shipping': 0},
    {'id': 'E6', 'subtotal': None, 'shipping': 0},
    {'id': 'E7', 'subtotal': 0, 'shipping': False},
    {'id': 'E8', 'subtotal': 0},
]


class TestPayV1(unittest.TestCase):
    def test_boundaries(self):
        for row, (ad, vd, sh, tot) in V1_BOUNDARY_CASES:
            self.assertEqual(pay_v1.solve(row), {
                'id': row['id'], 'automatic_discount': ad, 'voucher_discount': vd, 'shipping': sh, 'total': tot
            })

    def test_invalid_inputs(self):
        for row in V1_INVALID_ROWS:
            self.assertEqual(pay_v1.solve(row), {'id': row['id'], 'error': 'INVALID_INPUT'})


class TestPayV2(unittest.TestCase):
    def test_v1_suite_on_v2(self):
        # Chạy lại toàn bộ bộ test của v1 trên v2 với eligible = subtotal
        for row, _ in V1_BOUNDARY_CASES:
            v2_row = {**row, 'eligible': row['subtotal']}
            self.assertEqual(pay_v2.solve(v2_row), pay_v1.solve(row))
        for row in V1_INVALID_ROWS:
            v2_row = {**row, 'eligible': 0}
            self.assertEqual(pay_v2.solve(v2_row), {'id': row['id'], 'error': 'INVALID_INPUT'})

    def test_eligible_rules(self):
        cases = [
            ({'id': 'B1', 'subtotal': 1_050_000, 'shipping': 30_000, 'eligible': 500_000}, (0, 0, 0, 1_050_000)),
            ({'id': 'B2', 'subtotal': 800_000, 'shipping': 30_000, 'eligible': 500_001}, (40_000, 0, 30_000, 790_000)),
            ({'id': 'B3', 'subtotal': 2_000_000, 'shipping': 20_000, 'eligible': 1_500_000}, (90_000, 0, 0, 1_910_000)),
            ({'id': 'B4', 'subtotal': 600_000, 'shipping': 20_000, 'eligible': 0}, (0, 0, 20_000, 620_000)),
        ]
        for row, (ad, vd, sh, tot) in cases:
            self.assertEqual(pay_v2.solve(row), {
                'id': row['id'], 'automatic_discount': ad, 'voucher_discount': vd, 'shipping': sh, 'total': tot
            })

    def test_invalid_eligible(self):
        bad_rows = [
            {'id': 'V1', 'subtotal': 500_000, 'shipping': 0, 'eligible': -1},
            {'id': 'V2', 'subtotal': 500_000, 'shipping': 0, 'eligible': 500_001},
            {'id': 'V3', 'subtotal': 500_000, 'shipping': 0, 'eligible': True},
            {'id': 'V4', 'subtotal': 500_000, 'shipping': 0, 'eligible': 100.0},
            {'id': 'V5', 'subtotal': 500_000, 'shipping': 0, 'eligible': '100'},
            {'id': 'V6', 'subtotal': 500_000, 'shipping': 0, 'eligible': None},
            {'id': 'V7', 'subtotal': 500_000, 'shipping': 0},
        ]
        for row in bad_rows:
            self.assertEqual(pay_v2.solve(row), {'id': row['id'], 'error': 'INVALID_INPUT'})


if __name__ == '__main__':
    unittest.main()
