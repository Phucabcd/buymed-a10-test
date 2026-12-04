from starter import solve

# --- Discount: subtotal > 600000 ---

def test_no_discount_at_600000():
    r = solve({'id': 'A', 'subtotal': 600000, 'shipping': 30000})
    assert r['automatic_discount'] == 0
    assert r['total'] == 630000

def test_discount_just_above_600000():
    r = solve({'id': 'A', 'subtotal': 600001, 'shipping': 30000})
    assert r['automatic_discount'] == 48000
    assert r['total'] == 582001

def test_discount_normal():
    r = solve({'id': 'A', 'subtotal': 700000, 'shipping': 30000})
    assert r['automatic_discount'] == 56000
    assert r['total'] == 674000

def test_discount_floored():
    r = solve({'id': 'A', 'subtotal': 612345, 'shipping': 30000})
    assert r['automatic_discount'] == 48987

def test_discount_capped_at_115000():
    r = solve({'id': 'A', 'subtotal': 1500000, 'shipping': 30000})
    assert r['automatic_discount'] == 115000


# --- Free shipping: subtotal >= 1200000 ---

def test_no_freeship_below_1200000():
    r = solve({'id': 'A', 'subtotal': 1199999, 'shipping': 30000})
    assert r['shipping'] == 30000
    assert r['total'] == 1134000

def test_freeship_at_1200000():
    r = solve({'id': 'A', 'subtotal': 1200000, 'shipping': 30000})
    assert r['shipping'] == 0
    assert r['automatic_discount'] == 96000
    assert r['total'] == 1104000


# --- Validation: INVALID_INPUT ---

def test_string_subtotal():
    r = solve({'id': 'B', 'subtotal': '700000', 'shipping': 30000})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_bool_subtotal():
    r = solve({'id': 'B', 'subtotal': True, 'shipping': 30000})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_decimal_subtotal():
    r = solve({'id': 'B', 'subtotal': 700000.5, 'shipping': 30000})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_null_subtotal():
    r = solve({'id': 'B', 'subtotal': None, 'shipping': 30000})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_negative_subtotal():
    r = solve({'id': 'B', 'subtotal': -1, 'shipping': 30000})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_over_max_subtotal():
    r = solve({'id': 'B', 'subtotal': 1000000001, 'shipping': 30000})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_missing_subtotal():
    r = solve({'id': 'B', 'shipping': 30000})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_invalid_shipping():
    r = solve({'id': 'B', 'subtotal': 700000, 'shipping': 'fast'})
    assert r == {'id': 'B', 'error': 'INVALID_INPUT'}

def test_extra_field_ignored():
    r = solve({'id': 'A', 'subtotal': 100, 'shipping': 50, 'note': 'abc'})
    assert r['total'] == 150