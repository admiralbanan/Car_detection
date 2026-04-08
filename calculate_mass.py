def calculate_particle_mass(q: float, B: float, R: float, v: float) -> float:
    """
    Рассчитывает массу частицы, движущейся по окружности в магнитном поле.

    Основано на формуле: q * v * B = m * v^2 / R  =>  m = (q * B * R) / v

    Параметры:
    q (float): Заряд частицы (Кл)
    B (float): Индукция магнитного поля (Тл)
    R (float): Радиус траектории (м)
    v (float): Скорость частицы (м/с)

    Возвращает:
    float: Масса частицы (кг)
    """
    if v == 0:
        raise ValueError("Скорость частицы не может быть равна нулю.")

    return (q * B * R) / v

if __name__ == '__main__':
    # Test case 1: Positive values
    q = 1.6e-19
    B = 1.0
    R = 0.1
    v = 1e6
    expected_m = (q * B * R) / v
    m = calculate_particle_mass(q, B, R, v)
    print(f"Test 1 - Expected: {expected_m}, Got: {m}")
    assert abs(m - expected_m) < 1e-30, "Test 1 failed"

    # Test case 2: v = 0 should raise ValueError
    try:
        calculate_particle_mass(q, B, R, 0)
        assert False, "Test 2 failed: ValueError not raised"
    except ValueError as e:
        print(f"Test 2 - Caught expected ValueError: {e}")

    print("All tests passed!")
