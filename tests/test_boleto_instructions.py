import json
import unittest
from datetime import date

from py_cnab_api_client.banks.sicredi import SicrediAdapter
from py_cnab_api_client.models.boleto import Boleto


class BoletoInstructionsTests(unittest.TestCase):
    def setUp(self):
        self.boleto = Boleto(
            valor="200.00",
            cedente="Aeroclube",
            documento_cedente="12345678000199",
            sacado="Associado",
            sacado_documento="12345678901",
            agencia="0165",
            conta_corrente="12345",
            convenio="00623",
            data_vencimento=date(2026, 12, 10),
            nosso_numero="12345",
            posto="02",
            instrucoes="Anuidade referente ao ano de 2026.",
        )

    def test_sicredi_adapter_serializes_boleto_instructions(self):
        formatted_boleto = json.loads(SicrediAdapter().format_boleto(self.boleto))

        self.assertEqual(formatted_boleto["instrucoes"], "Anuidade referente ao ano de 2026.")

    def test_instructions_are_optional(self):
        boleto_data = self.boleto.model_dump(exclude={"instrucoes"})
        boleto_without_instructions = Boleto(**boleto_data)

        self.assertIsNone(boleto_without_instructions.instrucoes)
