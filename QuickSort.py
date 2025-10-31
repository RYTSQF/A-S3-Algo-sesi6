students = [
    ("Andi", 78),
    ("Budi", 65),
    ("Citra", 85),
    ("Dewi", 72),
    ("Eka", 90)
]

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]
    left = []
    right = []

    for element in arr[1:]:
        if element[1] < pivot[1]:
            left.append(element)
        else:
            right.append(element)

    return quick_sort(left) + [pivot] + quick_sort(right)

students_quick_sorted = quick_sort(students.copy())
print("### Data Awal Siswa :")
print(students)
print("\n### Hasil Quick Sort :")
print(students_quick_sorted)
