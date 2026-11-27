from Traffic import calculate_fine

def test_no_helmet():
    assert calculate_fine("No_Helmet") == 500

def test_signal_jumping():
    assert calculate_fine("Signal_Jumping") == 1000

def test_over_speeding():
    assert calculate_fine("Over_Speeding") == 1500

def test_invalid_violation():
    assert calculate_fine("Invalid") == 0