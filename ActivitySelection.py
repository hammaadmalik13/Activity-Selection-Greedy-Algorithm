def activity_selection(start, finish):
    # Combine start and finish times and sort by finish time
    activities = list(zip(start, finish))
    activities.sort(key=lambda x: x[1])

    selected_activities = []
    
    # Select the first activity
    last_finish = activities[0][1]
    selected_activities.append(activities[0])

    # Select remaining activities
    for i in range(1, len(activities)):
        if activities[i][0] >= last_finish:
            selected_activities.append(activities[i])
            last_finish = activities[i][1]

    return selected_activities


# Sample input
start_times = [1, 3, 0, 5, 8, 5]
finish_times = [2, 4, 6, 7, 9, 9]

# Function call
result = activity_selection(start_times, finish_times)

# Output
print("Selected activities (start, finish):")
for activity in result:
    print(activity)
