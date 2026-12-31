import numpy as np

def residuals(Z_data: np.ndarray, Z_model: np.ndarray):
    """
    Complex residuals: Z_data - Z_model
    It calculates the difference between an observed value and a predicted value.
    """
    return Z_data - Z_model

def rmse_complex(Z_data: np.ndarray, Z_model: np.ndarray):
    """
    RMSE in the complex plane.
    It is a statistical measure used to evaluate the difference between the values predicted by a model and the actual values.
    """
    res = residuals(Z_data, Z_model)
    return np.sqrt(np.mean(np.abs(res)**2))

def mae_complex(Z_data: np.ndarray, Z_model: np.ndarray):
    """
    Mean absolute error in the complex plane.
    """
    res = residuals(Z_data, Z_model)
    return np.mean(np.abs(res))

def chi_square(Z_data: np.ndarray, Z_model: np.ndarray, sigma: float = 1.0):
    """
    Chi-square error metric.
    sigma = assumed measurement noise level.
    """
    res = residuals(Z_data, Z_model)
    return np.sum((np.abs(res) / sigma)**2)

def relative_errors(Z_data: np.ndarray, Z_model: np.ndarray):
    """
    Relative error of each frequency point: |Z_data - Z_model| / |Z_data|.
    Returned as a fraction (0.01 = 1 %). |Z_data| must not be zero.
    """
    magnitude = np.abs(Z_data)
    if np.any(magnitude == 0):
        raise ValueError("Relative error is undefined where |Z_data| = 0.")
    return np.abs(residuals(Z_data, Z_model)) / magnitude

def pseudo_chi_square(Z_data: np.ndarray, Z_model: np.ndarray):
    """
    Modulus-weighted sum of squared errors, often called pseudo chi-square:
    sum( |Z_data - Z_model|^2 / |Z_data|^2 )
    No unit. 0 = perfect fit. It has no upper limit and grows with the number
    of points, so compare it only between fits of the same data.
    """
    return np.sum(relative_errors(Z_data, Z_model)**2)
