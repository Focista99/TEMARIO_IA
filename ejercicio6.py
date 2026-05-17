import simpy 
import numpy as np

number_counters = 4 
arrival_average = 3 
service_min = 8 
service_max = 14 
sim_duration = 360 
random_seed = 67 

def passenger(env, name, counters, stats): 
    """Simulates a passenger arriving at the check-in counter.

    Args:
        env (_type_): The simulation environment.
        name (_type_): The name of the passenger.
        counters (_type_): The list of available counters.
        stats (_type_): The statistics dictionary.
    Yields:
        _type_: The process of the passenger being served at the counter.
    """
    arrival_time = env.now
    with counters.request() as req: 
        yield req
        
        wait_time = env.now - arrival_time

        service_time = np.random.uniform(service_min,service_max)
        yield env.timeout(service_time) 

        total_time = env.now - arrival_time
        stats["wait_time"].append(wait_time)
        stats["total_times"].append(total_time)
        stats["served"] += 1 

def arrival_generator(env, counters, stats): 
    """Simulates the arrival of passengers at the check-in counter.

    Args:
        env (_type_): The simulation environment.
        counters (_type_): The list of available counters.
        stats (_type_): The statistics dictionary.

    Yields:
        _type_: Passenger processes for each arriving passenger.
    """
    passenger_id = 0 
    while True: 
        inter_arrival = np.random.exponential(arrival_average)
        yield env.timeout(inter_arrival)

        if env.now < sim_duration: 
            passenger_id += 1 
            stats["arrived"] += 1 
            env.process(passenger(env, passenger_id, counters, stats))

if __name__ == "__main__": 
    np.random.seed(random_seed)
    env = simpy.Environment()
    counters = simpy.Resource(env, capacity=number_counters)
    stats = {
        "arrived": 0, 
        "served" : 0,
        "wait_time": [], 
        "total_times": []
    }
    env.process(arrival_generator(env,counters,stats))
    env.run(until=sim_duration)
    
    avg_wait = np.mean(stats["wait_time"])
    avg_total = np.mean(stats["total_times"])

    print("Airport check-in simulation results: ")
    print(f"Passenger arrived: {stats['arrived']}")
    print(f"Passenger fully served: {stats['served']}")
    print(f"Avg waiting time: {avg_wait:.2f}, min")
    print(f"Avg total time: {avg_total:.2f}, min")
