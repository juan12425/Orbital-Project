function [t, y] = numerical_two_body_solver(option, m_1, m_2, y_0, tspan)
    G   = 6.6743e-11;  % Gravitational Constant [m^3/(kg*s^2)]
    
    options = odeset('RelTol', 1e-9, 'AbsTol', 1e-11);
    

    if option == 1
        [t, y] = resolve_inertial_frame_2body(G, m_1, m_2, y_0, tspan, options);
    elseif option == 2
        [t, y] = resolve_mass_relative_2body(G, m_1, m_2, y_0, tspan, options);
    end 
    
end


function [t, y] = resolve_two_body(handler_func, G, m_1, m_2, y_0, tspan, options)
    [t, y] = ode45(@(t, y) handler_func(t, y, m_1, m_2, G), tspan, y_0, options);
end

function [t, y] = resolve_inertial_frame_2body(G, m_1, m_2, y_0, tspan, options)

    dydt = @(t, y, m_1, m_2, G)[
    y(7:12);
    % State derivatives 7-9: Acceleration of Body 1
    G * m_2 * (y(4:6) - y(1:3)) / norm(y(4:6) - y(1:3))^3;
    % State derivatives 10-12: Acceleration of Body 2
    G * m_1 * (y(1:3) - y(4:6)) / norm(y(1:3) - y(4:6))^3;
    ];

    [t, y] = resolve_two_body(dydt, G, m_1, m_2, y_0, tspan, options);

    figure
    plot3(y(:, 1), y(:, 2), y(:, 3), y(:, 4), y(:, 5), y(:, 6), ...
        y(1, 1), y(1, 2), y(1, 3), 'o', y(1, 4), y(1, 5), y(1, 6), 'o')
        
    title("Inertial Frame Motion")
    xlabel('X Position [m]');
    ylabel('Y Position [m]');
    zlabel('Z Position [m]');
    grid on;
    
end

function [t, y] = resolve_mass_relative_2body(G, m_1, m_2, y_0, tspan, options)

    X_0rel = y_0(4) - y_0(1);
    Y_0rel = y_0(5) - y_0(2);
    Z_0rel = y_0(6) - y_0(3);

    X_0dot = y_0(10) - y_0(7);
    Y_0dot = y_0(11) - y_0(8);
    Z_0dot = y_0(12) - y_0(9);

    y_0_rel = [X_0rel, Y_0rel, Z_0rel, X_0dot, Y_0dot, Z_0dot];

    dydt = @(t, y, m_1, m_2, G) [
     y(4:6);
     -G * (m_1 + m_2) * (y(1:3)) / norm(y(1:3))^3;
    ];

    [t, y] = resolve_two_body(dydt, G, m_1, m_2, y_0_rel, tspan, options);

    
    center_of_mass_pos = m_2*[y(:, 1) y(:, 2) y(:, 3)] ./ (m_1 + m_2);

    %IMPORTANT : JUST FOR Z = 0 PLANE MOVEMENT AND ELIPTICAL ORBIT
    min_x = min(y(:, 1));
    max_x = max(y(:, 1));
    a = (abs(min_x)+ abs(max_x))/2;
    center_to_reffocus = a - abs(min_x);
    eccentricity = center_to_reffocus / a;
    


    disp(["min_x: ", min_x, "max_x: ", max_x, "a: ", a, ...
        "center to focus:", center_to_reffocus, "eccentricity: ", eccentricity])

    figure
    hold on;
    plot3(y_0(1), y_0(2), y_0(3), 'k*', 'MarkerSize', 10, 'LineWidth', 2, 'Color', "red");

    title('Two Body Problem Numerical ODE45 Solution')
    xlabel('X Position [m]');
    ylabel('Y Position [m]');
    zlabel('Z Position [m]');
    grid on;
    axis equal
    
    plot3(y(:, 1), y(:, 2), y(:, 3))

    plot3(center_of_mass_pos(:, 1), ...
          center_of_mass_pos(:, 2), ...
          center_of_mass_pos(:, 3))
    
    legend("Mass of reference", "Relative Motion", "Center of Mass Motion")

    
    
end
