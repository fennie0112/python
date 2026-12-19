class InvalidGradeError(Exception):
    pass


try:
    grade = input("Enter student's grade: ")

    assert grade != "", "Grade cannot be empty."

    grade = int(grade)

    if grade < 0 or grade > 100:
        raise ValueError("Grade must be between 0 and 100.")

    if grade < 40:
        raise InvalidGradeError("Student has failed.")

    print("Student has passed.")


except AssertionError as e:
    print("AssertionError:", e)

except ValueError as e:
    print("ValueError:", e)

except InvalidGradeError as e:
    print("InvalidGradeError:", e)