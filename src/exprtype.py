from itertools import product

class ExprType:
    pass

class TypeE(ExprType):
    def __init__(self):
        pass

    def __str__(self):
        return "e"

    def tex(self):
        return "e"
    
    def dom(self, de: set[str]):
        return de

class TypeT(ExprType):
    def __init__(self):
        pass

    def __str__(self):
        return "t"

    def tex(self):
        return "t"
    
    def dom(self, de: set[str]):
        return {True, False}

class FunType(ExprType):
    def __init__(self, sigma: ExprType, tau: ExprType):
        self.sigma = sigma
        self.tau = tau
    
    def __str__(self):
        return "⟨" + str(self.sigma) + "," + str(self.tau) + "⟩"

    def tex(self):
        return "\\langle" + self.sigma.tex() + "," + self.tau.tex() + "\\rangle"

    def dom(self, de: set[str]):
        return {
            frozenset(zip(list(self.sigma.dom(de)), values))
            for values in product(self.tau.dom(de), repeat=len(self.sigma.dom(de)))
        }
