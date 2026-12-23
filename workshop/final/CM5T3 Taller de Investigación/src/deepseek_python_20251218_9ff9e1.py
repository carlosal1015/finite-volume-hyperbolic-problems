from scipy.optimize import curve_fit

def exponential_decay(x, B0, a):
    return B0 * np.exp(-a*(1-x))

# x_data, B_data = datos experimentales
params, _ = curve_fit(exponential_decay, x_data, B_data)