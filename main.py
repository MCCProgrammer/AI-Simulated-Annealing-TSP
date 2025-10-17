import sys
import os
from DistanceMatrix import read_distance_matrix, show_distances, create_reduced_matrix, create_filter_matrix
from simulated_annealing import simulated_annealing
from solution import (TSPProblem, create_initial_solution, neighbor, 
                     initial_temperature, decay, var_n_iter, 
                     stopping_criterion, format_solution, calculate_tour_distance,
                     print_statistics)


def get_input_from_terminal():
    """Get city list from terminal input"""
    print("Enter cities separated by spaces (or 'quit' to exit):")
    while True:
        try:
            user_input = input("Cities: ").strip()
            if user_input.lower() in ['quit', 'exit', 'q']:
                return None
            if not user_input:
                print("Please enter at least one city.")
                continue
            
            cities = user_input.split()
            if len(cities) < 3:
                print("Please enter at least 3 cities for TSP.")
                continue
                
            return cities
        except KeyboardInterrupt:
            print("\nExiting...")
            return None
        except EOFError:
            return None


def get_input_from_file(filename):
    """Get city lists from file (each line = one example)"""
    if not os.path.exists(filename):
        print(f"File '{filename}' not found.")
        return []
    
    examples = []
    try:
        with open(filename, 'r') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line or line.startswith('#'):  # Skip empty lines and comments
                    continue
                
                cities = line.split()
                if len(cities) < 3:
                    print(f"Warning: Line {line_num} has less than 3 cities, skipping.")
                    continue
                
                examples.append({
                    'name': f"Line {line_num}",
                    'cities': cities
                })
        
        if not examples:
            print("No valid examples found in the file.")
            
        return examples
    except Exception as e:
        print(f"Error reading file: {e}")
        return []


def run_tsp_for_cities(cities, all_cities, all_distances, example_name="Example"):
    """Run TSP algorithm for a specific set of cities"""
    print(f"\n{'='*60}")
    print(f"{example_name}: {len(cities)} cities")
    print(f"Cities: {', '.join(cities)}")
    print('='*60)
    
    # Validate that all cities exist in the distance matrix
    invalid_cities = [city for city in cities if city not in all_cities]
    if invalid_cities:
        print(f"Error: The following cities are not found: {', '.join(invalid_cities)}")
        print(f"Available cities: {', '.join(all_cities)}")
        return None
    
    try:
        # Create reduced matrix for this example
        reduced_cities, reduced_dist = create_reduced_matrix((all_cities, all_distances), cities)
        problem = TSPProblem((reduced_cities, reduced_dist))
        
        # Run simulated annealing
        best, statistics = simulated_annealing(
            problem=problem,
            decay=decay,
            initial_temperature=initial_temperature,
            create_initial_solution=create_initial_solution,
            n_iter=200,
            var_n_iter=var_n_iter,
            neighbor=neighbor,
            stopping_criterion=stopping_criterion
        )
        
        # Display results
        print(f"Best solution: {best}")
        print(f"Best route: {format_solution(best, reduced_cities)}")
        print(f"Total cost: {problem.cost(best)} km")
        
        # Display statistics
        print_statistics(statistics)
        
        return {
            'solution': best,
            'cost': problem.cost(best),
            'statistics': statistics
        }
        
    except Exception as e:
        print(f"Error running TSP for {example_name}: {e}")
        return None


def run_predefined_examples(cities, dist):
    """Run the predefined examples (E1, E2, E3, E4)"""
    
    # Define test examples as specified in the requirements
    examples = {
        "E1": ["Atroeira", "Douro", "Pinhal", "Teixoso", "Ulgueira", "Vilar"],
        "E2": ["Cerdeira", "Douro", "Gonta", "Infantado", "Lourel", "Nelas", 
               "Oura", "Quebrada", "Roseiral", "Serra", "Teixoso", "Ulgueira"],
        "E3": ["Belmar", "Cerdeira", "Douro", "Encosta", "Freita", "Gonta", 
               "Horta", "Infantado", "Lourel", "Monte", "Nelas", "Oura", 
               "Pinhal", "Quebrada", "Roseiral", "Serra", "Teixoso", "Ulgueira"],
        "E4": cities  # All cities
    }
    
    print("Running predefined examples (E1, E2, E3, E4)...")
    print("These are the examples specified in the project requirements.")
    print()
    
    results = []
    
    for example_name, example_cities in examples.items():
        result = run_tsp_for_cities(
            example_cities, 
            cities, 
            dist, 
            f"{example_name} ({len(example_cities)} cities)"
        )
        if result:
            results.append((example_name, result))
    
    # Summary
    if results:
        print(f"\n{'='*60}")
        print("SUMMARY OF PREDEFINED EXAMPLES")
        print('='*60)
        for name, result in results:
            print(f"{name}: {result['cost']:.2f} km ({result['statistics']['runtime']:.3f}s, {result['statistics']['total_iterations']} iterations)")
    
    return results


def main():
    """Main function to run the simulated annealing algorithm on TSP"""
    
    # Read distance matrix from file
    cities, dist = read_distance_matrix("Distancias.txt")
    print(f"Loaded TSP problem with {len(cities)} cities")
    print(f"Available cities: {', '.join(cities)}")
    print()
    
    # Check command line arguments
    if len(sys.argv) > 1:
        # File input mode
        filename = sys.argv[1]
        print(f"Reading examples from file: {filename}")
        examples = get_input_from_file(filename)
        
        if examples:
            print(f"Found {len(examples)} examples in file.")
            results = []
            
            for example in examples:
                result = run_tsp_for_cities(
                    example['cities'], 
                    cities, 
                    dist, 
                    example['name']
                )
                if result:
                    results.append((example['name'], result))
            
            # Summary
            if results:
                print(f"\n{'='*60}")
                print("SUMMARY OF ALL EXAMPLES")
                print('='*60)
                for name, result in results:
                    print(f"{name}: {result['cost']:.2f} km ({result['statistics']['runtime']:.3f}s)")
        
    else:
        # Interactive terminal mode
        print("Interactive mode - Choose an option:")
        print("1. Enter cities manually")
        print("2. Run predefined examples (E1, E2, E3, E4)")
        print("3. Exit")
        print()
        
        while True:
            try:
                choice = input("Enter your choice (1, 2, or 3): ").strip()
                
                if choice == '1':
                    # Manual input mode
                    print("\nManual input mode:")
                    print("Available commands:")
                    print("  - Enter cities separated by spaces")
                    print("  - Type 'quit', 'exit', or 'q' to go back")
                    print("  - Type 'all' to run with all cities")
                    print()
                    
                    while True:
                        user_cities = get_input_from_terminal()
                        if user_cities is None:
                            break
                        
                        if user_cities == ['all']:
                            user_cities = cities
                            example_name = "All Cities"
                        else:
                            example_name = "User Input"
                        
                        result = run_tsp_for_cities(user_cities, cities, dist, example_name)
                        if result:
                            print(f"\nCompleted: {result['cost']:.2f} km in {result['statistics']['runtime']:.3f}s")
                    
                    # Return to main menu
                    print("\nReturning to main menu...")
                    print("Choose an option:")
                    print("1. Enter cities manually")
                    print("2. Run predefined examples (E1, E2, E3, E4)")
                    print("3. Exit")
                    print()
                    
                elif choice == '2':
                    # Run predefined examples
                    print()
                    run_predefined_examples(cities, dist)
                    print("\nReturning to main menu...")
                    print("Choose an option:")
                    print("1. Enter cities manually")
                    print("2. Run predefined examples (E1, E2, E3, E4)")
                    print("3. Exit")
                    print()
                    
                elif choice == '3':
                    print("Exiting...")
                    break
                    
                else:
                    print("Invalid choice. Please enter 1, 2, or 3.")
                    
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except EOFError:
                break


def test_examples():
    """Test the algorithm with the specified examples"""
    
    # Read full distance matrix
    cities, dist = read_distance_matrix("Distancias.txt")
    
    # Define test examples as specified in the requirements
    examples = {
        "E1": ["Atroeira", "Douro", "Pinhal", "Teixoso", "Ulgueira", "Vilar"],
        "E2": ["Cerdeira", "Douro", "Gonta", "Infantado", "Lourel", "Nelas", 
               "Oura", "Quebrada", "Roseiral", "Serra", "Teixoso", "Ulgueira"],
        "E3": ["Belmar", "Cerdeira", "Douro", "Encosta", "Freita", "Gonta", 
               "Horta", "Infantado", "Lourel", "Monte", "Nelas", "Oura", 
               "Pinhal", "Quebrada", "Roseiral", "Serra", "Teixoso", "Ulgueira"],
        "E4": cities  # All cities
    }
    
    for example_name, example_cities in examples.items():
        print(f"\n{'='*60}")
        print(f"TESTING {example_name}: {len(example_cities)} cities")
        print(f"Cities: {', '.join(example_cities)}")
        print('='*60)
        
        # Create reduced matrix for this example
        reduced_cities, reduced_dist = create_reduced_matrix((cities, dist), example_cities)
        problem = TSPProblem((reduced_cities, reduced_dist))
        
        # Run simulated annealing
        best, statistics = simulated_annealing(
            problem=problem,
            decay=decay,
            initial_temperature=initial_temperature,
            create_initial_solution=create_initial_solution,
            n_iter=200,
            var_n_iter=var_n_iter,
            neighbor=neighbor,
            stopping_criterion=stopping_criterion
        )
        
        # Display results
        print(f"Best solution: {best}")
        print(f"Best route: {format_solution(best, reduced_cities)}")
        print(f"Total cost: {problem.cost(best)} km")
        
        # Display statistics for this example
        print_statistics(statistics)


def search():
    """Demonstrate distance matrix operations"""
    dm = read_distance_matrix("Distancias.txt")
    print("[INFO] All distance matrix:")
    show_distances(dm)
    
    # Test with subset of cities
    dm = create_reduced_matrix(dm, ["Atroeira", "Douro", "Pinhal"])
    print("\n[INFO] Reduced matrix (Atroeira, Douro, Pinhal):")
    show_distances(dm)
    
    # Test with filter
    dm = create_filter_matrix(dm, "ADP")
    print("\n[INFO] Filtered matrix (A, D, P):")
    show_distances(dm)


if __name__ == "__main__":
    main()