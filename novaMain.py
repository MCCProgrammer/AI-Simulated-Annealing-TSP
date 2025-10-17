#!/usr/bin/env python3
"""
Simplified TSP Simulated Annealing - File Input Only
"""

import sys
import os
from DistanceMatrix import read_distance_matrix, create_reduced_matrix
from simulated_annealing import simulated_annealing
from solution import (TSPProblem, create_initial_solution, neighbor, 
                     initial_temperature, decay, var_n_iter, 
                     stopping_criterion, format_solution, print_statistics)


def run_tsp_example(cities, all_cities, all_distances, line_num):
    """Run TSP for one example"""
    print(f"\nLine {line_num}: {len(cities)} cities - {', '.join(cities)}")
    
    # Validate cities
    invalid = [c for c in cities if c not in all_cities]
    if invalid:
        print(f"Error: Invalid cities: {', '.join(invalid)}")
        return None
    
    try:
        # Create problem and run algorithm
        reduced_cities, reduced_dist = create_reduced_matrix((all_cities, all_distances), cities)
        problem = TSPProblem((reduced_cities, reduced_dist))
        
        best, stats = simulated_annealing(
            problem=problem, decay=decay, initial_temperature=initial_temperature,
            create_initial_solution=create_initial_solution, n_iter=200,
            var_n_iter=var_n_iter, neighbor=neighbor, stopping_criterion=stopping_criterion
        )
        
        print(f"Route: {format_solution(best, reduced_cities)}")
        print(f"Cost: {problem.cost(best):.2f} km")
        print_statistics(stats)
        
        return problem.cost(best), stats
        
    except Exception as e:
        print(f"Error: {e}")
        return None


def main():
    if len(sys.argv) != 2:
        print("Usage: python novaMain.py <filename>")
        sys.exit(1)
    
    filename = sys.argv[1]
    if not os.path.exists(filename):
        print(f"File '{filename}' not found.")
        sys.exit(1)
    
    # Load distance matrix
    cities, dist = read_distance_matrix("Distancias.txt")
    print(f"Loaded {len(cities)} cities")
    
    # Process file
    results = []
    with open(filename, 'r') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            
            cities_list = line.split()
            
            # Check if line contains "all" - use all cities
            if 'all' in cities_list:
                cities_list = cities
                print(f"Line {line_num}: Using ALL cities ({len(cities)} cities)")
            
            if len(cities_list) < 3:
                print(f"Line {line_num}: Skipped (need 3+ cities)")
                continue
            
            result = run_tsp_example(cities_list, cities, dist, line_num)
            if result:
                results.append(result)
    
    # Summary
    if results:
        total_cost = sum(cost for cost, _ in results)
        total_time = sum(stats['runtime'] for _, stats in results)
        print(f"\nSUMMARY: {len(results)} examples, {total_cost:.2f} km total, {total_time:.3f}s total")
    else:
        print("No valid examples processed.")


if __name__ == "__main__":
    main()
