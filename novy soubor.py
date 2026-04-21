class StudentsGrades:
    def __init__(self, scores):
        self.scores = scores

    def get_by_index(self, index):
        return self.scores[index]

    def count(self):
        return len(self.scores)

    def get_grade(self, index):
        score = self.get_by_index(index)
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        elif score >= 50:
            return "E"
        else:
            return "F"

    def find(self, body):
        result = []
        for i in range(len(self.scores)):
            if self.scores[i] == body:
                result.append(i)
        return result

    def get_sorted(self):
        all_scores = self.scores.copy()
        n = len(all_scores)
        for i in range(n):
            for j in range(0, n - i - 1):
                if all_scores[j] > all_scores[j + 1]:
                    all_scores[j], all_scores[j + 1] = all_scores[j + 1], all_scores[j]
        return all_scores


def main():

    results = StudentsGrades([85, 42, 91, 67, 50, 73, 100, 38, 58])
    sorted_points = results.get_sorted()
    print(f"počet studentů: {len(sorted_points)}")

    print(f"počet studentů:", results.count())

    for i in range(results.count()):
        points = results.get_by_index(i)
        grade = results.get_grade(i)
        print(f"student {i+1}: {points} points - {grade}")

    for i in range(results.count()):
        points = results.get_by_index(i)
        if points == 100:
            print(f"student {i+1} má plný počet bodů")





    print(results.count())
    print(results.get_by_index(2))
    print(results.scores)
    print(results.get_grade(0))
    print(results.find(100))
    print(results.get_sorted())






if __name__ == "__main__":
    main()