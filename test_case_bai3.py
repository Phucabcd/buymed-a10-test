from starter_v2 import solve


# --- Hoi quy: eligible = subtotal thi giong v1 ---

def test_regression_sample_s3():
    r = solve({'id': 'S3', 'subtotal': 599999, 'shipping': 30000, 'eligible': 599999})
    assert r == {'id': 'S3', 'automatic_discount': 0, 'voucher_discount': 0,
                 'shipping': 30000, 'total': 629999}

def test_regression_discount():
    r = solve({'id': 'A', 'subtotal': 700000, 'shipping': 30000, 'eligible': 700000})
    assert r['automatic_discount'] == 56000
    assert r['total'] == 674000

def test_regression_cap_and_freeship():
    r = solve({'id': 'A', 'subtotal': 1500000, 'shipping': 30000, 'eligible': 1500000})
    assert r['automatic_discount'] == 115000
    assert r['shipping'] == 0
    assert r['total'] == 1385000


# --- eligible khac subtotal ---

def test_discount_on_eligible_not_subtotal():
    r = solve({'id': 'D1', 'subtotal': 1500000, 'shipping': 30000, 'eligible': 500000})
    assert r['automatic_discount'] == 0
    assert r['shipping'] == 0
    assert r['total'] == 1500000

def test_discount_partial_eligible():
    r = solve({'id': 'D2', 'subtotal': 700000, 'shipping': 30000, 'eligible': 650000})
    assert r['automatic_discount'] == 52000
    assert r['total'] == 678000

def test_eligible_at_threshold_no_discount():
    r = solve({'id': 'A', 'subtotal': 900000, 'shipping': 30000, 'eligible': 600000})
    assert r['automatic_discount'] == 0
    assert r['total'] == 930000

def test_eligible_above_threshold_discount():
    r = solve({'id': 'A', 'subtotal': 900000, 'shipping': 30000, 'eligible': 600001})
    assert r['automatic_discount'] == 48000
    assert r['total'] == 882000

def test_cap_applies_on_eligible():
    r = solve({'id': 'A', 'subtotal': 2000000, 'shipping': 30000, 'eligible': 1500000})
    assert r['automatic_discount'] == 115000
    assert r['shipping'] == 0
    assert r['total'] == 1885000


# --- Validation cua eligible ---

def test_eligible_greater_than_subtotal():
    r = solve({'id': 'B', 'subtotal': 700000, 'shipping': 30000, 'eligible': 700001})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_eligible_bool():
    r = solve({'id': 'B', 'subtotal': 700000, 'shipping': 30000, 'eligible': True})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_eligible_decimal():
    r = solve({'id': 'B', 'subtotal': 700000, 'shipping': 30000, 'eligible': 600000.5})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_eligible_string():
    r = solve({'id': 'B', 'subtotal': 700000, 'shipping': 30000, 'eligible': '600000'})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_eligible_negative():
    r = solve({'id': 'B', 'subtotal': 700000, 'shipping': 30000, 'eligible': -1})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_eligible_missing():
    r = solve({'id': 'B', 'subtotal': 700000, 'shipping': 30000})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}
