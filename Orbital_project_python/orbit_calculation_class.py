import math
import numpy as np
import matplotlib.pyplot as plt

class SpaceElement:
    def __init__(self, mass, orbit):
        self.mass = mass
        self.orbit = orbit


class Orbit:
    def __init__(self, orbit_type, eccentricity, miu):
        self.__check_eccentricity(eccentricity)

        self.orbit_type = orbit_type
        self.__eccentricity = eccentricity
        self.miu = miu
        self.angular_momentum = None
        self.r_p = None
        self.theta = None
        self.r = None
        self.orbital_period = None
        self.vp = None

    def __str__(self):
        return f"Orbit Type: {self.orbit_type}, Eccentricity: {self.eccentricity}, Gravitational Parameter (miu): {self.miu} m^3/s^2, Angular Momentum: {self.angular_momentum} m^2/s, Periapsis Distance (r_p): {self.r_p} m, Theta (rad): {self.theta}, Theta (grad): {math.degrees(self.theta)}, Radius (r): {self.r} m, Orbital Period: {self.orbital_period} s, Velocity at Periapsis (vp): {self.vp} m/s"

    def r_calculation(self, t):
            self.theta_calculation(t)
            self.r = self.angular_momentum**2 / (self.miu * (1 + self.eccentricity * math.cos(self.theta)))
            self.graph_orbit(theta0=self.theta, r0=self.r)

    def calculate_angular_momentum(self):
            self.angular_momentum = self.r_p * self.vp


    def r_graph_points(self):
        theta_arr = np.linspace(0, 2 * np.pi, 100)
        r_arr = []

        for theta in theta_arr:
            r = (self.angular_momentum**2 / self.miu) / (1 + self.eccentricity * math.cos(theta))
            r_arr.append(r)

        return [r_arr, theta_arr]

    def graph_orbit(self, r0, theta0):
        r_arr, theta_arr = self.r_graph_points()
        x_arr = [r * math.cos(theta) for r, theta in zip(r_arr, theta_arr)]
        y_arr = [r * math.sin(theta) for r, theta in zip(r_arr, theta_arr)]

        x_0 = r0 * math.cos(theta0)
        y_0 = r0 * math.sin(theta0)

        plt.style.use('dark_background')
        plt.figure(figsize=(8, 8))
        plt.plot(x_arr, y_arr, color="blue", label=f"{self.orbit_type} Orbit Path")
        plt.plot(x_0, y_0, 'ro', label='Calculated Position')
        plt.plot(0, 0, 'o', color="orange", label='Central Body')
        plt.title(f"{self.orbit_type} Orbit")
        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.axis('equal')
        plt.grid()
        plt.legend()
        plt.show()



    def __check_eccentricity(self, val):
         if val < 0:
            raise ValueError("Eccentricity cannot be negative.")

    @property
    def eccentricity(self):
        return self.__eccentricity

    @eccentricity.setter
    def eccentricity(self, val):
        self.__check_eccentricity(val)
        self.__eccentricity = val

class CircularOrbit(Orbit):
    def __init__(self, r, miu):
        orbit_type = "Circular"
        eccentricity = 0   
        super().__init__(orbit_type, eccentricity, miu)

        self.r_p = r  
        self.orbital_period = self.period_calculation()

    def period_calculation(self):
        self.orbit_period = 2*math.pi * self.r_p **(3/2) / math.sqrt(self.miu)

    def theta_calculation(self, t):
        self.theta = (2*math.pi / self.orbit_period) * t 

        

class EllipticalOrbit(Orbit):
    def __init__(self, eccentricity, miu, semi_major_axis):
        orbit_type = "Elliptical"   
        super().__init__(orbit_type, eccentricity, miu)
        self.eccentric_anomaly = None
        self.mean_anomaly = None
        self.semi_major_axis = semi_major_axis
        self.angular_momentum = math.sqrt(self.miu * self.semi_major_axis * (1 - self.eccentricity**2))

        period = self.period_calculation()

    def period_calculation(self):
            self.orbital_period = (2*math.pi / self.miu**2) * (self.angular_momentum/math.sqrt(1 - self.eccentricity**2))**3

   
    def mean_anomaly_calculation(self, t):
         self.mean_anomaly = self.miu**2 / self.angular_momentum**3 *(1 - self.eccentricity**2)*(3/2) * t


    def eccentric_anomaly_calculation(self, t):
        eccentric_anomaly_est = 0 

        if(self.mean_anomaly < math.pi):
            eccentric_anomaly_est = self.mean_anomaly + self.eccentricity / 2
        elif(self.mean_anomaly > math.pi):
            eccentric_anomaly_est = self.mean_anomaly - self.eccentricity / 2


        f = lambda E: E - self.eccentricity * math.sin(E) - self.mean_anomaly
        f_prime = lambda E: 1 - self.eccentricity * math.cos(E)
        tolerance = 1e-6
        max_iterations = 100    
        self.eccentric_anomaly = newton_raphson(f, f_prime, eccentric_anomaly_est, tolerance, max_iterations)

    def theta_calculation(self, t):
        self.mean_anomaly_calculation(t)
        self.eccentric_anomaly_calculation(t)
        
        cos_theta = (self.eccentricity - math.cos(self.eccentric_anomaly)) / (self.eccentricity * math.cos(self.eccentric_anomaly) - 1)
        self.theta = math.acos(cos_theta)
    

class ParabolicOrbit(Orbit):
    def __init__(self, miu, vp):
        orbit_type = "Parabolic"   
        eccentricity = 1
        super().__init__(orbit_type, eccentricity, miu)
        self.parabolic_anomaly = None
        self.vp = vp
        self.rp = 2*self.miu / self.vp**2


    def parabolic_anomaly_calculation(self, t):
         self.calculate_angular_momentum()
         self.parabolic_anomaly = self.miu**2 / self.angular_momentum**3 * t

    def theta_calculation(self, t):
        self.parabolic_anomaly_calculation(t)
        self.theta = math.atan(2*(3*self.parabolic_anomaly + math.sqrt((3*self.parabolic_anomaly)**2 + 1))**(1/3) - 2*(3*self.parabolic_anomaly + math.sqrt((3*self.parabolic_anomaly)**2 + 1))**(-1/3))
    
        
            
class HyperbolicOrbit(Orbit):
    def __init__(self, eccentricity, miu, semi_major_axis = None, rp = None, vp = None):
        orbit_type = "Hyperbolic"   
        super().__init__(orbit_type, eccentricity, miu)
        self.hyperbolic_mean_anomaly = None
        self.hyperbolic_eccentric_anomaly = None
        
        if semi_major_axis is not None:
            self.semi_major_axis = semi_major_axis
            self.angular_momentum = math.sqrt(self.miu * self.semi_major_axis * (self.eccentricity**2 - 1))
        elif vp is not None and rp is not None:
            self.vp = vp
            self.r_p = rp
            self.calculate_angular_momentum()
            print(f"Angular Momentum: {self.angular_momentum}")
        

    
    def hyperbolic_mean_anomaly_calculation(self, t):
        self.hyperbolic_mean_anomaly = self.miu**2 / self.angular_momentum**3 * (self.eccentricity**2 - 1)**(3/2) * t


    def hyperbolic_eccentric_anomaly_calculation(self, t):
        
        self.hyperbolic_mean_anomaly_calculation(t)

        hyperbolic_eccentric_anomaly_est = 0 
        print(f"Hyperbolic Mean Anomaly: {self.hyperbolic_mean_anomaly}")
        if(self.hyperbolic_mean_anomaly < 0):
            hyperbolic_eccentric_anomaly_est = self.hyperbolic_mean_anomaly - self.eccentricity / 2
        elif(self.hyperbolic_mean_anomaly > 0):
            hyperbolic_eccentric_anomaly_est = self.hyperbolic_mean_anomaly + self.eccentricity / 2


        f = lambda H: self.eccentricity * math.sinh(H) - H - self.hyperbolic_mean_anomaly
        f_prime = lambda H: self.eccentricity * math.cosh(H) - 1
        tolerance = 1e-6
        max_iterations = 100    
        self.hyperbolic_eccentric_anomaly = newton_raphson(f, f_prime, hyperbolic_eccentric_anomaly_est, tolerance, max_iterations)

    
    def theta_calculation(self, t):
        self.hyperbolic_eccentric_anomaly_calculation(t)

        cos_theta = (self.eccentricity - math.cosh(self.hyperbolic_eccentric_anomaly)) / (self.eccentricity * math.cosh(self.hyperbolic_eccentric_anomaly) - 1)
        self.theta = math.acos(cos_theta)
    

def newton_raphson(f, df, x0, tol=1e-8, max_iter=20):
    x = x0
    for _ in range(max_iter):
        deriv = df(x)
        if deriv == 0:
            raise ZeroDivisionError("Derivative hit zero; try another starting guess.")
        x_new = x - f(x) / deriv
        if abs(x_new - x) < tol:
            return x_new
        x = x_new
    raise RuntimeError("Did not converge within max_iter.")

def calculate_miu(m1, m2):
        G = 6.67430e-11  
        return G * (m1 + m2)


