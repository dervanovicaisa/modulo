import unittest

import app


class CalculatorRoutesTestCase(unittest.TestCase):
    def setUp(self):
        app.app.config.update(TESTING=True)
        self.client = app.app.test_client()

    def post(self, path, **values):
        return self.client.post(path, data=values)

    def assert_result(self, response, expected):
        self.assertEqual(response.status_code, 200)
        self.assertIn(f'class="result-value" role="status">{expected}</p>'.encode(), response.data)

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Kalkulator modularne aritmetike".encode(), response.data)

    def test_selecting_an_operation_shows_the_matching_form(self):
        response = self.client.get("/?tool=kongruencija")
        self.assertIn(b'action="/kongruencija#unos"', response.data)
        self.assertIn(b'value="kongruencija" selected', response.data)
        self.assertIn(b'id="kongruencija-num1"', response.data)
        self.assertNotIn(b'id="modadd-num1"', response.data)

    def test_unknown_operation_uses_the_default_form(self):
        response = self.client.get("/?tool=unknown")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'action="/modadd#unos"', response.data)

    def test_validation_error_preserves_selected_operation_and_values(self):
        response = self.post("/modsub", num1="-2", num2="3", mod="0")
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'action="/modsub#unos"', response.data)
        self.assertIn(b'value="-2"', response.data)
        self.assertIn(b'value="0"', response.data)
        self.assertIn(b'role="alert"', response.data)

    def test_modular_operations_support_negative_values(self):
        self.assert_result(
            self.post("/modadd", num1="-2", num2="3", mod="5"),
            "1",
        )
        self.assert_result(
            self.post("/modsub", num1="2", num2="5", mod="7"),
            "4",
        )
        self.assert_result(
            self.post("/modmul", num1="-3", num2="4", mod="7"),
            "2",
        )

    def test_modular_operation_rejects_nonpositive_modulus(self):
        response = self.post("/modadd", num1="1", num2="2", mod="0")
        self.assertEqual(response.status_code, 400)
        self.assertIn("Modul mora biti pozitivan".encode(), response.data)

    def test_missing_and_noninteger_values_show_validation_error(self):
        missing = self.post("/nzd", num1="5")
        malformed = self.post("/nzd", num1="five", num2="2")
        self.assertEqual(missing.status_code, 400)
        self.assertEqual(malformed.status_code, 400)
        self.assertIn('role="alert"'.encode(), missing.data)

    def test_gcd_and_lcm_handle_zero_and_negative_values(self):
        self.assert_result(self.post("/nzd", num1="-24", num2="18"), "6")
        self.assert_result(self.post("/nzs", num1="0", num2="5"), "0")
        self.assert_result(self.post("/nzs", num1="-6", num2="8"), "24")

    def test_euler_totient_is_correct_and_bounded(self):
        self.assert_result(self.post("/euler", num1="1"), "1")
        self.assert_result(self.post("/euler", num1="36"), "12")
        response = self.post("/euler", num1="1000000000001")
        self.assertEqual(response.status_code, 400)
        self.assertIn("mora biti između".encode(), response.data)

    def test_modular_inverse_handles_success_and_no_inverse(self):
        self.assert_result(self.post("/inverse", num1="3", mod="11"), "4")
        response = self.post("/inverse", num1="2", mod="4")
        self.assert_result(
            response,
            "Broj nema inverzni element za ovaj modul (NZD nije 1).",
        )
        self.assertEqual(self.post("/inverse", num1="2", mod="0").status_code, 400)

    def test_linear_congruence_returns_solution_class_or_no_solution(self):
        self.assert_result(
            self.post("/kongruencija", num1="3", num2="2", mod="7"),
            "x ≡ 3 (mod 7)",
        )
        self.assert_result(
            self.post("/kongruencija", num1="4", num2="8", mod="12"),
            "x ≡ 2 (mod 3)",
        )
        self.assert_result(
            self.post("/kongruencija", num1="2", num2="1", mod="4"),
            "Nema rešenja za unete vrednosti.",
        )

    def test_bezout_identity_is_valid_for_negative_inputs(self):
        response = self.post("/blankship", num1="-30", num2="21")
        self.assertEqual(response.status_code, 200)
        self.assertIn("3 = (2) × -30 + (3) × 21".encode(), response.data)

    def test_oversized_integer_is_rejected(self):
        response = self.post("/nzd", num1="9" * 257, num2="1")
        self.assertEqual(response.status_code, 400)
        self.assertIn("najviše 256 cifara".encode(), response.data)


if __name__ == "__main__":
    unittest.main()
