# List of student marks
mark = [75, 56, 53, 59, 85, 47, 69, 77, 81, 61, 63, 54, 58, 57, 74, 84, 94, 62, 79, 88]

# Basic analysis
total_students = len(mark)

if total_students == 0:
	print("No marks available to analyze.")
else:
	print("Student marks analysis")
 
	highest_mark = max(mark)
	lowest_mark = min(mark)
	total_sum = sum(mark)
	average_mark = total_sum / total_students

	passed_count = 0
	failed_count = 0
	perfect_count = 0
	for M in mark:
		if M >= 40:
			passed_count += 1
		else:				
			failed_count += 1
		if M == 100:
			perfect_count += 1

	pass_percentage = (passed_count / total_students) * 100

	print(f"Total students : {total_students}")
	print(f"Highest mark   : {highest_mark}")
	print(f"Lowest mark    : {lowest_mark}")
	print(f"Average mark   : {average_mark}")
	print(f"Passed (>=40)  : {passed_count}")
	print(f"Failed (<40)   : {failed_count}")
	print(f"Scored 100     : {perfect_count}")
	print(f"Pass percent   : {pass_percentage}%")

	asc = sorted(mark)
	desc = sorted(mark, reverse=True)
	print(f"Ascending order : {asc}")
	print(f"Descending order: {desc}")

	unique_sorted = sorted(set(mark))
	if len(unique_sorted) >= 2:
		second_lowest = unique_sorted[1]
		second_highest = unique_sorted[-2]
		print(f"Second lowest   : {second_lowest}")
		print(f"Second highest  : {second_highest}")
	else:
		print("Not enough distinct values to determine second highest/lowest.")

