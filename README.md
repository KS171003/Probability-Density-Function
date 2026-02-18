 ## Learn Probability Density Functions using Roll-Number-Parameterized Non-Linear Model

###  Objective
This assignment focuses on learning probability density functions (PDF) by transforming real-world air quality data using a nonlinear roll-number-based transformation and estimating parameters of a Gaussian-like probability density function.

---

##  Dataset
- **Dataset:** India Air Quality Data
- **Feature Used:** NO2 (Nitrogen Dioxide)
- **Source:** https://www.kaggle.com/datasets/shrutibhargava94/india-air-quality-data

---

## Transformation Function

Each value of NO2 (`x`) is transformed into `z` using:

\[
z = x + a_r \sin(b_r x)
\]

where:

- \( a_r = 0.05 \times (r \mod 7) \)
- \( b_r = 0.3 \times ((r \mod 5) + 1) \)
- `r` = University Roll Number

---

##  Probability Density Model

The transformed variable is modeled using:

\[
\hat{p}(z) = c \cdot e^{-\lambda (z-\mu)^2}
\]

Parameters estimated:

- **μ (mu)** → Mean of transformed data  
- **λ (lambda)** → Controls spread of distribution  
- **c** → Normalization constant

---

##  Methodology

1. Load dataset using pandas.
2. Extract NO2 feature and remove missing values.
3. Compute roll-number-based constants \(a_r\) and \(b_r\).
4. Apply nonlinear transformation to obtain `z`.
5. Estimate parameters using statistical moment estimation:
   - \( \mu = mean(z) \)
   - \( \lambda = 1/(2\sigma^2) \)
   - \( c = 1/\sqrt{2\pi\sigma^2} \)
6. Plot histogram of transformed data and learned PDF curve.

---

## Libraries Used

- pandas
- numpy
- matplotlib

---

##  How to Run

1. Place dataset file in the project folder.
2. Update roll number in `index.py`.
3. Run:

~~~bash
python index.py
~~~
## 👤 Author

Kunal Sharma
