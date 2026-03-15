# linear-algebra-algorithms
# Linear Algebra Algorithms - AIML Lab Project

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![NumPy](https://img.shields.io/badge/NumPy-1.21+-orange.svg)](https://numpy.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive implementation of fundamental linear algebra algorithms including **Gram-Schmidt Orthogonalization**, **PageRank**, and **Singular Value Decomposition (SVD)** with real-world applications.

## 🎯 Project Overview

This project implements and demonstrates three core linear algebra algorithms used in AI/ML:

1. **Gram-Schmidt Process** - Orthogonalization of vector spaces
2. **PageRank Algorithm** - Web page ranking using eigenvalues
3. **Singular Value Decomposition** - Matrix factorization and dimensionality reduction

## 📋 Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Algorithms](#algorithms)
- [Applications](#applications)
- [Project Structure](#project-structure)
- [Results](#results)
- [Author](#author)
- [License](#license)

## ✨ Features

- **Pure NumPy implementations** of core algorithms
- **Interactive Jupyter notebooks** with visualizations
- **Real-world applications**:
  - Image compression using SVD
  - Movie recommendation system
  - Web page ranking
- **Comprehensive documentation** with mathematical explanations
- **Unit tests** for algorithm verification

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup
```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/linear-algebra-algorithms.git
cd linear-algebra-algorithms

# Install dependencies
pip install -r requirements.txt
```

## 💻 Quick Start
```python
from code.pagerank import pagerank_power_iteration, build_link_matrix
from code.svd import compress_image
from code.gram_schmidt import gsBasis
import numpy as np

# Example 1: PageRank
connections = [[1, 2], [2], [0], [0, 1, 2]]
L = build_link_matrix(connections)
ranks, iterations = pagerank_power_iteration(L)
print(f"Page ranks: {ranks}")

# Example 2: Image Compression
image = np.random.rand(100, 100)
compressed = compress_image(image, rank=20)

# Example 3: Gram-Schmidt
A = np.random.rand(4, 4)
orthonormal_basis = gsBasis(A)
```

## 📚 Algorithms

### 1. Gram-Schmidt Orthogonalization

Converts a set of linearly independent vectors into an orthonormal basis.

**Time Complexity:** O(n²m) where n = number of vectors, m = dimension

**Implementation:** [`code/gram_schmidt.py`](code/gram_schmidt.py)

### 2. PageRank Algorithm

Ranks web pages based on their importance using eigenvalue decomposition.

**Methods:**
- Power Iteration
- Eigenvalue Decomposition

**Implementation:** [`code/pagerank.py`](code/pagerank.py)

### 3. Singular Value Decomposition (SVD)

Factorizes matrix A into: **A = U Σ V^T**

**Applications:**
- Image compression
- Dimensionality reduction (PCA)
- Recommender systems

**Implementation:** [`code/svd.py`](code/svd.py)

## 🎨 Applications

### Image Compression
Compress images by keeping only top k singular values

### Movie Recommendation System
Collaborative filtering using SVD

### Web Page Ranking
Rank web pages by importance

## 📁 Project Structure
```
linear-algebra-algorithms/
├── code/                      # Core algorithm implementations
├── notebooks/                 # Jupyter notebooks
├── examples/                  # Standalone examples
├── tests/                     # Unit tests
├── docs/                      # Documentation
├── results/                   # Output files
└── README.md                  # This file
```

## 📊 Results

See [detailed results](docs/results.md) for performance benchmarks and accuracy metrics.

## 👨‍🎓 Author

**Manoj.V**
- SRN: A866185724013
- Submitted to: DR. Shasvath Sir
- Course: Artificial Intelligence & Machine Learning Lab
- Academic Year: 2024-25

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- NumPy documentation and community
- Linear Algebra textbooks and resources
- AIML Lab coursework and guidance

---

**⭐ If you find this project helpful, please consider giving it a star!**

Last Updated: March 2026
```

#### **2. requirements.txt**
```
numpy>=1.21.0
matplotlib>=3.4.0
jupyter>=1.0.0
pytest>=7.0.0
scipy>=1.7.0
```

#### **3. .gitignore**
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
pip-wheel-metadata/
*.egg-info/
.installed.cfg
*.egg

# Jupyter Notebook
.ipynb_checkpoints

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Project specific
results/*.png
results/*.jpg
results/data/*.csv
!results/.gitkeep
```

#### **4. LICENSE**
```
MIT License

Copyright (c) 2026 Manoj.V

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
