% --- Mass & Universal Constants ---
m_1 = 10;             % Body 1 Mass [kg]
m_2 = 5.974e24;       % Body 2 Mass [kg]
G   = 6.6743e-11;     % Gravitational Constant [m^3/(kg*s^2)]
miu = G*(m_1 + m_2);

% --- Body 1 Initial Position & Velocity (Fixed at Origin) ---
X_01    = 0;
Y_01    = 0;
Z_01    = 0;
Xdot_01 = 0;
Ydot_01 = 0;
Zdot_01 = 0;

% --- Body 2 Initial Position ---
X_02 = 7500e3;
Y_02 = 0;
Z_02 = 0;

% --- Body 2 Initial Velocity ---

v_esc = sqrt(2*miu/X_02) 
Xdot_02 = 0;        
Ydot_02 = 1.1*v_esc;  
Zdot_02 = 0;       

%state vector
y_0 = [X_01 Y_01 Z_01 X_02 Y_02 Z_02 Xdot_01 Ydot_01 Zdot_01 Xdot_02 Ydot_02 Zdot_02]; 

tspan = [0 10000];

[t, y] = numerical_two_body_solver(2, m_1, m_2, y_0, tspan);


condition = y(:, 1) < 1e5 & -1e5 < y(:, 1);
elements = y(condition, 1)
indexes = find(condition)

t(indexes)