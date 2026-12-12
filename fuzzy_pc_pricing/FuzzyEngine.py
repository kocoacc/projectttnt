"""
Module Máy Suy Diễn Mamdani & Giải Mờ Trọng Tâm (COG) - TQ Minh
"""

from typing import Dict, List, Tuple
from MembershipFunction import MembershipFunction


class FuzzyVariable:
    """Quản lý biến ngôn ngữ và danh sách các tập mờ con."""

    def __init__(self, name: str, min_val: float, max_val: float, unit: str = ""):
        self.name = name
        self.min_val = float(min_val)
        self.max_val = float(max_val)
        self.unit = unit
        self.terms: Dict[str, MembershipFunction] = {}

    def add_term(self, term_name: str, mf: MembershipFunction) -> None:
        self.terms[term_name] = mf

    def fuzzify(self, x: float) -> Dict[str, float]:
        clamped_x = max(self.min_val, min(self.max_val, float(x)))
        return {term: mf.compute(clamped_x) for term, mf in self.terms.items()}


class FuzzyRule:
    """Luật mờ dạng: IF (x1 is A1) AND (x2 is A2) THEN (y is C)."""

    def __init__(self, rule_id: int, antecedents: Dict[str, str], consequent: str, description: str = ""):
        self.rule_id = rule_id
        self.antecedents = antecedents
        self.consequent = consequent
        self.description = description

    def evaluate(self, fuzzified_inputs: Dict[str, Dict[str, float]]) -> float:
        degrees = [fuzzified_inputs.get(var, {}).get(term, 0.0) for var, term in self.antecedents.items()]
        return min(degrees) if degrees else 0.0


class MamdaniInferenceEngine:
    """Máy suy diễn Mamdani thuần Python kèm giải mờ điểm trọng tâm COG."""

    def __init__(self):
        self.input_vars: Dict[str, FuzzyVariable] = {}
        self.output_var: FuzzyVariable = None
        self.rules: List[FuzzyRule] = []

    def add_input_variable(self, var: FuzzyVariable) -> None:
        self.input_vars[var.name] = var

    def set_output_variable(self, var: FuzzyVariable) -> None:
        self.output_var = var

    def add_rule(self, rule: FuzzyRule) -> None:
        self.rules.append(rule)

    def infer(
        self, raw_inputs: Dict[str, float], num_samples: int = 500
    ) -> Tuple[float, Dict[int, Tuple[float, str, str]], List[float], List[float]]:
        # 1. Mờ hóa (Fuzzification)
        fuzzified = {
            v_name: var.fuzzify(raw_inputs.get(v_name, var.min_val))
            for v_name, var in self.input_vars.items()
        }

        # 2. Đánh giá tiền đề bằng T-norm Min
        active_rules: Dict[int, Tuple[float, str, str]] = {}
        rule_outputs: List[Tuple[float, str]] = []
        for rule in self.rules:
            alpha = rule.evaluate(fuzzified)
            if alpha > 0.0:
                active_rules[rule.rule_id] = (alpha, rule.consequent, rule.description)
                rule_outputs.append((alpha, rule.consequent))

        # 3. Rời rạc hóa không gian đầu ra
        y_min = self.output_var.min_val
        y_max = self.output_var.max_val
        step = (y_max - y_min) / (num_samples - 1)
        y_samples = [y_min + i * step for i in range(num_samples)]

        # 4. Cắt đỉnh Mamdani Min-clipping & Hợp S-norm Max
        aggregated_mu: List[float] = []
        for y in y_samples:
            clipped_vals = [min(alpha, self.output_var.terms[cons].compute(y)) for alpha, cons in rule_outputs]
            aggregated_mu.append(max(clipped_vals) if clipped_vals else 0.0)

        # 5. Giải mờ Điểm trọng tâm (Center of Gravity - COG)
        numerator = sum(y * mu for y, mu in zip(y_samples, aggregated_mu))
        denominator = sum(aggregated_mu)
        crisp_output = 50.0 if denominator == 0.0 else (numerator / denominator)

        return crisp_output, active_rules, y_samples, aggregated_mu
