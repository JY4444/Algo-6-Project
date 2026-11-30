TSP project

This project compares a genetic algorithm with nearest neighbor.
Both use the same cities and show the route, distance, and runtime.

How to run it

Extract the ZIP and open a terminal in the Project-combined folder.
Install matplotlib with:
    python -m pip install -r requirements.txt

To enter your own cities:
    python tsp_interface.py

Enter how many cities you want, then their coordinates.
You can type 3,4 or 3 4. City numbers start at 0.
Pick the starting city using its number.
The program prints both routes and opens a graph. Close the graph when done.
It also saves the graph and results in custom_results.
Running it again replaces those saved files.

Example to try

Number of cities: 3
City 0: 3,4
City 1: 0,0
City 2: 4,3
Starting city: 1

Nearest neighbor should give 1 -> 0 -> 2 -> 1.
Cities 0 and 2 are both 5 units from city 1. It picks city 0 because
that city comes first in the input list.

The GA route is rearranged to start at the chosen city after it finishes.
This only changes where the closed route starts, not its distance.

Other commands

    python check_routes.py
Runs the tests for routes, ties, starting cities, and invalid input.

    python run_experiments.py
Runs both algorithms once for 10, 25, and 50 cities.
Saves the CSV and graphs in results. These files are replaced on each run.
Use the numbers and graphs from the same run. They are not averages.

    python tsp_combined.py
Runs the original comparisons and shows the route graphs.

If python does not work on Windows, try py instead.

Files

- tsp_combined.py: both algorithms
- tsp_interface.py: custom city input and route display
- check_routes.py: tests
- run_experiments.py: experiments and graphs
- tsp_project.py: older GA code, kept for reference
- REPORT_NOTES.txt: changes to include in the report
- evidence: test output, example run, and computer details

The included results were run in a hosted Linux environment, not on the
student computer. Input and saved graphs were checked, but the desktop
plot window still needs to be checked locally.
