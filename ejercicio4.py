import numpy as np 
import skfuzzy as fuzz 
from skfuzzy import control as ctrl 
import matplotlib.pyplot as plt 


class IrrigationCalculator: 
    def __init__(self):
        """Initializes the fuzzy logic system for calculating irrigation levels based on humidity and temperature.
        """
        self.humidity = ctrl.Antecedent(np.arange(0,101,1), "humidity")
        self.temperature = ctrl.Antecedent(np.arange(0,46,1), "temperature")
        self.irrigation = ctrl.Consequent(np.arange(0,11,1), "irrigation")

        self.humidity.automf(3)
        self.temperature.automf(3)

        self.irrigation["low"] = fuzz.trimf(self.irrigation.universe, [0,0,3])
        self.irrigation["medium"] = fuzz.trimf(self.irrigation.universe, [0,3,7])
        self.irrigation["high"] = fuzz.trimf(self.irrigation.universe, [3,7,10])

        rule1 = ctrl.Rule(self.humidity["poor"] & self.temperature["good"], self.irrigation["high"])
        rule2 = ctrl.Rule(self.humidity["good"], self.irrigation["low"])
        rule3 = ctrl.Rule(self.humidity["average"], self.irrigation["medium"])

        self.ctrl = ctrl.ControlSystem([rule1,rule2,rule3])

    def calculate_irrigation(self, humidity_level, temperature_level): 
        """Calculates the irrigation level based on the given humidity and temperature levels using the fuzzy logic system.

        Args:
            humidity_level (_type_): _description_
            temperature_level (_type_): _description_

        Returns:
            _type_: _description_
        """
        sim = ctrl.ControlSystemSimulation(self.ctrl)
        sim.input["humidity"] = humidity_level
        sim.input["temperature"] = temperature_level
        sim.compute()
        return sim.output["irrigation"]
    
    def visualize(self): 
        """ Visualizes the membership functions for humidity, temperature, and irrigation levels using Matplotlib.
        """
        self.humidity.view()
        self.temperature.view()
        self.irrigation.view()
        plt.show()

        

if __name__ == "__main__": 
    calculator = IrrigationCalculator()
    irrigation1 = calculator.calculate_irrigation(15,35)
    irrigation2 = calculator.calculate_irrigation(80,18)
    irrigation3 = calculator.calculate_irrigation(50,25)
    print(f"Irrigation level 1: {round(irrigation1,2)} liters")
    print(f"Irrigation level 2: {round(irrigation2,2)} liters")
    print(f"Irrigation level 3: {round(irrigation3,2)} liters")
    calculator.visualize()



