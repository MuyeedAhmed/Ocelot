function complex_nonlinear_problem(n)
    x = sym('x', [n, 1]);
    y = sym('y', [n, 1]);
    z = sym('z', [n, 1]);

    constraints = [];
    for i = 1:n
        constraints = [constraints, x(i)^2 + y(i)^2 + z(i)^2 == 1];
    end

    for i = 1:n
        constraints = [constraints, x(i)^3 + y(i)^3 == z(i)^3]; 
    end

    for i = 1:n
        for j = i+1:n
            constraints = [constraints, x(i) + y(j) > 1];
            constraints = [constraints, z(i) - x(j) < 0.5];
        end
    end

    initial_guesses = 0.5 * ones(3*n, 1);
    solution = vpasolve(constraints, [x; y; z], initial_guesses);

    if isempty(solution.x1)
        fprintf('Unsat\n');
    else
        fprintf('Sat\n');
        field_names = fieldnames(solution);
        num_fields = length(field_names);
        for i = 1:num_fields
            disp(solution.(field_names{i}))
        end
    end
end
