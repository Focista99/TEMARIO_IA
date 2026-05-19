import numpy as np 
import skfuzzy as fuzz 
from skfuzzy import control as ctrl 

class CalculatorFuzzy: 
    def __init__(self):
        #DEFINIMOS VARIABLES Y RANGOS
        self.humidity = ctrl.Antecedent(np.arange(0,101,1), "humidity")
        self.temperature = ctrl.Antecedent(np.arange(0,46,1), "temperature")
        self.irrigation = ctrl.Consequent(np.arange(0,11,1), "irrigation")

        #DEFINIMOS LOS TRIANGULOS DIFUSOS
        self.humidity.automf(3)
        self.temperature.automf(3)

        #DEFINIMOS TRIANGULOS PARA LA IRRIGACION 
        self.irrigation["low"] = fuzz.trimf(self.irrigation.universe, [0,0,3])
        self.irrigation["medium"] = fuzz.trimf(self.irrigation.universe, [0,3,7])
        self.irrigation["high"] = fuzz.trimf(self.irrigation.universe, [3,7,10])

        #DEFINIMOS LAS REGLAS:
        rule1 = ctrl.Rule(self.humidity["poor"] | self.temperature["poor"],
        self.irrigation["low"])
        rule2 = ctrl.Rule(self.humidity["good"],
        self.irrigation["low"])
        rule3 = ctrl.Rule(self.humidity["average"],
        self.irrigation["medium"])

        #Añadimos las reglas al sistema 
        self.ctrl = ctrl.ControlSystem([rule1, rule2, rule3])

    def calculate_irrigation(self,humidity_level, temperature_level): 
        sim = ctrl.ControlSystemSimulation(self.ctrl) #creamos la sim
        sim.input["humidity"] = humidity_level #metemos los inputs
        sim.input["temperature"] = temperature_level
        sim.compute() #magia
        return sim.output["irrigation"] # pedimos que retorne el output
    
    def visualize(self): 
        self.humidity.view() #Pedimos la observacion en una tabla de cada variable
        self.temperature.view()
        self.irrigation.view()

if __name__ == "__main__": 
    calculator = CalculatorFuzzy()
    irrigation1 = calculator.calculate_irrigation(15,35)
    irrigation2 = calculator.calculate_irrigation(80,18)
    irrigation3 = calculator.calculate_irrigation(50,25)

    print(f"Irrigation level 1: {round(irrigation1,2)} liters")
    print(f"Irrigation level 2: {round(irrigation2,2)} liters")
    print(f"Irrigation level 3: {round(irrigation3,2)} liters")
    calculator.visualize()
