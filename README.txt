TSP project

Keep all the files in the same folder.

Install matplotlib once:
python -m pip install -r requirements.txt

Run the demo:
python tsp_combined.py
Close each graph window to move to the next one.

Save the results and graphs for the slides:
python run_experiments.py
They go in the results folder. Running it again replaces the old results.

Run the basic checks:
python check_routes.py

If python doesn't work on Windows, try py instead.

Both algorithms use the same cities. We test 10, 25, and 50 cities, with
one run per size. The GA uses a population of 100, 200 generations, and
a mutation rate of 0.1. Seeds keep the maps and routes repeatable.

The runtime graphs use different scales. The theoretical graph shows
O(n^2) growth for both algorithms with the GA settings fixed. It isn't
another timing test. Neither algorithm guarantees the shortest route.
