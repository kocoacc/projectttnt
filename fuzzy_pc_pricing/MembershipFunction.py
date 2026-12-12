"""
Module Hàm Liên Thuộc (Membership Functions) - TQ Minh
Cài đặt thuần Python (From-scratch), không sử dụng thư viện ngoài.
"""


class MembershipFunction:
    """Lớp cơ sở trừu tượng cho các hàm liên thuộc."""

    def compute(self, x: float) -> float:
        raise NotImplementedError("Phải triển khai phương thức compute() trong lớp con.")


class TriangularMF(MembershipFunction):
    """Hàm liên thuộc Tam giác: Trimf(x; a, m, b)."""

    def __init__(self, a: float, m: float, b: float):
        assert a <= m <= b, f"Yêu cầu a <= m <= b, nhận được: a={a}, m={m}, b={b}"
        self.a = float(a)
        self.m = float(m)
        self.b = float(b)

    def compute(self, x: float) -> float:
        if x < self.a or x > self.b:
            return 0.0
        if x == self.m:
            return 1.0
        if self.a <= x < self.m:
            return (x - self.a) / (self.m - self.a) if self.m != self.a else 1.0
        if self.m < x <= self.b:
            return (self.b - x) / (self.b - self.m) if self.b != self.m else 1.0
        return 0.0

    def __repr__(self) -> str:
        return f"TriangularMF(a={self.a}, m={self.m}, b={self.b})"


class TrapezoidalMF(MembershipFunction):
    """
    Hàm liên thuộc Hình thang: Trapmf(x; a, b, c, d).
    Hỗ trợ chuẩn xác trường hợp vai trái (a == b) và vai phải (c == d).
    """

    def __init__(self, a: float, b: float, c: float, d: float):
        assert a <= b <= c <= d, f"Yêu cầu a <= b <= c <= d, nhận được: a={a}, b={b}, c={c}, d={d}"
        self.a = float(a)
        self.b = float(b)
        self.c = float(c)
        self.d = float(d)

    def compute(self, x: float) -> float:
        if x < self.a or x > self.d:
            return 0.0
        if self.a == self.b and x <= self.b:
            return 1.0
        if self.c == self.d and x >= self.c:
            return 1.0
        if self.b <= x <= self.c:
            return 1.0
        if self.a < x < self.b:
            return (x - self.a) / (self.b - self.a)
        if self.c < x < self.d:
            return (self.d - x) / (self.d - self.c)
        return 0.0

    def __repr__(self) -> str:
        return f"TrapezoidalMF(a={self.a}, b={self.b}, c={self.c}, d={self.d})"
