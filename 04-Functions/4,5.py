###
# Calculates the final grade for a test based
# on the number of points obtained
#
def pts_to_grade(points):
    if points < 10:
        return 'Fail'
    elif points < 14:
        return 'Satisfactory'
    elif points < 18:
        return 'Good'
    else:
        return 'Excellent'


if __name__ == '__main__':
    test_result = int(input('Enter the number of points obtained: '))
    final_grade = pts_to_grade(test_result)
    print('You scored', test_result, 'points on the test. Your final grade is', final_grade)