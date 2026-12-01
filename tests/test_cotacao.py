import unittest
from unittest.mock import Mock, patch

from cotacao import pegar_cotacao


class TestCotacao(unittest.TestCase):
    @patch("requests.get")
    def test_retorna_bid_da_moeda(self, get):
        response = Mock()
        response.json.return_value = {"USDBRL": {"bid": "5.10"}}
        get.return_value = response

        self.assertEqual(pegar_cotacao("USD"), "5.10")
        get.assert_called_once_with(
            "https://economia.awesomeapi.com.br/last/USD-BRL", timeout=10
        )

    @patch("requests.get", side_effect=Exception("falha de rede"))
    def test_retorna_mensagem_para_falha(self, get):
        self.assertIn("Moeda inválida", pegar_cotacao("XXX"))


if __name__ == "__main__":
    unittest.main()
