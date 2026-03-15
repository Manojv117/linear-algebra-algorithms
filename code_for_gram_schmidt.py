"""
Gram-Schmidt Orthogonalization Implementation
Author: Manoj.V
SRN: A866185724013
"""

import numpy as np
import numpy.linalg as la

verySmallNumber = 1e-14


def gsBasis4(A):
    """
    Perform Gram-Schmidt orthogonalization for 4 basis vectors.
    
    Parameters:
    -----------
    A : ndarray
        Input matrix with 4 columns
    
    Returns:
    --------
    B : ndarray
        Orthonormal basis
    """
    B = np.array(A, dtype=np.float_).copy()
    
    # Column 0
    B[:, 0] = B[:, 0] / la.norm(B[:, 0])
    
    # Column 1
    B[:, 1] = B[:, 1] - (B[:, 1] @ B[:, 0]) * B[:, 0]
    if la.norm(B[:, 1]) > verySmallNumber:
        B[:, 1] = B[:, 1] / la.norm(B[:, 1])
    else:
        B[:, 1] = np.zeros_like(B[:, 1])
    
    # Column 2
    B[:, 2] = B[:, 2] - (B[:, 2] @ B[:, 0]) * B[:, 0]
    B[:, 2] = B[:, 2] - (B[:, 2] @ B[:, 1]) * B[:, 1]
    if la.norm(B[:, 2]) > verySmallNumber:
        B[:, 2] = B[:, 2] / la.norm(B[:, 2])
    else:
        B[:, 2] = np.zeros_like(B[:, 2])
    
    # Column 3
    B[:, 3] = B[:, 3] - (B[:, 3] @ B[:, 0]) * B[:, 0]
    B[:, 3] = B[:, 3] - (B[:, 3] @ B[:, 1]) * B[:, 1]
    B[:, 3] = B[:, 3] - (B[:, 3] @ B[:, 2]) * B[:, 2]
    if la.norm(B[:, 3]) > verySmallNumber:
        B[:, 3] = B[:, 3] / la.norm(B[:, 3])
    else:
        B[:, 3] = np.zeros_like(B[:, 3])
    
    return B


def gsBasis(A):
    """
    Generalized Gram-Schmidt orthogonalization for any number of vectors.
    
    Parameters:
    -----------
    A : ndarray
        Input matrix where each column is a vector
    
    Returns:
    --------
    B : ndarray
        Orthonormal basis
    """
    B = np.array(A, dtype=np.float_).copy()
    
    for i in range(B.shape[1]):
        # Subtract projections onto all previous vectors
        for j in range(i):
            B[:, i] = B[:, i] - (B[:, i] @ B[:, j]) * B[:, j]
        
        # Normalize
        if la.norm(B[:, i]) > verySmallNumber:
            B[:, i] = B[:, i] / la.norm(B[:, i])
        else:
            B[:, i] = np.zeros_like(B[:, i])
    
    return B


def dimensions(A):
    """
    Calculate the dimension of the space spanned by vectors in A.
    
    Parameters:
    -----------
    A : ndarray
        Input matrix
    
    Returns:
    --------
    dim : int
        Dimension of the spanned space
    """
    return np.sum(la.norm(gsBasis(A), axis=0))


if __name__ == "__main__":
    # Test the implementation
    print("Testing Gram-Schmidt Orthogonalization")
    print("=" * 50)
    
    # Test 1: Simple 3x3 matrix
    A = np.array([[1, 1, 0],
                  [0, 1, 1],
                  [1, 0, 1]], dtype=float)
    
    print("\nTest 1: Original matrix A:")
    print(A)
    
    B = gsBasis(A)
    print("\nOrthonormal basis B:")
    print(B)
    
    print("\nVerification (B^T @ B should be identity):")
    print(B.T @ B)
    
    print(f"\nDimensions: {dimensions(A)}")
    
    # Test 2: 4D vectors
    A4 = np.random.rand(5, 4)
    B4_specific = gsBasis4(A4)
    B4_general = gsBasis(A4)
    
    print("\n\nTest 2: Comparing gsBasis4 and gsBasis")
    print(f"Difference: {la.norm(B4_specific - B4_general)}")
