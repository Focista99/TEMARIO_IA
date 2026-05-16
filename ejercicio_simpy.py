import simpy
# ── EXAMPLE 1: Simple generator process ──────────────────────────────────────
def car(env):
    while True:
        print(f't = {env.now}: Parking (5u)')
        yield env.timeout(5)
        print(f't = {env.now}: Driving (2u)')   # FIX: added missing 'f' prefix
        yield env.timeout(2)


# ── EXAMPLE 2: Class-based process ───────────────────────────────────────────
class ElectricCar:
    def __init__(self, env):
        self.env = env
        self.action = env.process(self.run())

    def run(self):
        while True:
            yield self.env.process(self.charge(5))
            yield self.env.timeout(2)

    def charge(self, duration):
        yield self.env.timeout(duration)
        print(f't = {self.env.now}: Charge complete')


# ── EXAMPLE 3: Interruptible process ─────────────────────────────────────────
class InterruptibleCar:
    def __init__(self, env):
        self.env = env
        self.action = env.process(self.run())

    def run(self):
        while True:
            try:
                yield self.env.process(self.charge(5))
                yield self.env.timeout(2)
            except simpy.Interrupt:
                print(f't = {self.env.now}: INTERRUPTED')
                yield self.env.timeout(2)

    def charge(self, duration):
        yield self.env.timeout(duration)


def driver(env, car_obj):
    yield env.timeout(3)
    car_obj.action.interrupt()


# ── EXAMPLE 4: Shared resource (charging station) ────────────────────────────
def car_with_bcs(env, name, bcs, t_arrival, t_charge):
    yield env.timeout(t_arrival)
    print(f't = {env.now}: {name} arrives and requests charger')
    with bcs.request() as req:          
        yield req                       
        print(f't = {env.now}: {name} starts charging')
        yield env.timeout(t_charge)
        print(f't = {env.now}: {name} leaves')


# ── MAIN ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":

    # Example 1
    print("─── Example 1 ───")
    env1 = simpy.Environment()
    env1.process(car(env1))
    env1.run(until=15)

    # Example 2
    print("\n─── Example 2 ───")
    env2 = simpy.Environment()
    ElectricCar(env2)
    env2.run(until=15)

    # Example 3 — FIX: was never executed
    print("\n─── Example 3 ───")
    env3 =  simpy.Environment()
    icar = InterruptibleCar(env3)
    env3.process(driver(env3, icar))
    env3.run(until=15)

    # Example 4
    print("\n─── Example 4 ───")
    env4 = simpy.Environment()
    bcs = simpy.Resource(env4, capacity=2)
    for name, t_arr, t_chg in [('A', 0, 5), ('B', 1, 5), ('C', 2, 5), ('D', 3, 5)]:
        env4.process(car_with_bcs(env4, name, bcs, t_arr, t_chg))
    env4.run()