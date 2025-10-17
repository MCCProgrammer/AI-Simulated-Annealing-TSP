import random
import math
from DistanceMatrix import distance


class TSPProblem:
    """
    Traveling Salesman Problem class that encapsulates the problem data and operations
    """
    
    def __init__(self, problem_data):
        """
        Initialize TSP problem with cities and distance matrix
        problem_data: tuple of (cities, distances)
        """
        self.cities, self.distances = problem_data
        self.n = len(self.cities)
    
    def cost(self, solution):
        """
        Calculate the total cost (distance) of a TSP solution
        solution: list representing the tour (permutation of city indices)
        """
        if not solution or len(solution) != self.n:
            return float('inf')
        
        total_cost = 0
        for i in range(len(solution)):
            current_city = solution[i]
            next_city = solution[(i + 1) % len(solution)]
            total_cost += distance((self.cities, self.distances), 
                                 self.cities[current_city], 
                                 self.cities[next_city])
        return total_cost
    
    def get_neighborhood_size(self):
        """Return the theoretical size of the neighborhood"""
        return self.n * (self.n - 1) // 2


def create_initial_solution(problem):
    """
    Create a random initial solution for TSP
    Returns a random permutation of city indices
    """
    solution = list(range(problem.n))
    random.shuffle(solution)
    return solution


def neighbor(solution):
    """
    Generate a neighbor solution using 2-opt move
    Randomly selects two non-consecutive positions and reverses the segment between them
    """
    n = len(solution)
    if n <= 3:
        return solution.copy()
    
    # Choose two random positions (non-consecutive)
    while True:
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)
        if abs(i - j) > 1 and not (i == 0 and j == n - 1) and not (j == 0 and i == n - 1):
            break
    
    # Ensure i < j
    if i > j:
        i, j = j, i
    
    # Create new solution by reversing segment between i and j
    new_solution = solution.copy()
    # Reverse the segment from i+1 to j
    new_solution[i+1:j+1] = reversed(new_solution[i+1:j+1])
    
    return new_solution


def initial_temperature(problem):
    """
    Calculate initial temperature based on problem characteristics
    Uses a heuristic based on the maximum possible cost difference
    """
    # Estimate maximum cost difference by sampling random solutions
    max_diff = 0
    for _ in range(100):
        sol1 = create_initial_solution(problem)
        sol2 = neighbor(sol1)
        diff = abs(problem.cost(sol2) - problem.cost(sol1))
        max_diff = max(max_diff, diff)
    
    # Set initial temperature so that solutions with max_diff difference 
    # have ~50% acceptance probability
    return max_diff / math.log(2)


def decay(temperature):
    """
    Geometric temperature decay function
    Tk = α * Tk-1 with α = 0.95
    """
    return 0.95 * temperature


def var_n_iter(current_iter):
    """
    Vary the number of iterations at each temperature
    Increase iterations slightly as temperature decreases
    """
    return int(current_iter * 1.02)


def stopping_criterion(temperature, n_iter, current, best):
    """
    Stopping criterion for simulated annealing
    Stop when temperature is very low or after many iterations
    """
    # Stop if temperature is very low
    if temperature < 0.01:
        return True
    
    # Stop if we've done too many iterations
    if n_iter > 10000:
        return True
    
    return False


def format_solution(solution, cities):
    """
    Format a solution for display
    """
    if not solution:
        return "Empty solution"
    
    route = [cities[i] for i in solution]
    return " -> ".join(route) + " -> " + cities[solution[0]]


def calculate_tour_distance(solution, problem):
    """
    Calculate and display detailed tour information
    """
    if not solution:
        return 0, []
    
    total_distance = 0
    tour_details = []
    
    for i in range(len(solution)):
        current_city_idx = solution[i]
        next_city_idx = solution[(i + 1) % len(solution)]
        
        current_city = problem.cities[current_city_idx]
        next_city = problem.cities[next_city_idx]
        
        segment_distance = distance((problem.cities, problem.distances), 
                                  current_city, next_city)
        total_distance += segment_distance
        
        tour_details.append(f"{current_city} -> {next_city}: {segment_distance} km")
    
    return total_distance, tour_details


def print_statistics(statistics):
    """
    Print formatted statistics from the simulated annealing algorithm
    """
    print("\n" + "="*60)
    print("SIMULATED ANNEALING STATISTICS")
    print("="*60)
    
    print(f"Runtime: {statistics['runtime']:.3f} seconds")
    print(f"Initial Temperature: {statistics['initial_temperature']:.3f}")
    print(f"Final Temperature: {statistics['final_temperature']:.6f}")
    print(f"Temperature Changes: {statistics['temperature_changes']}")
    print(f"Total Iterations: {statistics['total_iterations']:,}")
    print(f"Accepted Moves: {statistics['accepted_moves']:,}")
    print(f"Rejected Moves: {statistics['rejected_moves']:,}")
    print(f"Acceptance Rate: {statistics['acceptance_rate']:.3f}")
    print(f"Initial Cost: {statistics['initial_cost']:.2f} km")
    print(f"Final Cost: {statistics['final_cost']:.2f} km")
    print(f"Best Cost Found: {statistics['best_cost']:.2f} km")
    
    # Calculate improvement percentage
    if statistics['initial_cost'] > 0:
        improvement = ((statistics['initial_cost'] - statistics['best_cost']) / statistics['initial_cost']) * 100
        print(f"Improvement: {improvement:.2f}%")
    
    print("="*60)
