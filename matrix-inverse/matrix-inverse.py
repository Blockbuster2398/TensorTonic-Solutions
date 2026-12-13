import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    augmented = np.concatenate((np.asarray(A), np.eye(len(A))), axis=1)
    print(augmented)
    for i in range(len(A)):
        pivot_row = i + np.argmax(np.abs(augmented[i:, i]))
        print(pivot_row)
        # Swap pivot row with current row
        augmented[[i, pivot_row]] = augmented[[pivot_row, i]]
        # Divide values based on pivot element
        if augmented[i][i] < 1e-12: return None
        augmented[i] /= augmented[i][i]
        # Eliminate non pivot rows
        for j in range(len(A)):
            if i != j:
                augmented[j] = augmented[j] - (augmented[j][i]) * augmented[i]
        print(f"I:{i}, Pivot Row:{pivot_row}")
        print(augmented)

    return augmented[:, len(A):len(A)*2:]