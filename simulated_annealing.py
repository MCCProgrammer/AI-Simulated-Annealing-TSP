import math
import random
import time

def simulated_annealing(problem, decay, initial_temperature, create_initial_solution,
                        n_iter, var_n_iter, neighbor, stopping_criterion):
    """
    Generic Simulated Annealing Algorithm (Problem-Independent) with Statistics
    """
    # Initialize statistics
    start_time = time.time()
    current = create_initial_solution(problem)
    best = current
    t = initial_temperature(problem)
    
    # Statistics tracking
    initial_temp = t
    initial_cost = problem.cost(current)
    total_iterations = 0
    temperature_changes = 0
    accepted_moves = 0
    rejected_moves = 0

    while True:
        for i in range(n_iter):
            next_state = neighbor(current)
            d = problem.cost(next_state) - problem.cost(current)

            if d < 0:
                current = next_state
                accepted_moves += 1
                if problem.cost(current) < problem.cost(best):
                    best = current
            else:
                if random.random() < math.exp(-d / t):
                    current = next_state
                    accepted_moves += 1
                else:
                    rejected_moves += 1
            
            total_iterations += 1

        temperature_changes += 1
        
        if stopping_criterion(t, n_iter, current, best):
            end_time = time.time()
            
            # Calculate final statistics
            final_temp = t
            final_cost = problem.cost(current)
            best_cost = problem.cost(best)
            runtime = end_time - start_time
            
            # Create statistics dictionary
            statistics = {
                'runtime': runtime,
                'initial_temperature': initial_temp,
                'final_temperature': final_temp,
                'temperature_changes': temperature_changes,
                'total_iterations': total_iterations,
                'accepted_moves': accepted_moves,
                'rejected_moves': rejected_moves,
                'initial_cost': initial_cost,
                'final_cost': final_cost,
                'best_cost': best_cost,
                'acceptance_rate': accepted_moves / (accepted_moves + rejected_moves) if (accepted_moves + rejected_moves) > 0 else 0
            }
            
            return best, statistics

        n_iter = var_n_iter(n_iter)
        t = decay(t)
