"""Sistema de Gestão de Equipamentos com OOP — Projeto 2, Técnicas de Programação.

⚠️ Restrições desta atividade:
- Use o que foi visto na Etapa 2: classes, herança, super(), métodos especiais,
  encapsulamento
- NÃO altere as assinaturas de métodos/classes já fornecidas
- Documente no diário de bordo qualquer uso de IA nesta atividade
"""


class Equipamento:
    """Classe base para equipamentos monitorados."""

    total_criados = 0

    def __init__(self, codigo: str, nome: str):
        self.codigo = codigo
        self.nome = nome
        self._leituras = []
        Equipamento.total_criados += 1

    def registrar_leitura(self, valor: float) -> None:
        """Adiciona uma leitura ao histórico do equipamento."""
        self._leituras.append(valor)

    def media_leituras(self) -> float:
        """Retorna a média das leituras registradas (0.0 se não houver nenhuma)."""
        if not self._leituras:
            return 0.0
        return sum(self._leituras) / len(self._leituras)

    def __str__(self):
        return f"{self.codigo} - {self.nome}"

    def __repr__(self):
        return f"{type(self).__name__}(codigo={self.codigo!r}, nome={self.nome!r})"

    def __eq__(self, outro):
        if not isinstance(outro, Equipamento):
            return NotImplemented
        return self.codigo == outro.codigo

    def __len__(self):
        return len(self._leituras)


class SensorTemperatura(Equipamento):
    """Equipamento especializado em leituras de temperatura, em °C."""

    def __init__(self, codigo: str, nome: str, limite_maximo: float = 100.0):
        super().__init__(codigo, nome)
        self.limite_maximo = limite_maximo

    def registrar_leitura(self, valor: float) -> None:
        """Sobrescreve para validar contra o limite máximo antes de registrar."""
        if valor > self.limite_maximo:
            raise ValueError(f"Leitura de {valor} °C excede o limite de {self.limite_maximo} °C.")
        super().registrar_leitura(valor)

    def __str__(self):
        return f"{super().__str__()} (limite de {self.limite_maximo} °C)"


class GestorEquipamentos:
    """Gerencia uma coleção de equipamentos — composição."""

    def __init__(self):
        self._equipamentos = []

    def adicionar(self, equipamento: Equipamento) -> None:
        """Adiciona um equipamento à coleção, evitando códigos duplicados."""
        if equipamento in self._equipamentos:
            raise ValueError(f"Código já cadastrado: {equipamento.codigo}")
        self._equipamentos.append(equipamento)

    def buscar(self, codigo: str) -> Equipamento:
        """Retorna o equipamento pelo código, ou lança ValueError se não existir."""
        for equipamento in self._equipamentos:
            if equipamento.codigo == codigo:
                return equipamento
        raise ValueError(f"Equipamento não encontrado: {codigo}")

    def __len__(self):
        return len(self._equipamentos)

    def __str__(self):
        return f"Equipamentos cadastrados: {len(self)}"
