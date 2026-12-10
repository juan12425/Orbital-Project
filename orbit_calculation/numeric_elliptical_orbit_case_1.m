% --- Mass & Universal Constants ---
m_1 = 1000;        % Body 1 Mass [kg]
m_2 = 10e26;       % Body 2 Mass [kg]
G   = 6.6743e-11;  % Gravitational Constant [m^3/(kg*s^2)]

% --- Body 1 Initial Position & Velocity (Fixed at Origin) ---
X_01    = 0;
Y_01    = 0;
Z_01    = 0;
Xdot_01 = 0;
Ydot_01 = 0;
Zdot_01 = 0;

% --- Body 2 Initial Position ---
X_02 = 6000e3;
Y_02 = 0;
Z_02 = 0;

% --- Body 2 Initial Velocity (CORRECTED for an elliptical orbit) ---

Xdot_02 = 0;        
Ydot_02 = 40e3;  
Zdot_02 = 0;       

%state vector
y_0 = [X_01 Y_01 Z_01 X_02 Y_02 Z_02 Xdot_01 Ydot_01 Zdot_01 Xdot_02 Ydot_02 Zdot_02]; 

tspan = [0 480];

numerical_two_body_solver(2, m_1, m_2, y_0, tspan);