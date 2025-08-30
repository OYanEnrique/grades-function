# Grades Function

def grades (*n, status = True):
	""" -> Function to analyze grades and statuses of multiple students. :param n: One or more student grades (accepts multiple). :param status: Optional value, indicating whether or not to add the status. :return: Dictionary with various information about the class status. """
	
	r = {}
	r['total'] = len(n)
	r['greater'] = max(n)
	r['lower'] = min(n)
	r['average'] = sum(n) / len(n)
	
	if status:
		if r['average'] > 7:
			print('Good')
			r['status'] = 'Good'
		if r['average'] >= 5 and r['average'] < 7:
			print('Reasonable')
			r['status'] = 'Reasonable'
		if r['average'] < 5:
			print('Bad')
			r['status'] = 'Bad'
		return r
		
test = grades(1.5,10.0, 5.5)
print(test)