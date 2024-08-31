function gmm_approximation()
    dataset = [11, 5; 9, 9; 0, 9];
    k = 2;
    max_iter = 4;

    [rows, columns] = size(dataset);
    mu_init = [10, 5; -9, -9; 0, 9; 4, 9];
    mu = reshape(mu_init', [], 1);

    pi_init = [0.5, 0.5];
    pi = pi_init(:);
    
    lb = -inf * ones(size(mu));
    ub = inf * ones(size(mu));

    params_init = [mu; pi];
    lb = [lb; zeros(size(pi))];
    ub = [ub; ones(size(pi))];
    
    Aeq = [zeros(1, length(mu)), ones(1, length(pi))];
    beq = 1;

    options = optimoptions('fmincon', 'Display', 'iter', 'Algorithm', 'sqp');
    
    objective = @(params) gmm_objective(params, dataset, k, columns, rows);

    [params_opt, fval] = fmincon(objective, params_init, [], [], Aeq, beq, lb, ub, [], options);
    
    mu_opt = reshape(params_opt(1:k*columns), k, columns);
    pi_opt = params_opt(k*columns + 1:end);

    disp(mu_opt);
    disp(pi_opt);

    gamma = compute_responsibilities(mu_opt, pi_opt, dataset, k, columns, rows);
    predictions = zeros(rows, 1);
    for i = 1:rows
        [~, predictions(i)] = max(gamma(i, :));
    end
    disp(predictions);
end

function loss = gmm_objective(params, dataset, k, columns, rows)
    mu = reshape(params(1:k*columns), k, columns);
    pi = params(k*columns + 1:end);

    gamma = compute_responsibilities(mu, pi, dataset, k, columns, rows);

    log_likelihood = 0;
    for i = 1:rows
        likelihood = 0;
        for j = 1:k
            distance_squared = sum((dataset(i, :) - mu(j, :)).^2);
            likelihood = likelihood + pi(j) * exp_approx(-distance_squared / 2);
        end
        log_likelihood = log_likelihood + log(likelihood);
    end

    loss = -log_likelihood;
end

function gamma = compute_responsibilities(mu, pi, dataset, k, columns, rows)
    gamma = zeros(rows, k);
    for i = 1:rows
        for j = 1:k
            distance_squared = sum((dataset(i, :) - mu(j, :)).^2);
            gamma(i, j) = pi(j) * exp_approx(-distance_squared / 2);
        end
        gamma(i, :) = gamma(i, :) / sum(gamma(i, :));
    end
end

function approx = exp_approx(x, terms)
    if nargin < 2
        terms = 5;
    end
    approx = 0;
    for i = 0:terms-1
        approx = approx + x^i / factorial(i);
    end
end

