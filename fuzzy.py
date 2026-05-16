import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt


class TipCalculator:
    def __init__(self):
        """Initializes the fuzzy tip calculator with membership functions and rules."""
        #DEFINIMOS VARIABLES Y RANGOS
        # np.arange (no np.arrange) — el nombre correcto de la función de NumPy
        self.quality = ctrl.Antecedent(np.arange(0, 11, 1), "quality")
        self.service = ctrl.Antecedent(np.arange(0, 11, 1), "service")
        self.tip = ctrl.Consequent(np.arange(0, 26, 1), "tip")

        #DEFINIMOS TRIANGULOS DIFUSOS
        self.quality.automf(3)  #MALO, REGULAR O BUENO
        self.service.automf(3)  #MALO, REGULAR O BUENO

        #DEFINIMOS TRIANGULOS PARA LA PROPINA
        self.tip["low"] = fuzz.trimf(self.tip.universe, [0, 0, 13])
        self.tip["medium"] = fuzz.trimf(self.tip.universe, [0, 13, 25])
        self.tip["high"] = fuzz.trimf(self.tip.universe, [13, 25, 25])

        #DEFINIMOS LAS REGLAS
        # | en vez de "or" — con objetos difusos hay que usar el operador lógico difuso |
        # "average" — antes estaba escrito "avarage" (typo)
        rule1 = ctrl.Rule(self.quality["poor"] | self.service["poor"], self.tip["low"])
        rule2 = ctrl.Rule(self.service["average"], self.tip["medium"])
        rule3 = ctrl.Rule(self.quality["good"] | self.service["good"], self.tip["high"])

        self.ctrl = ctrl.ControlSystem([rule1, rule2, rule3])

    def calculate_tip(self, service_quality: float, food_quality: float) -> float:
        """Computes the tip percentage using fuzzy inference.

        Args:
            service_quality (float): Service quality score between 0 and 10.
            food_quality (float): Food quality score between 0 and 10.

        Returns:
            float: Recommended tip percentage.
        """
        # ControlSystemSimulation (no ControlSystem) — este ejecuta el sistema, el otro solo lo define
        sim = ctrl.ControlSystemSimulation(self.ctrl)
        #METES LOS VALORES
        sim.input["quality"] = food_quality
        sim.input["service"] = service_quality
        #MAGIA POTAGIA Y TE DEVUELVE EL TIP
        sim.compute()
        # sim.output["tip"] con corchetes (no paréntesis) — es un diccionario, no una función
        return sim.output["tip"]

    def visualize(self):
        """Displays the membership functions for all fuzzy variables."""
        self.quality.view()
        self.service.view()
        self.tip.view()
        plt.show()


if __name__ == "__main__":
    calculator = TipCalculator()
    tip = calculator.calculate_tip(service_quality=9.8, food_quality=6.5)
    print(f'Propina + {round(tip, 2)}%')  # Expected ~19.86%
    calculator.visualize()