import math
from fractions import Fraction

"""
Cross_multiply does only work for 3 Dimensional Vectors
"""

class Vektor:
    def __init__(self, elements: list, denominator: int = 1000):
        self.elements: list = elements
        self.denominator: int = denominator

    def __str__(self):
        result = ""
        for element in self.elements:
            result += str(element) + "\n"
        return result

    def squared(self) -> float:
        result = 0
        for element in [x**2 for x in self.elements]:
            result += element
        return result 

    def __iter__(self):
        for element in self.elements:
            yield element

    def __len__(self):
        return math.sqrt(self.squared())
    
    def nominated(self, length: float = 1) -> Vektor:
        """
        Returns the nominated Vektor of the desired lenght. 
        The default lenght is 1
        """
        result = self.elements.copy()
        for index, element in enumerate(result):
            result[index] = Fraction((length / self.__len__()) * element).limit_denominator(self.denominator)
        return Vektor(result)

    def __sub__(self, other: Vektor) -> Vektor:
        result = self.elements.copy()

        # substract Vektors elementwise: a1 - b1 = c1 etc.....
        for i, element in enumerate(result):
            result[i] = Fraction(element - other.elements[i]).limit_denominator(self.denominator)   

        return Vektor(result)
    
    def __add__(self, other: Vektor) -> Vektor:
        result = self.elements.copy()

        # add Vektors elementwise: a1 + b1 = c1 etc.....
        for i, element in enumerate(result):
            result[i] = Fraction(element + other.elements[i]).limit_denominator(self.denominator)   

        return Vektor(result)

    def __mul__(self, other: Vektor | float | int) -> Vektor:
        if isinstance(other, float) or isinstance(other, int):
            return Vektor([Fraction(element * other).limit_denominator(self.denominator) for element in self.elements])

        # multiplying elementwise
        elif isinstance(other, Vektor):
            result = []
            for index, element in enumerate(self.elements):
                result.append(Fraction(
                    element * other.elements[index]
                ).limit_denominator(self.denominator))
            return Vektor(result)

    def __truediv__(self, other: Vektor | float | int) -> Vektor:
        if isinstance(other, float) or isinstance(other, int):
            if other == 0:
                raise ZeroDivisionError(other)
            
            # Divide Vektor by constant
            return Vektor([Fraction(element / other).limit_denominator(self.denominator) for element in self.elements])
        
        elif isinstance(other, Vektor):
            for element in other:
                if element == 0:
                    raise ZeroDivisionError(other)
                
            # Divide Vektors: elementwise
            return Vektor([element / other.elements[index] for index, element in enumerate(self.elements)])
        
        raise ValueError(other)


    def cross_multiply(self, o: Vektor) -> Vektor:
        """
        Crossproduct only for R3
        """

        if not(len(self.elements) == 3 and len(o.elements) == 3):
            return
        
        n1 = Fraction(
            self.elements[1] * o.elements[2] - 
            self.elements[2] * o.elements[1]
        ).limit_denominator(self.denominator)
        
        n2 = Fraction(
            -1 * (self.elements[0] * o.elements[2] - 
            self.elements[2] * o.elements[0])
        ).limit_denominator(self.denominator)
        
        n3 = Fraction(
            self.elements[0] * o.elements[1] - 
            self.elements[1] * o.elements[0]
        ).limit_denominator(self.denominator)
        
        return Vektor([n1, n2, n3])


    def scalaric_multiply(self, o: Vektor) -> float | int:
        """
        a1 * b1 + a2 * b2 + a3 * b3 + ... + an * bn
        """
        multiplied = [Fraction(x * o.elements[i]).limit_denominator(self.denominator) for i, x in enumerate(self.elements)]
        result = 0
        for element in multiplied:
            result += element
        return result

    def angel(self, other: Vektor) -> Fraction:
        result = math.acos(self.scalaric_multiply(other) / (self.__len__() * other.__len__()))
        result = result * (180/math.pi)
        return Fraction(result).limit_denominator(self.denominator)

if __name__ == "__main__":
    a = Vektor([6,1,-4])
    b = Vektor([3,1,6])
    c = Vektor([1,2,2])
    d = Vektor([-3,2,6])

    M = a + ((b - a) / 2) 
    print(M)