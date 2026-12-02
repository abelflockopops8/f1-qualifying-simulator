"""Formula 1 qualifying tutorial - CSC1F001.

Ten progressive exercises using lists, dictionaries, loops and functions.
The example session uses six drivers rather than the full F1 field.
"""

DRIVERS = ["VER", "LEC", "HAM", "NOR", "PIA", "RUS"]

LAPS = [
    ["VER", 81.4, "SOFT"],
    ["LEC", 82.1, "MEDIUM"],
    ["HAM", 83.0, "SOFT"],
    ["NOR", 81.8, "SOFT"],
    ["PIA", 82.5, "HARD"],
    ["RUS", 82.0, "MEDIUM"],
    ["VER", 80.9, "SOFT"],
    ["LEC", 81.6, "SOFT"],
    ["HAM", 82.4, "MEDIUM"],
    ["NOR", 81.2, "SOFT"],
    ["PIA", 81.9, "SOFT"],
    ["RUS", 81.7, "SOFT"]
]

SESSIONS = {
    "Q1": [
        ["VER", 81.4, "SOFT"],
        ["LEC", 82.1, "MEDIUM"],
        ["HAM", 83.0, "SOFT"],
        ["NOR", 81.8, "SOFT"],
        ["PIA", 82.5, "HARD"],
        ["RUS", 82.0, "MEDIUM"]
    ],
    "Q2": [
        ["VER", 80.9, "SOFT"],
        ["LEC", 81.6, "SOFT"],
        ["NOR", 81.2, "SOFT"],
        ["RUS", 81.7, "SOFT"]
    ],
    "Q3": [
        ["VER", 80.5, "SOFT"],
        ["LEC", 81.0, "SOFT"],
        ["NOR", 80.8, "SOFT"]
    ]
}


def count_laps(laps, driver):
    """Return the number of laps recorded by a driver."""
    count = 0
    for lap in laps:
        if lap[0] == driver:
            count += 1
    return count


def fastest_lap(laps, driver):
    """Return a driver's fastest lap, or None if they have no lap."""
    best = None
    for lap in laps:
        if lap[0] == driver:
            if best is None or lap[1] < best:
                best = lap[1]
    return best


def filter_tires(laps, compound):
    """Return a new list with only the laps on the given compound."""
    result = []
    for lap in laps:
        if lap[2] == compound:
            result.append(lap[:])
    return result


def build_results(laps, drivers):
    """Associate every requested driver with their lap times."""
    result = {}
    for driver in drivers:
        result[driver] = []
    for lap in laps:
        if lap[0] in result:
            result[lap[0]].append(lap[1])
    return result


def classify_drivers(results):
    """Return (driver, best_time) pairs, fastest first, then alphabetically."""
    classification = []
    for driver in results:
        if len(results[driver]) > 0:
            best = min(results[driver])
            classification.append((driver, best))
    classification.sort(key=lambda pair: (pair[1], pair[0]))
    return classification


def q1_elimination(laps, drivers):
    """Return (four qualifiers, eliminated drivers), in lap-time order."""
    results = build_results(laps, drivers)
    classification = classify_drivers(results)
    qualified = []
    eliminated = []
    for i in range(len(classification)):
        driver = classification[i][0]
        if i < 4:
            qualified.append(driver)
        else:
            eliminated.append(driver)
    return qualified, eliminated


def best_compounds(laps, drivers):
    """Return each recorded driver's best (compound, time) pair."""
    result = {}
    for driver in drivers:
        for lap in laps:
            if lap[0] == driver:
                if driver not in result or lap[1] < result[driver][1]:
                    result[driver] = (lap[2], lap[1])
    return result


def session_statistics(sessions, drivers):
    """Return each driver's fastest lap for each session entered."""
    result = {}
    for driver in drivers:
        result[driver] = {}
        for session in sessions:
            best = fastest_lap(sessions[session], driver)
            if best is not None:
                result[driver][session] = best
    return result


def starting_grid(sessions, drivers):
    """Grid: Q3 finishers, then Q2 eliminations, then Q1 eliminations."""
    q1 = classify_drivers(build_results(sessions["Q1"], drivers))
    q2 = classify_drivers(build_results(sessions["Q2"], drivers))
    q3 = classify_drivers(build_results(sessions["Q3"], drivers))

    grid = []
    for driver, time in q3:
        grid.append(driver)
    for driver, time in q2:
        if driver not in grid:
            grid.append(driver)
    for driver, time in q1:
        if driver not in grid:
            grid.append(driver)
    return grid


def qualifying_report(sessions, drivers):
    """Combine the qualifying results into a complete report dictionary."""
    grid = starting_grid(sessions, drivers)
    stats = session_statistics(sessions, drivers)

    q1 = classify_drivers(build_results(sessions["Q1"], drivers))
    q2 = classify_drivers(build_results(sessions["Q2"], drivers))
    q3 = classify_drivers(build_results(sessions["Q3"], drivers))

    q2_drivers = []
    q3_drivers = []
    for driver, time in q2:
        q2_drivers.append(driver)
    for driver, time in q3:
        q3_drivers.append(driver)

    eliminated_q1 = []
    for driver, time in q1:
        if driver not in q2_drivers:
            eliminated_q1.append(driver)

    eliminated_q2 = []
    for driver, time in q2:
        if driver not in q3_drivers:
            eliminated_q2.append(driver)

    fastest_laps = {}
    for driver in stats:
        times = list(stats[driver].values())
        if len(times) > 0:
            fastest_laps[driver] = min(times)

    most_improved = None
    largest_improvement = None
    for driver in sorted(drivers):
        if "Q1" in stats[driver] and "Q3" in stats[driver]:
            improvement = stats[driver]["Q1"] - stats[driver]["Q3"]
            if largest_improvement is None or improvement > largest_improvement:
                largest_improvement = improvement
                most_improved = driver

    pole_position = None
    if len(grid) > 0:
        pole_position = grid[0]

    return {
        "grid": grid,
        "pole_position": pole_position,
        "eliminated_q1": eliminated_q1,
        "eliminated_q2": eliminated_q2,
        "fastest_laps": fastest_laps,
        "most_improved": most_improved
    }


if __name__ == "__main__":
    print("Final starting grid:")
    grid = starting_grid(SESSIONS, DRIVERS)
    for i in range(len(grid)):
        print(i + 1, grid[i])
    print("\nComplete qualifying report:")
    print(qualifying_report(SESSIONS, DRIVERS))
